# Rehearsal sheet

Planned time **13:20** of 15:00 (the course lecture advises finishing at 13–14 minutes). No demo.

## Team plan

| Speaker | Sections | Slides | Starts | Must finish by |
|---|---|---|---|---|
| Naif | Introduction | 1–4 | 0:00 | 1:50 |
| Saif | Project scope, background | 5–9 | 1:50 | 4:30 |
| Saeed | Methodology: system and objectives | 10–11 | 4:30 | 6:45 |
| Sarim | Methodology: testing, security and ethics | 12–13 | 6:45 | 8:25 |
| Hassan | Expected outcome and results | 14–16 | 8:25 | 10:30 |
| Owais | Challenges, Gantt chart, feasibility | 17–19 | 10:30 | 12:40 |
| Naif | Summary and close | 20–23 | 12:40 | 13:20 |

**Handover sentences**

- After slide 4 (Naif): "Saif starts with the scope."
- After slide 9 (Saif): "Saeed will explain our method."
- After slide 11 (Saeed): "Sarim explains how we choose settings and handle security."
- After slide 13 (Sarim): "Hassan shows the outcomes."
- After slide 16 (Hassan): "Owais continues with challenges, timeline and feasibility."
- After slide 19 (Owais): "Naif will close."

**Cut list, if you are running late (in this order):** 1) slide 17: say "We learned to fix versions, measure rather than assume, and test fairly." 2) slide 8: say only "one fixed setting for every model". 3) slide 13: name the three risks and move on.

**Who answers first:** introduction and security threats: Naif · scope and literature: Saif · system: Saeed · testing and security self-check: Sarim · results: Hassan · timeline and feasibility: Owais. *(Change this to match who really did the work.)*

**Supplementary slides** (in the slide show, type the number and press Enter):

- 24: Why not switch to the packed layout?
- 25: How did each setting change the numbers?
- 26: Is it faster than Haq et al., and where are their figures weak?
- 27: What would the neural network cost?
- 28: What protections are in place, and what is missing?
- 29: Is 100% guaranteed, and is this ready for a hospital?
- 30: Why do your slides differ from your report?
- 31: How is the whole system built?

**Rehearsals:** three full timed run-throughs, aloud and standing, with handovers; one in front of Dr. Shikfa if possible. Learn the first 30 seconds well.

**On the day:** arrive 15 minutes early · charged laptop and HDMI/USB-C adapter · PDF and PPTX on a USB stick and in the cloud · file open on slide 1 · clicker tested · dress as for a job interview · **upload to the FP folder on D2L by Thursday 3 December, 11:59 PM**.

**Before then:** fill the contributions table on slide 21 and delete its orange box.

<div style="page-break-after: always"></div>

## Naif: slides 1, 2, 3, 4, 20, 21, 22, 23 (2:30)

### Slide 1 (0:10): Privacy-Preserving Heart Disease Risk Prediction Using Fully Homomorphic Encryption and Machine Learning

Good morning. Our project predicts heart disease risk while the patient's data stays encrypted. We are six students.

### Slide 2 (0:30): Mr. Yusuf’s heart check needs data that an outside company would have to read

Meet Mr. Yusuf, an invented patient at City Hospital. Salma, a clinician, wants a quick second opinion on his heart risk. An outside prediction service could answer in seconds, but only after reading his details. It is like asking an accountant to add up your bills. The sum is easy, but your privacy is gone.

*Reminder (not spoken): Mr. Yusuf and Salma are invented.*

### Slide 3 (0:40): Patient data keeps leaking from the companies that hold it

This risk is real. In 2018 MedEvolve, a billing and records company, left a file server open. Over two hundred thousand patients were affected. In 2023 it paid three hundred and fifty thousand dollars to the US health regulator. These were stored data leaks. We do not claim our system would have stopped them. We aim to remove a prediction service's need to hold readable patient data.

*Reminder (not spoken): MedEvolve: its own notice says the file was reachable 29 March to 4 May 2018; the US regulator says the server was open from 1 January 2018. The regulator counted 230,572 people. Confirm the 2023 settlement year. Change Healthcare 192.7 million is the HHS portal figure reported by HIPAA Journal. Never say our system would have prevented these.*

### Slide 4 (0:30): In our design the hospital locks the data, and the server calculates without opening it

