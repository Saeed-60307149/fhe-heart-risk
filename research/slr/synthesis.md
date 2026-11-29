# SLR synthesis: answers to RQ1–RQ4 (28 Nov 2026)

Built from [`data-extraction.csv`](data-extraction.csv) and the decisions in
[`refined-2026-10-29/screening-decisions.csv`](refined-2026-10-29/screening-decisions.csv).

> **AI assistance.** The steps completed on 28 Nov (screening the last 4 records, retrieval attempts, the second check
> of exclusions, quality scores and this rewrite) were done by **an AI assistant that is not a team member**.
> They are marked `AI-assisted` in the files. A report that uses them must say so and follow the course rules on AI use.

**How solid each statement is:**

| Level | Meaning | Records |
|---|---|---|
| **V** | Full text read (V-partial: some tables through an automated summary, key claims re-checked) | 7: P024 AutoPro-RHC, P034 GuardML, P005 Nguyen, P035 Kim 2018, P009 MediVault, P002 Dziri, P033 Sayyad |
| **A** | Abstract only | 7: P006, P026, P013, P001, P014, P008, P018 |
| **S** | The reviewers' own notes, not re-checked | 2: P028, P019 |

## The review in numbers

43 records from IEEE Xplore and Scopus, 34 after removing duplicates, plus Kim 2018 by hand = **35 screened:
16 included** (14 FHE or hybrid HE, 2 additive-only "partial HE"), **13 excluded, 6 reports not retrieved**
(P007, P010, P031, P004, P017, P029). See [`refined-2026-10-29/prisma-flow.md`](refined-2026-10-29/prisma-flow.md).

## Warnings about particular records

- **P013 (Amer et al.) carries an expression of concern** in its indexed abstract: the journal is reassessing its
  methodology, data and results. It stays listed as included, but **no conclusion here relies on it**.
- **P004** (not retrieved) presents "the Guard ML framework" under authors other than GuardML's: possible duplication.
- **P001**'s abstract names CKKS together with Concrete ML, which is built on a different scheme (TFHE).
- **P033** is weak evidence: 16 heart samples, no encryption parameters, unrelated works in its reference list.
- **P005** extends P034 by the same authors with the same results: count them once.
- **P026**: the 93.4% encrypted accuracy in an early note is not in the abstract; do not cite it.

## RQ1 – Which FHE schemes and libraries?

| Scheme | Records (level) |
|---|---|
| CKKS | Dziri (TenSEAL, V), Kim 2018 (HEAAN, V), Naresh and Reddi (TenSEAL, A), Gaddam (A, but see warning) |
| TFHE | AutoPro-RHC (Concrete ML, V) |
| BFV with the PASTA cipher (hybrid HE) | GuardML, Nguyen (Microsoft SEAL, V) |
| BGV or CKKS, not stated | Sayyad (HElib, V) |
| Scheme not stated or not seen | Cenitta (A), Harb (A), Amer (A), TrustFedHealth (A), Singh (S), Wang (S) |
| Partial HE (Paillier, addition only) | MediVault (V), Akter (A) |

**Finding:** CKKS is the usual choice for real-valued clinical features. BFV and TFHE work needs integer
quantisation. No record read in full combines a browser library (node-seal) with TenSEAL.

## RQ2 – Models, sigmoid handling, encrypted vs plain accuracy

| Record | Model | Sigmoid / non-linearity | Plain vs encrypted | Level |
|---|---|---|---|---|
| Dziri | LR, SVM, trees, forest, small network | LR: cubic 0.5+0.197z−0.004z³ | LR identical on 3 heart datasets (Cleveland 0.8525, agreement 100%); network 2–5 points lower | V |
| AutoPro-RHC | SVC, LR, XGBoost, tree | none stated | identical metrics in its tables | V-partial |
| GuardML | one linear layer | sigmoid in training | 88.2% float, 87.4% integer, 87.55% encrypted (2,000 inputs) | V-partial |
| Sayyad | neural network | not reported | MNIST equal; heart 15/16, no plain figure | V |
| Kim 2018 | LR **training** | least-squares polynomial | Edinburgh accuracy 91.04%, AUC 0.958; states quality comparable to unencrypted | V |
| Harb | network with learned activation estimator | learned estimator | UCI heart 85.25% under encrypted inference; better than polynomial estimators | A |
| Naresh and Reddi | logistic regression | not seen | within 1–3% of non-HE on three datasets | A |
| Cenitta | CNN | not seen | 94.2% (no plain/encrypted split) | A |
| Akter | k-medoids (Paillier) | n/a | heart 82.50% | A |

