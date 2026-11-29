"""Can the main method stay within the security standard's cautious Table 2 (88 total bits at N=4096)?

Tries two-prime chains at or below 88 bits (and the 92-bit setting for comparison) on every test
patient, with the same pass rule as the sweep, repeated with fresh keys to see the margin.

    python benchmarks/security_margin.py      -> results/benchmarks/security_margin.json
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import sweep as S  # noqa: E402

# (chain, scale bits)
CANDIDATES = [([46, 46], 26),
              ([44, 44], 22), ([44, 44], 23), ([44, 44], 24), ([44, 44], 25), ([44, 44], 26),
              ([43, 43], 24), ([42, 42], 23),
              ([41, 41], 22), ([41, 41], 23)]
REPEATS = 5


def main():
    problems = [C.load_problem(d) for d in C.DATASETS]
    rows = []
    for chain, bits in CANDIDATES:
        row = {"N": 4096, "chain": chain, "scale_bits": bits, "total_bits": sum(chain), "datasets": {}}
        try:
            for pr in problems:
                runs = [S.run(pr, 4096, chain, bits, "per_feature", False) for _ in range(REPEATS)]
                row["datasets"][pr["name"]] = {
                    "patients_per_repeat": len(pr["X"]), "repeats": REPEATS,
                    "lowest_decision_match": min(r["decision_match"] for r in runs),
                    "worst_max_abs_error": max(r["max_abs_error"] for r in runs),
                    "upload_bytes_zstd_public_key": runs[0]["upload_bytes_zstd"]}
            row["pass"] = all(d["lowest_decision_match"] == 1.0 and d["worst_max_abs_error"] <= C.MAX_SCORE_ERROR
                              for d in row["datasets"].values())
        except Exception as exc:
            row["pass"], row["error"] = False, str(exc)[:200]
        rows.append(row)
        d = row["datasets"]
        print(chain, bits, "pass" if row["pass"] else "fail",
              " ".join(f"{k}: match={v['lowest_decision_match']:.4f} err={v['worst_max_abs_error']:.1e}" for k, v in d.items()),
              row.get("error", ""), flush=True)
    with open(os.path.join(C.OUT_DIR, "security_margin.json"), "w") as fh:
        json.dump({"criterion": {"decision_match": 1.0, "max_abs_error": C.MAX_SCORE_ERROR},
                   "table2_limit_bits_n4096_ternary": 88, "rows": rows}, fh, indent=1)


if __name__ == "__main__":
    main()