Ordinary encryption protects data while it travels, but the service must unlock it to calculate. In our design, the hospital locks the data and the server calculates without unlocking it. We will show the problem we scoped, what exists, our method, our early results, and why we can finish. Saif starts with the scope.

**Handover cue:** Saif starts with the scope.

### Slide 20 (0:25): Mr. Yusuf’s data never left City Hospital readable, and the check sent 326 KB

Back to Mr. Yusuf. The problem is that prediction services must read patient data. We deliver encrypted prediction from the hospital's browser, at about three hundred and twenty-six kilobytes per patient. We know it works when decisions match and costs follow our fixed rule.

### Slide 21 (0:10): Each member can explain their own part of the work

This slide shows who did what. Each member can explain their own part.

*Reminder (not spoken): THE TEAM MUST FILL THIS TABLE before the defense, marking only what each person really did, and agree a truthful line about AI assistance.*

### Slide 22 (0:05): Acknowledgments and key references

We thank Dr. Shikfa, the course team and UDST.

### Slide 23 (0:00): Thank you, we welcome your questions

Thank you. We welcome your questions.

**Handover cue:** Keep this slide up. Supplementary slides follow: type the slide number and press Enter.

<div style="page-break-after: always"></div>

## Saif: slides 5, 6, 7, 8, 9 (2:40)

### Slide 5 (0:35): We ask how light private heart-risk prediction can get without changing a single decision

Our question has one line. How light can private heart-risk prediction get without changing a decision? A decision is lower or higher risk. We have five objectives: build the system, measure its cost, cut that cost, keep the key at the hospital and test security, and try stronger models. Our target is at least ninety percent same decisions.

*Reminder (not spoken): The submitted report states a 100% pass mark in objective 1 and words objective 2 as comparing the two layouts. The slides follow the corrected report. See supplementary slide 30.*

### Slide 6 (0:25): A lighter private check helps hospitals use it, and each study programme has a part

Why does it matter? A hospital can only use this if sending and waiting are manageable. We also report costs that the closest study leaves out. Our six members come from four programmes, and each programme covers a part of this work.

### Slide 7 (0:35): Homomorphic encryption lets a server calculate inside a locked box, at a heavy price

Homomorphic encryption means a computer can calculate on locked data, and the answer stays locked. Picture a sealed box with gloves. Only the hospital has the key. We use CKKS, a version for decimal numbers. The price is heavy. In one study, a fifty-two byte record grew over nine thousand times.

*Reminder (not spoken): Haq figures: Cleveland, 60 test records; 52 bytes to 477,107 bytes.*

### Slide 8 (0:30): Haq et al. proved it works, with one fixed setting for every model

The closest study is by Haq and colleagues, from 2025. Their locked predictions were as accurate as ordinary ones. But they used one setting for every model, chosen by trial and error. They also showed that smaller settings save time, and asked for better guidance.

*Reminder (not spoken): 15.60 s to 5.88 s is logistic regression on the Wisconsin BREAST CANCER data (their Table 9).*

### Slide 9 (0:35): No study we read in full closes all three gaps, so we build on Haq et al.

We found three gaps: one fixed setting, missing key sizes and device times, and no separate hospital web browser. We answer each one and build on their hospital scenario. Among studies we read in full, we found none with a browser client. Our review is not complete. Saeed will explain our method.

**Handover cue:** Saeed will explain our method.

*Reminder (not spoken): The submitted report says 36 included studies; the project records support 16 (35 screened, 6 not retrieved, 7 read in full). Several of the last review steps were AI-assisted and need team checking.*

<div style="page-break-after: always"></div>

## Saeed: slides 10, 11 (2:15)

### Slide 10 (1:00): Mr. Yusuf’s values are locked in the browser and only ever added up on the server

Our method follows Mr. Yusuf's thirteen values. First, staff type them into a web page. Second, an encryption library in the browser, node-seal, locks each value in its own box. A front door program, the gateway, checks the request. Third, the calculation service, built with a library called TenSEAL, multiplies each locked value by a weight and adds them. The model is logistic regression, a simple weighted score. Fourth, the locked score returns. Fifth, the browser unlocks it and shows a percentage. Above fifty percent means higher risk. The secret key never leaves the browser. This is a screening signal, not a diagnosis.

### Slide 11 (1:15): Each objective has its own method and a check that can be repeated