**Finding:** where both numbers are shown, encrypted **linear** models match plaintext, and the loss appears when
non-linear parts are replaced by rough approximations (Dziri's network, GuardML's integer model). This supports our
choice: logistic regression, an exact sigmoid applied after decryption, and a fitted cubic only as an add-on.
The test sets are small.

## RQ3 – Reported computing costs

| Record | Reported cost | Level |
|---|---|---|
| Dziri (CKKS, N=16384 for LR) | LR test-set inference 20.99 s on Cleveland vs 0.041 s plain; no sizes; hardware not stated | V |
| AutoPro-RHC (TFHE) | FHE inference 61–521 s by model and server (unit unclear); no ciphertext or key sizes | V-partial |
| GuardML / Nguyen (hybrid BFV) | about 12 s per sample on the server; ciphertext about 1.8 MB, public key 2.06 MB; Nguyen: N=16384 | V-partial |
| Sayyad (HElib) | heart 0.004 s per sample; no sizes | V |
| Kim 2018 (training, N=2^16, 80-bit) | 3.6 min and 0.02 GB vs 114 min and 0.69 GB for the earlier method | V |
| MediVault (Paillier, 1024-bit) | encryption, aggregation, decryption times and payload sizes for model updates | V |
| Cenitta | 420 ms average encrypted inference | A |
| Wang (trees) | about 84 ms user, 66 ms cloud | S |

**Finding:** costs are reported unevenly: parameters are often missing, ciphertext and key sizes are rare, and tasks
and machines differ, so the numbers **cannot be ranked against each other or against ours**. This is the gap RQ-B
fills: one setup, all costs, side by side.

## RQ4 – Keys, client-side encryption, workflow

| Record | Keys | Real, separate client? | Level |
|---|---|---|---|
| AutoPro-RHC | patient encrypts and decrypts; generation not stated | no (future work) | V-partial |
| GuardML / Nguyen | analyst or trusted hardware generates keys, sends evaluation key | no (one desktop) | V-partial |
| Dziri, Sayyad | not described | no system described | V |
| Kim 2018 | client encrypts (protocol description) | timed on one machine | V |
| MediVault | peers send encrypted updates (federated learning) | prototype on one machine | V |
| Others | not seen | not seen | A / S |

**Finding:** in the 7 records read in full, none runs the encryption **in a web browser** or measures a separate client
device. Key sizes are rarely reported (GuardML gives a public-key size). This is the gap RQ-C addresses. It is a
statement about the records read, not about all research.

## Quality assessment

Protocol checklist Q1–Q5 (aims; scheme, library and parameters; dataset; accuracy and performance; plaintext
comparison). Only the **7** records read in full are scored ([`quality-assessment.csv`](quality-assessment.csv)):
five score 4.5 of 5, Dziri 4.0, Sayyad 3.5; none is below the 2.5 flag. The other **9** are left unscored: scoring
from an abstract would be guesswork. The extraction form lists different questions; the protocol's list was used.

## What this means for the project

1. **Design supported:** CKKS for real-valued features; linear model; sigmoid outside encryption.
2. **Gap:** parameters, key sizes and real-client evidence are mostly missing in what was read in full.
3. **Cost improvement:** shown by our own measurements (`code/results/benchmarks/`), not by the literature. The
   parameter-sweep evidence that motivated Track 1 is Haq et al. 2025, **outside this review**.
4. **Not to cite for results:** Amer (expression of concern), Sayyad (weak), Cenitta's 93.4%.

## What the SLR does not give

The refined search **did not return** Haq et al. 2025 (its abstract says "medical tabular data", not "heart disease");
the paper was supplied by hand. It does appear in the superseded 10 Oct broad Scopus export
(`research/slr/exports/Scopus_2026-10-10.ris`).

## Limitations (for the report)

- Two databases only (IEEE Xplore, Scopus); PubMed dropped.
- The refined strings can miss heart-data papers that do not say "heart disease".
- One reviewer per record; no inter-rater agreement. The second check of exclusions was done by an **AI assistant**
  (9 exclusions; 2 had a team second reader). P025 could not be verified, and the 2 exclusions the assistant itself
  made on 28 Nov have **no second check**.
- **6 reports not retrieved** (no open copy; UDST library access not tried). Protocol v5 would hold them until access
  is arranged.
- 9 of 16 included studies were not read in full and are not quality-scored.
- Dziri was read as an open preprint, which may differ from the published version.
- Backward snowballing of the 3 excluded reviews was not done.

## If someone with library access has an hour

Five included papers are **open access** but blocked the automated tool; they open in a normal browser: Naresh and
Reddi (P014), Cenitta (P026), Harb (P008), Akter (P018), Amer (P013). With their PDFs, 5 more can be read and scored.
Then try the 6 not-retrieved reports through the UDST library, and re-run `scripts/prisma_counts.py --write`.
