"""Security assessment on the running system (design/threat-model.md section 6).

Test 2: record all traffic on both hops, then search the traffic, the logs and the memory of
        both server processes for the patient's readable values, score and probability.
        A "positive control" (a value that really is there) proves each search can find things.
Test 4: flood, oversized and concurrent requests against the live gateway.
Also:   HTTPS mode (threat T5) with a throw-away certificate.

Needs trained models in fhe-ml-service/model (see README.md here). Windows only for the
memory search. Everything runs on 127.0.0.1.

    python security/live_tests.py            -> results/security/live.json
"""
import base64
import concurrent.futures as futures
import ctypes
import ctypes.wintypes as wt
import json
import math
import os
import shutil
import socket
import ssl
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
SERVICE = os.path.join(CODE, "fhe-ml-service")
BACKEND = os.path.join(CODE, "backend")
sys.path.insert(0, SERVICE)
from fhe_heart.seal_client import SealClient  # noqa: E402

CLIENT_TOKEN = "sectest-client-token-4f9a1c77"
INTERNAL_TOKEN = "sectest-internal-token-b82e30d5"
# Deliberately unusual decimals, so a match cannot be a coincidence.
PATIENT = [57.137913, 1.0371194, 3.9713371, 143.71391, 241.37193, 0.0371719, 1.9137137,
           123.71937, 0.9713719, 2.3719137, 1.7193713, 0.1937197, 6.9371391]


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Recorder:
    """A TCP forwarder that keeps a copy of every byte in both directions."""

    def __init__(self, target_port):
        self.target, self.chunks, self.lock = target_port, {}, threading.Lock()
        self.sock = socket.socket()
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(64)
        self.port = self.sock.getsockname()[1]
        threading.Thread(target=self._accept, daemon=True).start()

    def _accept(self):
        n = 0
        while True:
            try:
                client, _ = self.sock.accept()
            except OSError:
                return
            server = socket.create_connection(("127.0.0.1", self.target))
            n += 1
            for src, dst, way in ((client, server, "up"), (server, client, "down")):
                threading.Thread(target=self._pump, args=(src, dst, (n, way)), daemon=True).start()

    def _pump(self, src, dst, key):
        try:
            while data := src.recv(65536):
                with self.lock:
                    self.chunks.setdefault(key, bytearray()).extend(data)
                dst.sendall(data)
        except OSError:
            pass
        try:
            dst.shutdown(socket.SHUT_WR)
        except OSError:
            pass

    def captured(self):
        with self.lock:
            return b"\n".join(bytes(v) for v in self.chunks.values())


# ---------------------------------------------------------------- Windows process memory
class _MBI(ctypes.Structure):
    _fields_ = [("BaseAddress", ctypes.c_void_p), ("AllocationBase", ctypes.c_void_p),
                ("AllocationProtect", wt.DWORD), ("PartitionId", wt.WORD),
                ("RegionSize", ctypes.c_size_t), ("State", wt.DWORD),
                ("Protect", wt.DWORD), ("Type", wt.DWORD)]


def search_memory(pid, needles):
    """Return ({names found}, bytes searched) for the readable memory of a process."""
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.OpenProcess.restype = wt.HANDLE
    k.VirtualQueryEx.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.POINTER(_MBI), ctypes.c_size_t]
    k.VirtualQueryEx.restype = ctypes.c_size_t
    k.ReadProcessMemory.argtypes = [wt.HANDLE, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t,
                                    ctypes.POINTER(ctypes.c_size_t)]
    handle = k.OpenProcess(0x0410, False, pid)   # query information + read memory
    if not handle:
        raise OSError(f"cannot open process {pid}")
    found, searched, address, info = set(), 0, 0, _MBI()
    try:
        while k.VirtualQueryEx(handle, address, ctypes.byref(info), ctypes.sizeof(info)):
            base, size = info.BaseAddress or 0, info.RegionSize
            readable = info.State == 0x1000 and not info.Protect & 0x101   # committed, not guard/none
            if readable and size < (1 << 31):
                buf, got = ctypes.create_string_buffer(size), ctypes.c_size_t()
                k.ReadProcessMemory(handle, base, buf, size, ctypes.byref(got))
                data = buf.raw[:got.value]
                searched += len(data)
                found.update(name for name, pattern in needles.items() if pattern in data)
            address = base + size
    finally:
        k.CloseHandle(handle)
    return found, searched


def listening_pid(port):
    """The process that owns the port (the venv python.exe starts a child on Windows)."""
    out = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True).stdout
    for line in out.splitlines():
        parts = line.split()
        if len(parts) == 5 and parts[1].endswith(f":{port}") and parts[3] == "LISTENING":
            return int(parts[4])
    raise RuntimeError(f"nothing listens on {port}")