Each objective has its own method and check. For the first, we build the three programs and check that at least ninety percent of decisions match ordinary prediction. For the second, a real browser measures sizes, keys and times. For the third, we change one setting at a time, and run Haq's setting on our own laptop as the comparison. For the fourth, we list possible attacks in a threat model and run seven security tests. For the fifth, we test stronger models many times on different slices of data. One must be clearly better, while sending at most one and a half times more and running at most twice as long.

**Handover cue:** Sarim explains how we choose settings and handle security.

<div style="page-break-after: always"></div>

## Sarim: slides 12, 13 (1:40)

### Slide 12 (0:55): We test every setting on one laptop and keep only those that never change a decision

How do we choose a setting? We ran fifty-four setting tests on one laptop. Forty passed and fourteen failed. To pass, every decision had to match, with a very small score error. We then timed twenty-one settings in a real browser, mostly with seventy-five patients per dataset. A follow-up test chose the final setting, which also meets the security standard's limits. We use two public heart datasets. Sizes are exact, but times are rough.

### Slide 13 (0:45): The server cannot read patient values, but three risks remain

The server cannot read patient values, although it holds the model's weights. Three risks remain: altered page code, a wrong answer, and clues from message size and timing. We ran a security self-check with AI assistance. It is not an independent review. We use public data and involve no people, so no ethics board review was needed. Hassan shows the outcomes.

**Handover cue:** Hassan shows the outcomes.

*Reminder (not spoken): The submitted report says the assessment is planned. Say 'self-check', never 'security assessment done'. IRB not required: decision 3 in the decision log.*

<div style="page-break-after: always"></div>

## Hassan: slides 14, 15, 16 (2:05)

### Slide 14 (0:35): We will deliver five things, and success means at least 90% same decisions

We expect to deliver five things. A working system, the cost tables, a decision on stronger models, a threat model with a security assessment, and a final report and demonstration. The first three work on our laptop. The security work still needs an independent review. Success means at least ninety percent same decisions.

### Slide 15 (0:50): The delivered setting sends 326 KB per patient, 51 times less than where we started

Here is our main early result. For one Cleveland patient, we started by sending sixteen point three megabytes. Haq's style of setting sends five point nine. Ours sends three hundred and twenty-six kilobytes, about fifty-one times less than our start. Every tested decision matched. Remember that number: three hundred and twenty-six kilobytes.

*Reminder (not spoken): Our KB = 1,024 bytes. Exact: 17,040,829 / 6,201,318 / 333,384 / 31,009 bytes, plus 247,222 bytes of rotation keys for packed.*

### Slide 16 (0:40): No stronger model beat logistic regression, and packed is lighter than we first reported

Two more results. No stronger model passed our rule. The best gain was tiny compared with how much results vary. And packing all values in one box is lighter than we first reported. We still send one box per value, because it needs no extra keys and reveals only the score. That choice stays open. Owais continues.

**Handover cue:** Owais continues with challenges, timeline and feasibility.

*Reminder (not spoken): Cleveland: LR 0.8339 +/- 0.0660; best gain +0.0044. Packed was measured at a larger setting (54/54), within only the first of the security standard's four tables.*

<div style="page-break-after: always"></div>

## Owais: slides 17, 18, 19 (2:10)

### Slide 17 (0:30): Version clashes, a key-size surprise and small data taught us to check twice

Three lessons. A newer library rejected our browser's data, so we fixed the versions. Packed keys looked huge until we made only the four needed. And a small neural network memorised the small dataset, so we tested it repeatedly and fairly.

### Slide 18 (0:30): Our plan covers both terms, and the literature review runs throughout

This is our timeline. The literature review runs through both terms. In the practicum we met two progress reports and the final report, and we tested the system on a laptop. Capstone 2 has the security review, network tests, final report and demonstration.

### Slide 19 (1:10): We can finish in Capstone 2: the tools are free, the data public, and the system is built

Can we finish? Yes. Cost: our tools are free and open source, and ordinary laptops are enough, with no graphics card. Access: both datasets are public, and we collect nothing from patients. Skills: our four programmes cover security, data and models, software, and testing. Time: Capstone 2 gives sixteen weeks, and the main system already works, with sixty-four automated tests. Each open risk has a fallback. A weak browser can be replaced by a Node or Python client. On a slow network, we have a measured packed option. If a review finds a flaw, we fix it and report what remains. Version clashes are handled by fixed versions. Naif will close.

**Handover cue:** Naif will close.

*Reminder (not spoken): Two risks in the report (precision at N = 4096; stronger model too costly) are already answered by tests.*
