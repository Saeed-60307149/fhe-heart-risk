# Rehearsal sheet (v2)

Planned **13:30** of 15:00; never go above 14:00. No live demo.

| Speaker | Slides | Starts | Must finish by |
|---|---|---|---|
| Naif | 1–3 | 0:00 | 1:45 |
| Saif | 4–5 | 1:45 | 3:20 |
| Sarim | 6–7 | 3:20 | 5:05 |
| Saeed | 8–10 | 5:05 | 7:20 |
| Hassan | 11–13 | 7:20 | 9:48 |
| Owais | 14–17 | 9:48 | 12:40 |
| Naif | 18–20 | 12:40 | 13:30 |

**If you are running late:** say only the lesson column on slide 15; on slide 16 say only "the review runs throughout; security and the final demo are next".

**Rehearse** three times aloud with a timer, including handovers. Learn the first 30 seconds. **On the day:** PDF and PPTX on USB and in the cloud, charger and HDMI adapter, slide show open on slide 1. Supplementary slides: type the number and press Enter (22–30). **Upload to D2L by Thursday 3 December, 11:59 PM.**

**Supplementary index:**

- 22: Why not switch to the packed layout?
- 23: How did each setting change the numbers?
- 24: Is it faster than Haq et al., and where are their figures weak?
- 25: What would the neural network cost?
- 26: What protections are in place, and what is missing?
- 27: Is 100% guaranteed, and is this ready for a hospital?
- 28: Why do these slides differ from the report?
- 29: How is the whole system built?
- 30: How will each objective be measured in Capstone?

<div style="page-break-after: always"></div>

## Naif: slides 1, 2, 3, 18, 19, 20 (2:35)

### Slide 1 (0:10): Privacy-Preserving Heart Disease Risk Prediction Using Fully Homomorphic Encryption and Machine Learning

Good morning. Our project is private heart disease risk prediction using fully homomorphic encryption and machine learning.

### Slide 2 (0:45): Heart-disease risk prediction needs patient data, and hospitals cannot simply hand that data to an outside service

We start with the situation. A risk prediction service is a program that scores a patient's heart risk from clinical values. Hospitals hold those values and are responsible for them. Clinicians want quick, consistent screening support. A prediction service can host the model, but it should not have to hold readable patient data. The inputs are measurements, laboratory results and medical history. In Qatar this is personal data, protected by Law thirteen of 2016.

### Slide 3 (0:50): Patient data keeps leaking from the companies that hold it

Why does holding readable data matter? Because it leaks. In 2018 MedEvolve, a billing and records company, left a file server unprotected for about five weeks. Reports counted about two hundred thousand patient lines. The company said no treatment data was exposed. In 2023 the US health regulator settled for three hundred and fifty thousand dollars. Anthem and Change Healthcare were much larger. These were leaks of stored data. We do not claim our system would have prevented them. Our claim is narrower: data a service never holds readable cannot be read from it.

**Handover cue:** Saif continues with why ordinary encryption is not enough.

*Not spoken: MedEvolve (HIPAA Journal, 2018): server unsecured 29 March to 4 May 2018; about 205,000 patient lines and more than 11,000 Social Security numbers, as reported by DataBreaches.net; the company said no financial, treatment or health data were exposed. HHS (May 2023): $350,000, for no risk analysis and a missing business associate agreement; it counted 230,572 people and has been reported as saying the server was open from January 2018. Anthem: a 2015 cyber-attack, $115 million proposed settlement. Change Healthcare: February 2024; 192.7 million is the latest HHS portal figure (may include duplicates).*

### Slide 18 (0:50): Where we started, what we did, what we found, what comes next

Let us bring it together. We started with sensitive data and services that must open it. We built an encrypted prediction pipeline from the browser to the server, and tested it one change at a time. We found it can be much lighter with the same decisions, and no other model was clearly better. Next come a full independent security assessment, tests on real networks, and the final report and demonstration. Remember this: data a service never holds readable cannot be read from it.

