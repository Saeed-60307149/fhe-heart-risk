"""Long fuzz run with a count of outcomes (security test 3, threat model T9).

    python security/fuzz_long.py 5000      -> results/security/fuzz.json
"""
import collections
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SERVICE = os.path.join(HERE, "..", "fhe-ml-service")
sys.path.insert(0, SERVICE)
sys.path.insert(0, os.path.join(SERVICE, "tests"))

from fhe_heart.seal_client import SealClient  # noqa: E402
from fhe_heart.seal_server import FheInputError, SealServer  # noqa: E402
from test_fuzz import WEIGHTS, mutate  # noqa: E402


def campaign(name, rounds, seed, action):
    rng, counts, t0 = random.Random(seed), collections.Counter(), time.time()
    for _ in range(rounds):
        try:
            action(rng)
            counts["accepted"] += 1
        except FheInputError as exc:
            counts[f"rejected: {exc.code}"] += 1
        except Exception as exc:  # anything else is a finding
            counts[f"UNEXPECTED {type(exc).__name__}"] += 1
    print(name, dict(counts), f"{time.time() - t0:.0f}s", flush=True)
    return {"name": name, "rounds": rounds, "seed": seed, "outcomes": dict(counts)}


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    client = SealClient.create("web_logit")
    parms, cts = client.parms_bytes(), client.encrypt_features([0.1, 0.2, 0.3])
    server = SealServer(parms)
    cubic = SealClient.create("web_poly")
    cubic_cts, keys = cubic.encrypt_features([0.1, 0.2, 0.3]), cubic.relin_keys_bytes()
    cubic_server = SealServer(cubic.parms_bytes())
    poly = [0.5, 0.15, 0.0, -0.0015]
    results = [
        campaign("parameters", rounds, 101, lambda r: SealServer(mutate(r, parms), approved_only=True)),
        campaign("ciphertexts", rounds, 102,
                 lambda r: server.infer([mutate(r, cts[0]), cts[1], cts[2]], WEIGHTS, 0.1)),
        campaign("relinearization keys", max(1, rounds // 5), 103,
                 lambda r: cubic_server.infer(cubic_cts, WEIGHTS, 0.1, poly, mutate(r, keys))),
    ]
    server.infer(cts, WEIGHTS, 0.1)  # still healthy
    out = os.path.join(HERE, "..", "results", "security")
    os.makedirs(out, exist_ok=True)
    unexpected = sum(v for r in results for k, v in r["outcomes"].items() if k.startswith("UNEXPECTED"))
    with open(os.path.join(out, "fuzz.json"), "w", encoding="utf-8") as fh:
        json.dump({"campaigns": results, "process_survived": True, "unexpected_errors": unexpected}, fh, indent=1)
    print("unexpected errors:", unexpected)


if __name__ == "__main__":
    main()
