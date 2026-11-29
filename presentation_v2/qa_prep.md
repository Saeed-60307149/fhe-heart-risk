# Q&A practice: 12 likely questions

Answer in one sentence, give one reason, stop. If you do not know, say so and say how you would find out.
The panel has read the **submitted** report. The newest results and the latest literature-review steps were produced
with AI assistance: check them and be sure you can explain them.

### 1. Why does your report say something different from your slides? (slide 28)
Some results are newer than the report, and some statements in it needed correcting; the repository follows a corrected version. For example, the report's 13 MB and 164 MB came from an early pilot, and the browser version now sends about 330 KB. Slide 28 lists each difference; tell Dr. Shikfa before the defense.

### 2. Your report says 36 studies; what is the correct count? (slide 28)
Our records support 16 included studies, not 36. The 1,526 and 1,044 figures belong to an earlier broad search that was replaced before screening finished; the refined search has 43 records, 35 screened (one added by hand), 16 included, 6 not retrieved and 7 read in full. The last steps were AI-assisted and still need team checking.

### 3. Is the literature review complete?
No, it is still being updated through Capstone 2. Nine included studies have not been read in full, six reports could not be retrieved, and the refined search used IEEE Xplore and Scopus. So we say "none found", never "none exist".

### 4. What if the server cheats? (slide 26)
Encryption keeps values secret but does not prove the calculation was honest. A taken-over server could also send altered page code; the integrity checks catch altered files but not an attacker who controls the whole server. These remain open risks.

### 5. Could this go to a hospital now? (slide 27)
No. It is a research prototype and a screening signal, not a medical device. It needs an independent security assessment, a protected real deployment, real-network tests and medical validation.

### 6. Is 100% a guarantee? (slide 27)
No, it is a measurement on test patients from two public datasets. CKKS is approximate, so a score very close to the boundary could flip. Our stated pass mark is at least 90%.

### 7. Why not use the packed layout? (slide 22)
For now we keep one box per value, which needs no rotation keys and whose reply reveals only the score. Packed is lighter, but as built its reply holds part-sums that could reveal model weights, and it was measured at a larger setting. The final choice is open until after the security assessment.

### 8. How do you compare with Haq et al.? (slide 24)
We run their setting on our own laptop with our model instead of comparing published times. In the same layout it sends about 6 MB per patient against about 330 KB. Their hardware and tests differ, so we do not claim to be faster.

### 9. Why not the neural network? (slide 25)
It was not clearly better in repeated cross-validation. It also needed about five times more upload and far more server time. So it failed the three gates.

### 10. Has the security been assessed?
Not independently. We ran a self-check of the seven planned tests on one laptop, with AI assistance; it found and fixed a request-limit flaw. An independent assessment and a real deployment test are still to be done.

### 11. Why did you change the encryption setting, and is it secure?
The delivered setting is within all four 128-bit limit tables of the 2018 Homomorphic Encryption Security Standard. The earlier one passed the library's 128-bit check but was above two of those tables. We have not checked newer guidelines, and the new setting has less room for numerical error.

### 12. Did you use AI?
Answer truthfully, in your own words, following the course rules. The repository records AI help with planning, code, testing, documentation and the literature review, and these slides and scripts were also drafted with AI help. Agree as a team what each person did and checked, and ask Dr. Shikfa beforehand what the course allows.