<div style="page-break-after: always"></div>

## Saif: slides 4, 5 (1:35)

### Slide 4 (0:45): Ordinary encryption protects data on the way, but the service must open it to calculate

So why not just encrypt? Ordinary encryption works well while data travels and while it is stored. But to calculate, the service has to open it. Think of a key and a lock: whoever opens the lock can read what is inside. That means the company, the cloud operator or an intruder could see it. Our proposal is different. The hospital locks the data, and the service calculates while it stays locked. Only the hospital can open the result. Our focus is making this light enough to use.

### Slide 5 (0:50): We ask how light private heart-risk prediction can get without changing a single decision

That leads to our question. How light can private heart-risk prediction get without changing a single decision? A decision means lower or higher risk. We have five objectives, each linked to one of our study programmes. Our target is at least ninety percent of decisions matching ordinary prediction. This matters in practice: hospitals can only adopt it if sending and waiting are manageable. It matters for privacy, and for science, because we report costs others leave out. Encryption cannot improve accuracy. At best, it matches. Sarim continues with the background.

**Handover cue:** Sarim continues with the background.

<div style="page-break-after: always"></div>

## Sarim: slides 6, 7 (1:45)

### Slide 6 (0:50): Homomorphic encryption lets a server calculate on locked data, but the lock makes everything bigger and slower

How can a server calculate on locked data? That is homomorphic encryption. Picture a sealed box with built-in gloves. You can work on what is inside, but you cannot open it or look in. We use CKKS, the version that handles decimal numbers. Only the hospital holds the key. The price is size and time. In the closest published study, a patient record of fifty-two bytes grew to about four hundred and seventy-seven kilobytes. Reducing that price is what this project is about.

*Not spoken: Haq: Cleveland data, 52 bytes to 477,107 bytes, TenSEAL.*

### Slide 7 (0:55): Haq et al. showed it works; no study we read in full also reports key sizes, tunes settings per model and adds a browser client

Has this been done? Yes, partly. Haq and colleagues showed that locked prediction can match ordinary accuracy. They used one setting for every model, and did not report key sizes or the hospital's own computing time. Among the studies we read in full, some report parts of this, but we found none with a browser-based hospital client. A dash or a wavy mark means partial or unclear. Our review follows the PRISMA method. It is not complete, and we continue to update it. Saeed will explain our method.

**Handover cue:** Saeed will explain our method.

*Not spoken: Say 'none found', never 'none exist'. Only 7 included studies were read in full. See supplementary slide on report differences.*

<div style="page-break-after: always"></div>

## Saeed: slides 8, 9, 10 (2:15)

### Slide 8 (0:35): Five steps connect our objectives to a method and a check that can be repeated

To close those gaps, our method has five steps. First, study the literature and the two public datasets. Second, build the browser, the gateway and the calculation service. Third, measure settings, size and speed. Fourth, decide on the model and the data layout. Fifth, assess security and ethics. Each step is linked to objectives. The labels show what is done, what is a first version, and what remains. Every tool is open source.

### Slide 9 (0:50): Three components keep patient values locked: the browser holds the key and the server only sees ciphertext

Step two is the system, and this is our real web page. It has three parts. First, an encryption library, node-seal, runs in the hospital browser. It makes the key, locks the values and unlocks the answer. Second, a front door program, built with Node and Express, checks each request. Third, a calculation service, built with FastAPI and TenSEAL, does the sums. The screenshot shows what the server receives: scrambled text. The example values are made up for the demonstration.

*Not spoken: The screenshot was captured from the running system on 29 Nov with made-up example values.*

### Slide 10 (0:50): Each patient value is locked in the browser and only ever added up on the server

