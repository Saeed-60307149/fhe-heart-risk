# Security self-assessment (28 Nov 2026)

The 7-test plan in [`design/threat-model.md`](../../../design/threat-model.md) section 6, run on one Windows laptop with
every part on `127.0.0.1`.

> **What this is not.** It was prepared and run by an AI assistant at the team's request. It is not an
> independent review or a penetration test, and no deployed system was tested. The security owner (Naif) should review
> it and repeat the runs.

## Findings

| # | Finding | Severity (our rating) | State |
|---|---|---|---|
| F1 | **Rate-limit bypass.** The limit was counted per address **and token text**, before the token was checked. Confirmed live: 100 requests with a new made-up token each were all processed (100 × 401, no 429), allowing unlimited token guessing and flooding | High for a deployed system | **Fixed**; regression test. Same 100 requests now get 429 once the limit is reached |
| F2 | "Approved settings only" compared the **sizes** of the primes, not their values (T7) | Low | **Fixed**; exact primes; test |
| F3 | The internal calculation service had no body-size limit of its own | Low (localhost only) | **Fixed**; test |
| F4 | pytest 8.4.2 had a known vulnerability (PYSEC-2026-1845). Test tool only | Low | **Fixed**: pytest 9.x |
| F5 | Total modulus of the then main setting (92 bits, N = 4096) was above the standard's Tables 2 and 4; within Table 1, which SEAL checks | Low | **Fixed**: now 41+41 (82 bits), within all four tables: [`research/security-and-seal-notes.md`](../../../research/security-and-seal-notes.md) |

## Results by test

| Test | How | Result |
|---|---|---|
| 1. Server never has a secret key | Automated test (`test_no_secret_on_server.py`) | Pass |
| 2. No readable patient data on the server side | `security/live_tests.py`: 5 predictions through recording forwarders; searched both network hops, both logs and the **memory of both server processes** for 84 forms of the 13 raw values, 13 scaled values, score and probability. In each of the 6 places a value known to be there was also found | Pass: no secret found. No token or ciphertext in logs; no temporary folders left |
| 3. Bad, oversized, wrong-setting input | Automated tests; `security/fuzz_long.py 5000`: 11,000 damaged parameters, ciphertexts and keys; 2,000 damaged gateway bodies | Pass: no crash, no unexpected error, no 5xx from the gateway. Some damaged inputs are accepted (below) |
| 4. Rate limit, quota, load | Automated tests and live runs | Pass: of 200 guessing requests, 20 reached the token check and 180 got 429. Of 96 requests sent 24 at once, 5 were served and 91 got 429 (in an earlier run one connection closed early instead); healthy afterwards. 49 MB body: 413 |
| 5. Page policy, integrity, libraries | Automated tests; `security/web_integrity_test.py` in headless Edge; `npm audit`, `pip-audit` | Pass: the real page works for both datasets and both modes. For each of 3 altered scripts the gateway refused to start, and with that check off the browser did not run the app. `npm audit`: 0. `pip-audit`: 0 after F4 |
| 6. Authentication and web origins | Automated tests | Pass |
| 7. Same decisions after library changes | CI end-to-end; benchmark decision match | Pass on the pinned versions |
| (T5) HTTPS mode | `live_tests.py` with a throw-away certificate | TLS 1.3, HSTS header sent; plain HTTP on the same port does not answer |

## Reading the results honestly

- **Fuzzing:** damaged ciphertext bytes were accepted in 1,044 of 5,000 cases (keys: 231 of 1,000). Encryption does not
  prove data is intact; a damaged but well-formed ciphertext gives a wrong number (threat T6). For parameters, 813 of
  5,000 were accepted; after F2 the service accepts only the exact approved numbers, so these were harmless byte changes.
- **Memory search:** a snapshot after the requests. It cannot show what memory held at every moment.
- **Load:** small and local. It shows the limits act, not how much real traffic the system can carry.
- **Integrity:** protects against altered files, **not** against an attacker who controls the server (T4 stays High).

## Still not covered

Independent review; a deployed system (real certificate, reverse proxy, firewall, secrets handling); user accounts
(tokens are static); limits across many addresses or several processes; verifiable computation (T6).

Raw outputs: [`live.json`](live.json), [`web_integrity.json`](web_integrity.json), [`fuzz.json`](fuzz.json).
