# Q&A preparation

**How to answer (course lecture): answer in one sentence, give one reason or piece of evidence, stop**, and ask
"Does that answer your question?" If you do not know, say so and say how you would find out.

Facts follow the repository (commit `80ff4d2`), which uses the corrected report. The panel has read the **submitted**
report, which differs (supplementary slide 30).

> **Before the defense:** the newer results (the 41/41 setting, the security self-check, the last literature-review
> steps and the repeated timings) were produced with AI assistance. Check them and make sure you can explain them.

## The lecture's six question types

### 1. Why this method? (first: Saeed; slides 10, 31)
**Answer:** We use CKKS homomorphic encryption with logistic regression because the server can do the whole score by multiplying and adding locked numbers.
**Support:** It needs one multiplication level, and no stronger model we tested was clearly better.

### 2. How will you know it works? (first: Hassan; slides 11, 15)
**Answer:** We compare every encrypted decision with the ordinary model's decision, and need at least 90% to match.
**Support:** All tested patients matched (100%), and cost is compared with Haq's setting run on our own laptop (5.9 MB against 326 KB).

### 3. What if it fails? (first: Owais; slide 19)
**Answer:** Each open risk has a fallback.
**Support:** A weak browser: a Node or Python client. A slow network: the measured packed option. A stronger model not worth it: we already keep logistic regression.

### 4. What is new here? (first: Naif or Saif; slide 9)
**Answer:** A separate hospital web browser, with settings tested step by step and costs reported including keys and browser times.
**Support:** Among the studies we read in full, we found none with a browser client. We say "none found", not "none exist".

### 5. What have you done so far? (first: Hassan; slides 14–16)
**Answer:** The system works on a laptop, and the cost and model tests are done.
**Support:** 326 KB per Cleveland patient instead of 16.3 MB, every tested decision unchanged, 64 automated tests.

### 6. Who did what? (everyone; slide 21)
**Answer:** Each member states their own real part, using the roles on slide 21.
**Support:** Fill slide 21 truthfully first. Do not claim work you did not do or cannot explain.

## The hard questions

### 7. Did you use AI?
**Answer truthfully, in your own words, following the course rules.** The repository records that an AI assistant helped with planning, code, testing, documentation and the literature review, and these slides and scripts were also drafted with AI help. Agree as a team what each person did and checked, and **ask Dr. Shikfa beforehand what the course allows.**

### 8. Why do your slides differ from your report? (slide 30)
**Answer:** Some results are newer than the report, and some statements in it needed correcting.
**Support:** For example, the report's 13 MB and 164 MB came from an early pilot; the browser version now sends 326 KB, and packed needs only 241 KB of keys.

### 9. Your report says 36 studies. How many did you include? (first: Saif)
**Answer:** Our records show 16 included; we cannot support the figure of 36.
**Support:** The recorded refined search had 43 records, 35 screened, 16 included and 6 we could not obtain; 7 were read in full, and the last steps were AI-assisted and still need our checking. The 1,526 and 1,044 figures belong to an earlier broad search we replaced. *Raise this with Dr. Shikfa before the defense.*

### 10. The report says the pass mark is 100%. Which is right?
**Answer:** Our current plan uses at least 90%.
**Support:** Every encrypted test reached 100%, so the results pass either way. *Agree this wording and tell Dr. Shikfa.*

### 11. Why not the packed layout, if it is lighter? (slide 24)
**Answer:** We deliver one box per value for now.
**Support:** It needs no rotation keys and the reply reveals only the score; as built, a packed reply holds part-sums that could reveal model weights. Packed was also measured at a larger setting that meets only one of the security standard's four tables. The decision stays open.

### 12. Is 100% a guarantee? (slide 29)
**Answer:** No.
**Support:** It is a measurement on test patients from two public datasets; a score very close to the boundary could flip because CKKS is approximate.

### 13. How do you compare with Haq et al.? (slide 26)
**Answer:** We compare by running their setting on our own laptop, not by comparing their published times.
**Support:** In the same layout it sends 5.9 MB per patient against our 326 KB; their machine and tests differ.

### 14. What if the server cheats? (slide 28)
**Answer:** Encryption does not prove the server calculated honestly.
**Support:** A hacked server could also send altered page code; our integrity checks do not stop an attacker who controls the whole server. These stay open risks.

### 15. Has security been tested? Your report says it is planned. (slide 28)
**Answer:** We ran a self-check, but no independent assessment.
**Support:** It ran the seven planned tests on one laptop with AI assistance, and found a request-limit flaw that was fixed. No real deployment was tested.

### 16. Is the encryption secure enough, and why did the setting change?
**Answer:** The main setting is within all four 128-bit limit tables of the 2018 security standard.
**Support:** The earlier one was above two of them. We have not checked newer guidelines, and the new setting has less room for numerical error.

### 17. Why not the neural network? (slide 27)
**Answer:** It was not clearly better, and cost much more.
**Support:** Over 100 test rounds per dataset no candidate beat logistic regression by more than the spread, and the network sent about five times more data.

### 18. Could a hospital use this now? (slide 29)
**Answer:** No, it is a research prototype and a screening signal, not a medical device.
**Support:** It needs an independent security review, a protected real deployment, real-network tests and medical validation.
