"""Real-browser test of the web page and its integrity protection (security test 5, threat T4/T13).

1. Clean files: the full web page check passes (both datasets, both modes).
2. Each protected script altered in turn: the gateway refuses to start; and with that start-up
   check switched off, the browser refuses to run the app (Subresource Integrity).
The altered file is always restored.

    python security/web_integrity_test.py      -> results/security/web_integrity.json
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import live_tests as L  # noqa: E402


def run_node(tmp, script, *args, timeout=400):
    # output goes to a file: browser child processes keep pipes open on Windows
    path = os.path.join(tmp, "node-out.txt")
    with open(path, "wb") as fh:
        code = subprocess.run([shutil.which("node"), script, *args], cwd=L.CODE, stdout=fh,
                              stderr=subprocess.STDOUT, timeout=timeout).returncode
    with open(path, encoding="utf-8", errors="replace") as fh:
        return code, fh.read().strip()


def main():
    tmp = tempfile.mkdtemp(prefix="fhe-sectest-")
    stack, results = L.Stack(tmp), {}
    try:
        fhe_port = L.free_port()
        stack.start("fhe", [sys.executable, "-m", "uvicorn", "app:app", "--host", "127.0.0.1", "--port", str(fhe_port)],
                    L.SERVICE, {"FHE_SERVICE_TOKEN": L.INTERNAL_TOKEN})
        L.wait_for(f"http://127.0.0.1:{fhe_port}/health")
        port, _, _ = stack.gateway("gw", fhe_port, {})
        url = f"http://127.0.0.1:{port}"
        L.wait_for(f"{url}/api/health")
        code, text = run_node(tmp, "benchmarks/browser/webpage_check.mjs", url, L.CLIENT_TOKEN)
        print(text)
        results["clean_web_page_check_passed"] = code == 0
        results["clean_page_fields"] = json.loads(run_node(tmp, "security/sri_check.mjs", url)[1])["fields"]

        tampered = {}
        for name in ("js/app.js", "js/fhe.js", "js/fields.js"):
            path = os.path.join(L.CODE, "frontend", *name.split("/"))
            with open(path, "rb") as fh:
                original = fh.read()
            try:
                with open(path, "wb") as fh:
                    fh.write(original + b"\n// altered by web_integrity_test.py\n")
                _, proc, log = stack.gateway(f"gw-refuse-{len(tampered)}", fhe_port, {})
                refused = proc.wait(timeout=30) == 1 and b"REFUSING TO START" in open(log, "rb").read()
                port, _, _ = stack.gateway(f"gw-skip-{len(tampered)}", fhe_port, {"SKIP_INTEGRITY": "1"})
                url = f"http://127.0.0.1:{port}"
                L.wait_for(f"{url}/api/health")
                fields = json.loads(run_node(tmp, "security/sri_check.mjs", url)[1])["fields"]
                tampered[name] = {"server_refused_to_start": refused, "browser_ran_the_app": fields != 0}
                print(name, tampered[name])
            finally:
                with open(path, "wb") as fh:
                    fh.write(original)
        results["tampered"] = tampered
    finally:
        stack.stop()
        shutil.rmtree(tmp, ignore_errors=True)
    out = os.path.join(L.CODE, "results", "security")
    with open(os.path.join(out, "web_integrity.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=1)
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
