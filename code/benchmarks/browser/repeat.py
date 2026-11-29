"""Repeats the main browser-benchmark settings several times and reports the median and range,
then works out how long the same bytes would take on some example networks.

    python benchmarks/browser/repeat.py --runs 5 --label my-laptop

Writes results/benchmarks/timings/<label>.json and .md. Run it on another computer to compare
(setup in code/README.md). The network times are CALCULATED from the measured sizes
(size / speed + one round trip). They are not measurements of a real network.
"""
import argparse
import json
import os
import statistics
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from run_all import keep_awake  # noqa: E402

OUT = os.path.join(HERE, "..", "..", "results", "benchmarks", "timings")
SETTINGS = ["row0-pf", "row4-pf", "row5-pf", "row5-pk", "rowH-pf"]
# name: (upload Mbit/s, download Mbit/s, round-trip ms)
NETWORKS = {"fast office (100/100 Mbit/s, 10 ms)": (100, 100, 10),
            "ordinary broadband (20/50 Mbit/s, 30 ms)": (20, 50, 30),
            "slow link (5/10 Mbit/s, 80 ms)": (5, 10, 80)}
TIMES = ["encrypt_ms", "server_ms", "server_total_ms", "decrypt_ms"]


def one_run(configs_path, out_path):
    with open(out_path + ".log", "w") as log:
        p = subprocess.run([sys.executable, "-u", os.path.join(HERE, "run.py"), "--configs", configs_path,
                            "--out", out_path], stdout=log, stderr=log, timeout=1500)
    if p.returncode != 0 or not os.path.exists(out_path):
        return None
    with open(out_path) as fh:
        data = json.load(fh)
    entry = data["results"][0]
    if any(d.get("error") for d in entry["datasets"].values()):
        return None
    return entry, data["environment"]


def network_ms(up_bytes, down_bytes, network):
    up, down, rtt = network
    # base64 inside JSON makes each message about 4/3 of the raw size
    return rtt + 1000 * 8 * 4 / 3 * (up_bytes / (up * 1e6) + down_bytes / (down * 1e6))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=5)
    ap.add_argument("--label", required=True, help="short name of this computer, e.g. my-laptop")
    args = ap.parse_args()
    keep_awake()
    with open(os.path.join(HERE, "configs.json")) as fh:
        configs = {c["id"]: c for c in json.load(fh)}
    tmp = tempfile.mkdtemp(prefix="repeat-")
    collected, environment, failures = {s: [] for s in SETTINGS}, None, []
    # one pass over all settings per run, so slow moments spread over every setting
    for run in range(1, args.runs + 1):
        for setting in SETTINGS:
            one = os.path.join(tmp, "one.json")
            with open(one, "w") as fh:
                json.dump([configs[setting]], fh)
            result = one_run(one, os.path.join(tmp, f"{setting}-{run}.json")) \
                or one_run(one, os.path.join(tmp, f"{setting}-{run}-retry.json"))
            if result is None:
                failures.append(f"{setting} run {run}")
                print("FAILED", setting, run, flush=True)
                continue
            collected[setting].append(result[0])
            environment = result[1]
            print(f"run {run}/{args.runs} {setting} done", flush=True)

    summary = {}
    for setting, entries in collected.items():
        if not entries:
            continue
        summary[setting] = {}
        for ds in entries[0]["datasets"]:
            rows = [e["datasets"][ds] for e in entries]
            first = rows[0]
            stats = {t: {"median": statistics.median(r[t] for r in rows),
                         "min": min(r[t] for r in rows), "max": max(r[t] for r in rows)} for t in TIMES}
            keys = first["galois_key_bytes"] + first["relin_key_bytes"]
            stats.update({"runs": len(rows), "upload_bytes": first["upload_bytes"], "key_bytes": keys,
                          "result_bytes": first["result_bytes"],
                          "decision_match_all_runs": min(r["decision_match"] for r in rows),
                          "calculated_network_ms": {n: {
                              "first_patient": network_ms(first["upload_bytes"] + keys, first["result_bytes"], v),
                              "each_further_patient": network_ms(first["upload_bytes"], first["result_bytes"], v)}
                              for n, v in NETWORKS.items()}})
            summary[setting][ds] = stats

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, f"{args.label}.json"), "w") as fh:
        json.dump({"runs_requested": args.runs, "failures": failures, "environment": environment,
                   "settings": summary}, fh, indent=1)

    lines = [f"# Repeated timings: {args.label}", "",
             f"{args.runs} runs of each setting. {environment['platform']}; client and server on one computer.",
             "Times are the median (lowest to highest) of the runs, in ms. Failed runs: "
             + (", ".join(failures) or "none") + ".", ""]
    for ds in ("cleveland", "edinburgh"):
        lines += [f"## {ds}", "", "| Setting | Runs | Encrypt | Server calc | Server total | Decrypt | Match |",
                  "|---|---|---|---|---|---|---|"]
        for setting, per in summary.items():
            s = per[ds]
            cells = [f"{s[t]['median']:.1f} ({s[t]['min']:.1f}-{s[t]['max']:.1f})" for t in TIMES]
            lines.append(f"| {setting} | {s['runs']} | " + " | ".join(cells) + f" | {s['decision_match_all_runs']:.0%} |")
        lines += ["", "**Calculated network time** (first patient / each further patient, in seconds; not measured):", "",
                  "| Setting | " + " | ".join(NETWORKS) + " |", "|---" * (len(NETWORKS) + 1) + "|"]
        for setting, per in summary.items():
            cells = [f"{v['first_patient'] / 1000:.2f} / {v['each_further_patient'] / 1000:.2f}"
                     for v in per[ds]["calculated_network_ms"].values()]
            lines.append(f"| {setting} | " + " | ".join(cells) + " |")
        lines.append("")
    with open(os.path.join(OUT, f"{args.label}.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    print("saved", args.label, "failures:", failures)


if __name__ == "__main__":
    main()