Here is one request, step by step. Staff type thirteen values. The browser locks each value separately, so there are thirteen locked boxes, called ciphertexts. The server multiplies each box by a weight from our model, logistic regression, and adds them up without opening any. It sends back a locked score. The browser unlocks it and shows a percentage. Above fifty percent means higher risk. This is a screening signal, not a diagnosis. The secret key never leaves the browser. Hassan explains how we test it.

**Handover cue:** Hassan explains how we test it.

<div style="page-break-after: always"></div>

## Hassan: slides 11, 12, 13 (2:28)

### Slide 11 (0:55): We change one thing at a time and keep a setting only if no decision changes

How do we make it lighter without breaking it? We change one thing at a time. We start large, then use a shorter chain, a smaller box, compression, and seeded encryption, which sends about half as much. After each change we check the decisions. We also run Haq's published setting on our own laptop, so the comparison is fair. For models, a new one must pass three gates: clearly better, at most one and a half times the upload, and at most twice the server time. Sizes are exact; times are rough.

### Slide 12 (0:48): Security and ethics are checked before we claim anything: the data is public and three risks remain open

Before claiming anything, we check security and ethics. The browser holds the key and values. The gateway and calculation service handle only locked data, although the service holds the model's weights. We listed fifteen threats. We ran a self-check on one laptop, with AI assistance. It is not an independent assessment. Three risks stay open: altered page code, a wrong answer from the server, and clues from message size and timing. We use public data with no human participants, so no ethics board review was needed.

*Not spoken: Never say the security assessment is complete.*

### Slide 13 (0:45): The delivered setting sends far less data per patient and changed no decision in our tests

What have we found? For one Cleveland patient, we started by sending about sixteen megabytes. The published-style setting, run our way, sends about six. Our delivered setting sends about three hundred and thirty kilobytes, about fifty times lighter than our start. In every test, each decision matched the ordinary one. These are public datasets measured on one laptop, and the results are newer than our submitted report. Owais continues with the models.

**Handover cue:** Owais continues with the models.

*Not spoken: Exact: 16.3 MB, 5.9 MB, 326 KB (1 KB = 1,024 bytes), about 51 times.*

<div style="page-break-after: always"></div>

## Owais: slides 14, 15, 16, 17 (2:52)

### Slide 14 (0:50): No other model clearly beat logistic regression, and the packed layout is lighter than we first reported

Could a stronger model be worth it? We tested a tuned logistic regression, a linear support vector machine and a small neural network over repeated tests. None passed our rule. The neural network needed about five times more upload. We also learned that packing all values into one box is lighter than we first reported, because it needs only a few extra keys. For now we keep one box per value, since its reply reveals only the score. Packed stays a measured option. The final choice is still open.

### Slide 15 (0:30): Version clashes, a key-size surprise and small data taught us to check twice

What was hard? A newer library version rejected our browser's data, so we fixed the versions. The packed keys looked huge until we made only the ones needed, so we measure instead of assuming. And a small neural network memorised the small heart dataset, so we added stronger limits and shorter training, tuned only on training data. Our literature search also missed our closest paper, which taught us to test search words against papers we already know.

### Slide 16 (0:30): Both terms are planned, and the literature review runs throughout

This timeline follows the one in our report, across both terms, with the literature review running throughout. Teal bars are work already done on a laptop. Several of these were planned for Capstone 2 and started early. Blue bars have a first version, such as security hardening and performance tests. Grey is still planned. The main milestones ahead are a final report and a demonstration at the end of Capstone 2.

### Slide 17 (1:02): We can finish in Capstone 2: the system is built, the tools are free and each main risk has a fallback

Can we finish? Yes, for four reasons. Cost: every library is free and open source, and ordinary laptops are enough, with no graphics card. Access: both datasets are public. Skills: our four programmes cover security, data science, software and technology. Time: Capstone 2 has sixteen weeks, and much is already built. The report named four main risks. Precision at the small setting passed on our test data. A slow browser has a fallback. A costly model was rejected, so logistic regression stays. Library versions are fixed. Naif will close.

**Handover cue:** Naif will close.