# ---------------------------------------------------------------- helpers
def call(url, body=None, token=None, context=None, timeout=180):
    headers = {"content-type": "application/json"}
    if token:
        headers["authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=body, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=context) as r:
            return r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read(), dict(e.headers)
    except (urllib.error.URLError, ConnectionError) as e:
        return 0, str(e).encode(), {}


def wait_for(url, context=None):
    for _ in range(120):
        if call(url, context=context, timeout=5)[0] == 200:
            return
        time.sleep(0.5)
    raise RuntimeError(f"{url} did not start")


class Stack:
    def __init__(self, tmp):
        self.tmp, self.procs = tmp, []

    def start(self, name, cmd, cwd, env):
        log = os.path.join(self.tmp, f"{name}.log")
        fh = open(log, "wb")
        p = subprocess.Popen(cmd, cwd=cwd, env={**os.environ, **env}, stdout=fh, stderr=subprocess.STDOUT)
        self.procs.append((p, fh))
        return p, log

    def gateway(self, name, fhe_port, extra):
        port = free_port()
        p, log = self.start(name, [shutil.which("node"), "src/server.js"], BACKEND,
                            {"PORT": str(port), "FHE_URL": f"http://127.0.0.1:{fhe_port}",
                             "FHE_SERVICE_TOKEN": INTERNAL_TOKEN, "API_TOKENS": CLIENT_TOKEN, **extra})
        return port, p, log

    def stop(self):
        for p, fh in self.procs:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
            fh.close()


def request_body(meta, client):
    scaled = [(v - m) / s for v, m, s in zip(PATIENT, meta["scaler_mean"], meta["scaler_scale"])]
    cts = client.encrypt_features(scaled)
    body = json.dumps({"dataset": "cleveland", "parms": base64.b64encode(client.parms_bytes()).decode(),
                       "ciphertexts": [base64.b64encode(c).decode() for c in cts],
                       "output": "logit"}).encode()
    return body, scaled


def secret_patterns(scaled, weights, bias):
    """Readable forms of everything the server must never see."""
    z = bias + sum(w * x for w, x in zip(weights, scaled))
    values = {f"raw value {i}": v for i, v in enumerate(PATIENT)}
    values.update({f"scaled value {i}": v for i, v in enumerate(scaled)})
    values.update({"plain score": z, "plain probability": 1 / (1 + math.exp(-z))})
    needles = {}
    for name, v in values.items():
        needles[f"{name} (8-byte number)"] = struct.pack("<d", v)
        text = repr(float(v))
        text = text[:10] if len(text) > 10 else text
        needles[f"{name} (text)"] = text.encode()
        needles[f"{name} (UTF-16 text)"] = text.encode("utf-16-le")
    return needles, z


def test2(stack, results):
    with open(os.path.join(SERVICE, "model", "model_weights_cleveland.json"), encoding="utf-8") as fh:
        model = json.load(fh)
    fhe_port = free_port()
    _, fhe_log = stack.start("fhe", [sys.executable, "-m", "uvicorn", "app:app", "--host", "127.0.0.1",
                                     "--port", str(fhe_port)], SERVICE, {"FHE_SERVICE_TOKEN": INTERNAL_TOKEN})
    wait_for(f"http://127.0.0.1:{fhe_port}/health")
    inner = Recorder(fhe_port)                       # gateway -> calculation service
    gw_port, gw, gw_log = stack.gateway("gateway", inner.port, {"RATE_LIMIT_PER_MIN": "100000", "QUOTA_PER_DAY": "100000"})
    outer = Recorder(gw_port)                        # hospital -> gateway
    api = f"http://127.0.0.1:{outer.port}"
    wait_for(f"{api}/api/health")

    meta = json.loads(call(f"{api}/api/model/cleveland")[1])
    client = SealClient.create("web_logit")
    decrypted = []
    for _ in range(5):
        body, scaled = request_body(meta, client)
        status, reply, _ = call(f"{api}/api/predict", body, CLIENT_TOKEN)
        assert status == 200, reply
        decrypted.append(client.decrypt_scalar(base64.b64decode(json.loads(reply)["encrypted_result"])))
    needles, z = secret_patterns(scaled, model["weights"], model["bias"])
    assert max(abs(d - z) for d in decrypted) < 0.01, "the round trip itself is wrong"
    time.sleep(1)

    def blob_hits(data):
        return sorted(n for n, p in needles.items() if p in data)

    traffic = {"hospital to gateway": outer.captured(), "gateway to service": inner.captured()}
    logs = {"gateway log": open(gw_log, "rb").read(), "service log": open(fhe_log, "rb").read()}
    out = {"requests": 5, "patterns_searched": len(needles), "places": {}}
    controls = {"hospital to gateway": b"cleveland", "gateway to service": b"cleveland",
                "gateway log": b'"path":"/predict"', "service log": b"infer ok"}
    for name, data in {**traffic, **logs}.items():
        out["places"][name] = {"bytes": len(data), "secrets_found": blob_hits(data),
                               "positive_control_found": controls[name] in data}
    memory = {"gateway memory": (listening_pid(gw_port), {"control": INTERNAL_TOKEN.encode()}),
              "service memory": (listening_pid(fhe_port), {"control": struct.pack("<d", model["weights"][0])})}
    for name, (pid, control) in memory.items():
        found, searched = search_memory(pid, {**needles, **control})
        out["places"][name] = {"bytes": searched, "secrets_found": sorted(found - {"control"}),
                               "positive_control_found": "control" in found}
    log_text = b"".join(logs.values())
    out["tokens_in_logs"] = [t for t in (CLIENT_TOKEN, INTERNAL_TOKEN) if t.encode() in log_text]
    out["ciphertext_in_logs"] = json.loads(body)["ciphertexts"][0][200:260].encode() in log_text
    out["leftover_temp_folders"] = [d for d in os.listdir(tempfile.gettempdir())
                                    if d.startswith("fhe-") and not d.startswith("fhe-sectest")]
    results["test2"] = out
    return fhe_port, meta, client


def test4(stack, results, fhe_port, meta, client):
    out = {}
    body, _ = request_body(meta, client)
    # a) flood with a new made-up token every time, default limits
    port, _, _ = stack.gateway("gw-default", fhe_port, {})
    api = f"http://127.0.0.1:{port}"
    wait_for(f"{api}/api/health")
    statuses = [call(f"{api}/api/predict", b"{}", f"guess-{i}")[0] for i in range(200)]
    out["guessing_flood_200"] = {str(s): statuses.count(s) for s in sorted(set(statuses))}
    # b) concurrent real requests, rate limit lifted so only the concurrency cap acts
    port, gw, _ = stack.gateway("gw-load", fhe_port, {"RATE_LIMIT_PER_MIN": "100000", "QUOTA_PER_DAY": "100000"})
    api = f"http://127.0.0.1:{port}"
    wait_for(f"{api}/api/health")
    t0 = time.time()
    with futures.ThreadPoolExecutor(max_workers=24) as pool:
        replies = list(pool.map(lambda _: call(f"{api}/api/predict", body, CLIENT_TOKEN), range(96)))
    codes = [r[0] for r in replies]
    out["concurrent_96_requests_24_at_once"] = {"statuses": {str(s): codes.count(s) for s in sorted(set(codes))},
                                                "seconds": round(time.time() - t0, 1)}
    # c) oversized body (49 MB)
    status, reply, _ = call(f"{api}/api/predict", b'{"pad":"' + b"x" * (49 * 1024 * 1024) + b'"}', CLIENT_TOKEN)
    out["oversized_49MB_status"] = status
    # d) still healthy and still correct afterwards
    health = json.loads(call(f"{api}/api/health")[1])
    out["healthy_afterwards"] = health.get("fhe_service") == "ok"
    out["normal_request_afterwards"] = call(f"{api}/api/predict", body, CLIENT_TOKEN)[0]
    results["test4_live"] = out


def https_test(stack, results, fhe_port):
    openssl = shutil.which("openssl")
    if not openssl:
        results["https"] = {"skipped": "openssl not found"}
        return
    cert, key = os.path.join(stack.tmp, "cert.pem"), os.path.join(stack.tmp, "key.pem")
    subprocess.run([openssl, "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1", "-keyout", key,
                    "-out", cert, "-subj", "/CN=localhost", "-addext", "subjectAltName=IP:127.0.0.1"],
                   check=True, capture_output=True, env={**os.environ, "MSYS2_ARG_CONV_EXCL": "*"})
    port, _, _ = stack.gateway("gw-tls", fhe_port, {"TLS_CERT": cert, "TLS_KEY": key})
    context = ssl.create_default_context(cafile=cert)
    wait_for(f"https://127.0.0.1:{port}/api/health", context)
    status, _, headers = call(f"https://127.0.0.1:{port}/api/health", context=context)
    plain = call(f"http://127.0.0.1:{port}/api/health", timeout=10)[0]
    with socket.create_connection(("127.0.0.1", port)) as raw, context.wrap_socket(raw, server_hostname="127.0.0.1") as s:
        version = s.version()
    results["https"] = {"https_status": status, "tls_version": version,
                        "hsts": {k.lower(): v for k, v in headers.items()}.get("strict-transport-security"),
                        "plain_http_on_same_port_answers": plain == 200}


def main():
    tmp = tempfile.mkdtemp(prefix="fhe-sectest-")
    stack, results = Stack(tmp), {}
    try:
        fhe_port, meta, client = test2(stack, results)
        test4(stack, results, fhe_port, meta, client)
        https_test(stack, results, fhe_port)
    finally:
        stack.stop()
        shutil.rmtree(tmp, ignore_errors=True)
    out = os.path.join(CODE, "results", "security")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "live.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=1)
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
