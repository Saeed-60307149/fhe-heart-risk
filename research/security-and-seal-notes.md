# Notes: SEAL documentation and the HE security standard (28 Nov 2026)

> Prepared by an AI assistant. It does **not** count as Saif or Hassan having done the reading task:
> read the two sources yourselves (links below) and use these notes to check your understanding.

## Sources actually read

| Source | What was read |
|---|---|
| [Homomorphic Encryption Standard (2018)](https://homomorphicencryption.github.io/assets/HomomorphicEncryptionStandard2018.pdf) | Parameter-selection text and Tables 1–4 (text extracted from the PDF; Table 1 starts on PDF page 24) |
| [SEAL 4.1.2 serialization example](https://raw.githubusercontent.com/microsoft/SEAL/v4.1.2/native/examples/7_serialization.cpp) | Whole file, via a fetch tool that reports short quotes |
| [SEAL 4.1.2 README](https://raw.githubusercontent.com/microsoft/SEAL/v4.1.2/README.md) | Compression and general warnings, same way |

**Not read:** the newer [security guidelines (ePrint 2024/463)](https://eprint.iacr.org/2024/463) that update the 2018 tables; SEAL's `SECURITY.md`.

## What SEAL says, and what we do

| SEAL 4.1.2 says | Our system | Our measurement |
|---|---|---|
| Zstandard or zlib compression is used if built in; Zstandard preferred for speed; "up to 50-60%" for CKKS with small primes | zstd on | Per-feature, N=4096: about 22% saved (41-bit primes; the quoted figure depends on the primes) |
| Only fresh **secret-key** ciphertexts (and keys) can be saved in seeded form; results computed by the server cannot | Browser uses secret-key seeded encryption; the server's reply is not seeded | Upload halves (648 KB to 326 KB, Cleveland) |
| Relinearization keys should be seeded to cut communication | Seeded (add-on mode only) | Sizes in `code/results/benchmarks/` |
| Compressed size of a secret key could in theory reveal information | The secret key is never saved or sent | n/a |
| Modulus switching to shrink a reply | Not covered by these two pages | We switch to the last level where possible; it saves nothing with a two-prime chain |

## The security standard and our settings

Maximum total modulus bits at **128-bit** security with a **ternary** secret:

| N | Table 1: classical, BKZ.sieve | Table 2: classical, BKZ.ADPS16 | Table 3: quantum, BKZ.qsieve | Table 4: quantum, BKZ.ADPS16 |
|---|---|---|---|---|
| 4096 | 109 | 88 | 101 | 82 |
| 8192 | 218 | 177 | 202 | 165 |
| 16384 | 438 | 353 | 411 | 329 |

Microsoft SEAL's `tc128` check (which node-seal and our server use) accepts the Table 1 limits.

| Our setting | Total bits (all primes) | Within |
|---|---|---|
| **Main method:** N=4096, 41+41 | 82 | **all four** (at the Table 4 limit) |
| Add-on: N=8192, 31+26+26+26+31 | 140 | all four |
| Pilot/reference: N=16384, 60+40×4+60 | 280 | all four |
| Haq-style (row H): N=8192, 31+26×6+31 | 218 | Table 1 only (at its limit) |
| Packed, compared only: N=4096, 54+54 | 108 | Table 1 only |
| Previous main setting (27 Nov): 46+46 | 92 | Tables 1 and 3 only |

## The decision (28 Nov, #29): 41+41 at scale 2^22

**Tested** (`code/benchmarks/security_margin.py`, results in `code/results/benchmarks/security_margin.json`): every
test patient of both datasets, 5 repeats with new keys, pass = 100% decision match and score error ≤ 0.01.
All of 44+44 (2^22 to 2^26), 43+43, 42+42 and 41+41 (2^22, 2^23) passed.

| Option | Tables met | Largest score error seen | Upload |
|---|---|---|---|
| 46+46, 2^26 (previous) | 1, 3 | 0.0008 | 354 KB |
| 44+44, 2^24 | 1, 2, 3 | 0.0012 | not measured in the browser |
| **41+41, 2^22 (chosen)** | **1, 2, 3, 4** | **0.0026** (0.0037 at 2^23) | **326 KB** |

**Why 41+41 for this project:** (a) health data stays sensitive for many years, so meeting the quantum tables too is
worth having, and no table is left to argue about; (b) it is the smallest upload; (c) every decision matched, with
the error about 4 times inside our limit. **What we give up:** some numerical margin compared with 46+46. A decision
can differ only for a patient whose score is within about 0.003 of the boundary (0.07 points of probability at 50%),
where the model itself is undecided. The room for large scores is unchanged (about ±64; test scores are far smaller,
and the page rejects absurd results).

**Limits of this argument:** these are the 2018 tables; the 2024 guidelines were not read. Meeting a table is not a
certification of the system. Packed and Haq-style settings are comparison runs only.

## For the team's reading task

1. Saif: SEAL serialization example, then check the table "What SEAL says, and what we do".
2. Hassan: the standard's parameter section and Tables 1–2; then check the second table above.
3. Both: skim the 2024 guidelines to see whether the limits changed, then add both sources to `reading-list.md` under your name.
