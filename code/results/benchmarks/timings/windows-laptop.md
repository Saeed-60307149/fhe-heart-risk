# Repeated timings: windows-laptop

5 runs of each setting. Windows-11-10.0.26200-SP0; client and server on one computer.
Times are the median (lowest to highest) of the runs, in ms. Failed runs: none.

## cleveland

| Setting | Runs | Encrypt | Server calc | Server total | Decrypt | Match |
|---|---|---|---|---|---|---|
| row0-pf | 5 | 359.6 (333.3-426.9) | 15.1 (13.6-17.4) | 73.2 (63.4-82.4) | 5.2 (3.7-6.1) | 100% |
| row4-pf | 5 | 34.9 (27.6-61.9) | 0.7 (0.6-1.3) | 29.2 (21.2-51.0) | 1.2 (0.9-1.9) | 100% |
| row5-pf | 5 | 14.5 (11.4-26.3) | 0.7 (0.6-1.4) | 30.8 (23.0-50.9) | 1.2 (0.9-2.0) | 100% |
| row5-pk | 5 | 1.4 (1.1-1.7) | 2.4 (1.9-6.4) | 13.9 (8.7-38.6) | 1.4 (1.1-1.6) | 100% |
| rowH-pf | 5 | 435.1 (263.1-538.1) | 12.4 (7.7-16.1) | 124.9 (83.0-167.6) | 16.3 (8.6-19.6) | 100% |

**Calculated network time** (first patient / each further patient, in seconds; not measured):

| Setting | fast office (100/100 Mbit/s, 10 ms) | ordinary broadband (20/50 Mbit/s, 30 ms) | slow link (5/10 Mbit/s, 80 ms) |
|---|---|---|---|
| row0-pf | 1.86 / 1.86 | 9.17 / 9.17 | 36.71 / 36.71 |
| row4-pf | 0.09 / 0.09 | 0.39 / 0.39 | 1.55 / 1.55 |
| row5-pf | 0.05 / 0.05 | 0.22 / 0.22 | 0.85 / 0.85 |
| row5-pk | 0.05 / 0.02 | 0.19 / 0.06 | 0.74 / 0.21 |
| rowH-pf | 0.72 / 0.72 | 3.42 / 3.42 | 13.75 / 13.75 |

## edinburgh

| Setting | Runs | Encrypt | Server calc | Server total | Decrypt | Match |
|---|---|---|---|---|---|---|
| row0-pf | 5 | 243.6 (195.0-388.7) | 11.0 (8.6-17.9) | 50.9 (38.7-78.5) | 5.0 (2.8-5.5) | 100% |
| row4-pf | 5 | 23.6 (18.5-41.6) | 0.5 (0.4-0.9) | 22.0 (14.0-30.4) | 1.0 (0.8-1.7) | 100% |
| row5-pf | 5 | 9.7 (7.6-16.5) | 0.5 (0.4-0.9) | 25.1 (18.0-34.0) | 1.0 (0.8-1.6) | 100% |
| row5-pk | 5 | 1.3 (1.0-1.4) | 2.3 (1.9-2.4) | 11.4 (10.5-13.4) | 1.2 (1.0-1.2) | 100% |
| rowH-pf | 5 | 227.4 (178.4-409.7) | 7.6 (5.8-13.2) | 78.7 (62.0-126.3) | 11.1 (8.4-22.7) | 100% |

**Calculated network time** (first patient / each further patient, in seconds; not measured):

| Setting | fast office (100/100 Mbit/s, 10 ms) | ordinary broadband (20/50 Mbit/s, 30 ms) | slow link (5/10 Mbit/s, 80 ms) |
|---|---|---|---|
| row0-pf | 1.30 / 1.30 | 6.38 / 6.38 | 25.53 / 25.53 |
| row4-pf | 0.06 / 0.06 | 0.29 / 0.29 | 1.11 / 1.11 |
| row5-pf | 0.04 / 0.04 | 0.16 / 0.16 | 0.63 / 0.63 |
| row5-pk | 0.05 / 0.02 | 0.19 / 0.06 | 0.74 / 0.21 |
| rowH-pf | 0.51 / 0.51 | 2.41 / 2.41 | 9.68 / 9.68 |
