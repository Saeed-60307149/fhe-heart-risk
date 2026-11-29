# -*- coding: utf-8 -*-
"""Builds guide.html (Project Guide). Source of truth: the Practicum Proposal Defense Report."""
import html, re, sys, shutil, os

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ glossary
G = {
 'ml': ('Machine learning (ML)', 'A computer learns a pattern from many past examples, then uses that pattern to make a guess about a new case.'),
 'model': ('Model', 'The pattern the computer learned, saved as a set of numbers. Give it new information and it gives back an answer.'),
 'encryption': ('Encryption', 'Scrambling information so that only someone with the right key can read it.'),
 'ciphertext': ('Ciphertext and plaintext', 'Plaintext is readable information. Ciphertext is the scrambled version of it.'),
 'key': ('Keys', 'Very large secret or public numbers used to lock (encrypt) and unlock (decrypt) information. The <b>secret key</b> unlocks. The <b>public key</b> can only lock.'),
 'he': ('Homomorphic encryption (HE)', 'A special kind of encryption that lets a computer do sums on locked information without unlocking it. The result is also locked.'),
 'ckks': ('CKKS', 'One kind of homomorphic encryption, built for numbers with decimals. Its answers are very close to exact, not exact.'),
 'server': ('Server and client', 'A server is a computer that offers a service over a network. A client is the device that asks for it. Here, the hospital is the client.'),
 'browser': ('Web browser', 'The program used to open web pages, such as Chrome or Edge. It can also run small programs inside a page.'),
 'dataset': ('Dataset and feature', 'A dataset is a table of past cases. Each row is one person. Each feature is one column, such as age or blood pressure.'),
 'lr': ('Logistic regression', 'A simple model. It multiplies each feature by a learned number (its weight), adds everything up, and turns the total into a chance from 0% to 100%.'),
 'weights': ('Weights and bias', 'The learned numbers inside the model. A weight says how much one feature matters. The bias is a fixed starting amount added at the end.'),
 'score': ('Score (also called logit)', 'The total the model gets after multiplying and adding, before it is turned into a percentage. Above 0 means higher risk.'),
 'sigmoid': ('Sigmoid', 'An S-shaped curve that turns any score into a number between 0 and 1, which we read as a percentage.'),
 'scaling': ('Scaling (standardising)', 'Putting every feature on a similar size: subtract the usual average, then divide by the usual spread. It stops big numbers such as cholesterol from drowning out small ones.'),
 'split': ('Training set and test set', 'The model learns from the training rows. It is then checked on test rows it has never seen.'),
 'accuracy': ('Accuracy', 'Out of all test people, the share the model got right.'),
 'precision': ('Precision', 'Of the people flagged as higher risk, the share who really had the condition.'),
 'recall': ('Recall (sensitivity)', 'Of the people who really had the condition, the share the model caught.'),
 'f1': ('F1 score', 'One number that balances precision and recall. Higher is better.'),
 'auc': ('ROC-AUC', 'How well the model ranks sick people above healthy people. 0.5 is a coin toss and 1.0 is perfect.'),
 'match': ('Decision match', 'The share of test people for whom the encrypted system gives the same low or high answer as the ordinary, unencrypted model.'),
 'params': ('Encryption settings (parameters)', 'The dials that set how big and how capable the encryption is. Bigger settings allow more maths but make everything heavier and slower.'),
 'n': ('Polynomial modulus degree (N)', 'The main size dial. It is a number such as 4096, 8192 or 16384. A larger N gives more room but makes locked data bigger and sums slower.'),
 'chain': ('Modulus chain', 'A short list of large numbers (primes), written by their size in bits, such as 60/40/40/40/40/60. Think of the middle ones as tickets: some multiplications use one up.'),
 'scale': ('Scale', 'Controls how many decimal places survive. For example, 2<sup>40</sup> keeps far more detail than 2<sup>24</sup>.'),
 'level': ('Multiplication level (depth)', 'How many multiplications in a row the settings can handle. Our main method needs only 1.'),
 'security': ('128-bit security', 'A standard strength level. Guessing the key would take an impractically large amount of work.'),
 'slots': ('Slots and packing', 'One CKKS ciphertext has many compartments, called slots. Packing means putting several numbers into one ciphertext.'),
 'rotation': ('Rotation keys (Galois keys)', 'Extra public keys that let the server shift numbers between slots while they stay locked. Needed when features are packed together.'),
 'relin': ('Relinearisation keys', 'Extra public keys used to tidy up after multiplying two locked numbers together. They cannot unlock anything.'),
 'poly': ('Polynomial', 'A formula made only from adding and multiplying, such as a + b&times;z + c&times;z&times;z&times;z. A <b>cubic</b> polynomial goes up to z&times;z&times;z.'),
 'leastsq': ('Least squares', 'A standard way to fit a curve: choose the numbers that make the total of the squared gaps as small as possible.'),
 'library': ('Library', 'Ready-made code written by others that a project can use.'),
 'api': ('API', 'The agreed list of requests one program can send to another, and the answers it gets back.'),
 'gateway': ('Gateway', 'A program that stands at the front door. It checks each request before passing it inside.'),
 'token': ('Access token', 'A secret pass sent with a request to show that the sender is allowed in.'),
 'ratelimit': ('Rate limit', 'A cap on how many requests one sender can make per minute.'),
 'tls': ('TLS (HTTPS)', 'The standard lock that protects information while it travels across a network.'),
 'base64': ('Base64', 'A way of writing raw computer data as ordinary text so it can be sent in a message. It makes the data about one third bigger.'),
 'compression': ('Compression', 'Squeezing data into fewer bytes, like zipping a file.'),
 'seeded': ('Seeded encryption', 'A way of locking data where half of each ciphertext can be rebuilt from a short starting number (a seed), so less needs to be sent.'),
 'ablation': ('Ablation table', 'A test plan where one thing is changed at a time and everything is measured again, so each change shows its own effect.'),
 'baseline': ('Baseline', 'The reference result that new results are compared with.'),
 'cv': ('Cross-validation', 'Testing a model many times on different slices of the data, instead of trusting one test. <b>Repeated stratified 10-fold</b> means: cut into 10 parts with a similar mix of sick and healthy people, test on each part in turn, and repeat.'),
 'svm': ('Linear SVM', 'Another simple model that separates two groups with the widest possible straight boundary.'),
 'mlp': ('Small neural network (MLP)', 'A model with one extra middle layer, so it can learn curved patterns. Here the middle layer squares its numbers.'),
 'hybrid': ('Hybrid models (LR-MLP, SVM-MLP)', 'A small neural network that starts its learning from the numbers of a simpler model.'),
 'threat': ('Threat model and STRIDE', 'A written list of who might attack, how, and what protects against it. STRIDE is a common checklist of six attack types.'),
 'sd': ('Spread (standard deviation)', 'How much a score jumps up and down between repeated tests. A gain smaller than this could easily be luck.'),
 'headless': ('Headless browser', 'A real web browser running without a window on screen, so a program can control it and time it.'),
 'sweep': ('Settings sweep', 'Trying many encryption settings one after another and keeping only those that pass the checks.'),
 'unit': ('Automated tests (unit and end-to-end)', 'Small programs that check the code. A unit test checks one part. An end-to-end test checks the whole path from input to answer.'),
 'whitelist': ('Approved list (whitelist)', 'A short list of the only choices that are accepted. Everything else is refused.'),
 'fuzz': ('Fuzz testing', 'Feeding a program thousands of randomly damaged inputs to see whether it ever crashes or behaves strangely.'),
 'cors': ('Allowed-websites rule', 'A rule saying which web pages are allowed to send requests to the service from a browser.'),
 'sri': ('Integrity check (fingerprint)', 'A short fingerprint of a file. If even one letter of the file changes, the fingerprint no longer matches and the file is refused.'),
 'quota': ('Daily quota', 'A cap on how many requests one pass (token) can make in a day.'),
 'prototype': ('Prototype and pilot', 'A prototype is an early working version. A pilot is a small trial run to take first measurements.'),
 'ms': ('ms, KB, MB', 'A millisecond (ms) is one thousandth of a second. A kilobyte (KB) is about a thousand bytes. A megabyte (MB) is about a million.'),
}

def T(key, text=None):
    return '<a class="term" href="#g-%s">%s</a>' % (key, text or G[key][0])

def W(*keys):
    items = ''.join('<div class="w"><b>%s</b><span>%s</span> <a class="more" href="#g-%s">glossary &rsaquo;</a></div>' % (G[k][0], G[k][1], k) for k in keys)
    return '<div class="wdtm" data-keys="%s"><div class="wh">&#10067; What does this mean?</div>%s</div>' % (' '.join(keys), items)

def sec(id_, num, title, colour, summary, body, new_page=True):
    return ('<section id="%s" class="sec %s %s"><div class="bar"><span class="num">%s</span><h1>%s</h1>'
            '<a class="back" href="#map">&#8617; Overview map</a></div>'
            '<div class="one"><b>In one sentence:</b> %s</div>%s</section>') % (id_, colour, 'np' if new_page else '', num, title, summary, body)

def card(title, body, cls=''):
    return '<div class="card %s"><h3>%s</h3>%s</div>' % (cls, title, body)

def stage(id_, n, icon, title, what, why, how, inp, out):
    return ('<div class="stage" id="%s"><div class="sh"><span class="si">%s</span><h2>Step %s. %s</h2>'
            '<a class="back2" href="#pipeline">&#8617; pipeline</a></div>'
            '<table class="st"><tr><th>What happens</th><td>%s</td></tr><tr><th>Why we need it</th><td>%s</td></tr>'
            '<tr><th>How we build it</th><td>%s</td></tr></table>'
            '<div class="io"><div class="in"><small>GOES IN</small>%s</div><div class="ar">&#10140;</div><div class="out"><small>COMES OUT</small>%s</div></div></div>') % (id_, icon, n, title, what, why, how, inp, out)

def box(href, icon, title, sub, cls=''):
    return '<a class="nd %s" href="#%s"><span class="ic">%s</span><b>%s</b><small>%s</small></a>' % (cls, href, icon, title, sub)

AR = '<div class="harr">&#10140;</div>'
DN = '<div class="darr">&#11015;</div>'

pages = []

# ------------------------------------------------------------------ cover + one-page summary
pages.append('''<section class="cover" id="top">
<div class="kicker">THE PROJECT GUIDE</div>
<h1>A heart-risk check that never sees your data</h1>
<p class="lede">Privacy-Preserving Heart Disease Risk Prediction Using Fully Homomorphic Encryption and Machine Learning</p>
<div class="summary">
<div class="sbox p"><span>&#127973;</span><b>The problem</b><p>A hospital wants a computer service to estimate heart risk. Normally the service has to read the patient's details.</p></div>
<div class="sbox i"><span>&#128274;</span><b>The idea</b><p>The hospital locks the details first. The service does its sums on the locked data. Only the hospital can open the answer.</p></div>
<div class="sbox c"><span>&#9878;&#65039;</span><b>The challenge</b><p>Locked data is far heavier than ordinary data. We measure that weight and look for the lightest way.</p></div>
</div>
<div class="flow cflow">''' + box('s-input','&#128105;&#8205;&#9877;&#65039;','Hospital','types details') + AR + box('s-encrypt','&#128274;','Lock','in the browser') + AR + box('s-compute','&#9881;&#65039;','Server sums','on locked data') + AR + box('s-decrypt','&#128273;','Unlock','at the hospital') + AR + box('s-result','&#10084;&#65039;','Answer','low or high risk') + '''</div>
<p class="status"><b>Where the project stands:</b> a working version of the system exists. The cost tests, the model tests and a security self-check have been run on one laptop. An independent security review and tests over a real network are still to come. Boxes marked <span class="tag built">BUILT</span> <span class="tag pilot">PILOT</span> <span class="tag plan">PLANNED</span> show which is which.</p>
<p class="small">Group: Naif Al Bloushi (leader), Saif Ali, Mohammad Sarim Intikhab, Owais Khalid, Hassan Zahid, Saeed Abdullah Dar &middot; Supervisor: Dr. Abdullatif Shikfa &middot; This is a research prototype, not a medical device. The people in the story are made up.</p>
<p class="small"><a href="#map">Start with the overview map &rsaquo;</a></p>
</section>''')

# ------------------------------------------------------------------ map / contents
toc = [('context','1','The world before our project','Meet the hospital'),('problem','2','The problem','What goes wrong'),
 ('idea','3','The big idea','Sums on locked data'),('pipeline','4','How it works, step by step','From typing to answer'),
 ('build','5','What is built','Every part and how they connect'),('data','6','The data and the model','What the computer learned from'),
 ('measure','7','How we judge it','The scores explained'),('testing','8','How we tested it','Every test, step by step'),
 ('cheaper','9','Results: making it lighter','Track 1'),('better','10','Results: a better model?','Track 2'),
 ('safety','11','Safety','What is protected and what is not'),('research','12','Ideas borrowed from research','Theirs and ours'),
 ('why','13','Why we made these choices','Reasons in plain words'),('qa','14','Questions you may be asked','For presenting'),
 ('limits','15','Limits and next steps','What we cannot say'),('run','16','Run it yourself','Tests and a live demo'),('glossary','17','Glossary','Every term in plain words'),
 ('refs','18','References','Sources')]
pages.append('<section id="map" class="sec np navy"><div class="bar"><h1>Overview map</h1></div>'
 '<p>Click any stop to jump there. <span class="term">Underlined blue words</span> jump to their meaning. Every section has a link back to this map.</p><div class="toc">'
 + ''.join('<a class="stop" href="#%s"><span>%s</span><div><b>%s</b><small>%s</small></div></a>' % (i,n,t,s) for i,n,t,s in toc)
 + '</div><div class="legend"><b>Colour guide:</b> <span class="chip red">the problem</span> <span class="chip teal">our system</span> <span class="chip amber">cost and testing</span> <span class="chip purple">research and reference</span></div></section>')

# ------------------------------------------------------------------ 1 context
pages.append(sec('context','1','The world before our project','red',
 'Hospitals can use computer predictions to help spot heart risk, but those predictions need very private information.',
 '''<div class="comic">
<div class="panel"><span>&#128104;&#8205;&#129459;</span><p><b>Mr. Yusuf</b>, 57, comes to City Hospital. Staff record his age, blood pressure, cholesterol and heart test results.</p></div>
<div class="panel"><span>&#128105;&#8205;&#9877;&#65039;</span><p><b>Salma</b>, who works there, would like a quick second opinion: is his risk of heart disease low or high?</p></div>
<div class="panel"><span>&#9729;&#65039;</span><p>An outside company runs a prediction service on its own computers. It could answer in moments.</p></div>
<div class="panel"><span>&#129300;</span><p>But to use it, the hospital would have to hand over Mr. Yusuf's medical details.</p></div>
</div>
<h2>An everyday comparison</h2>
<p>Imagine asking an accountant to add up your bills. Normally they must read every bill. The sums are simple, but your privacy is gone.</p>
''' + W('ml','model','server') + '''
<div class="note"><b>Why this information is sensitive.</b> Clinical measurements, test results and medical history are very private. In Qatar they are personal data protected by Law No. 13 of 2016 on Personal Data Privacy Protection <a href="#r1">[1]</a>.</div>'''))

# ------------------------------------------------------------------ 2 problem
pages.append(sec('problem','2','The problem','red',
 'Ordinary encryption protects data while it travels and while it is stored, but the service must unlock it to work on it.',
 '<h2>Today: locked on the road, open at the destination</h2><div class="flow">'
 + '<div class="nd plain"><span class="ic">&#127973;</span><b>Hospital</b><small>readable</small></div>' + AR
 + '<div class="nd ok"><span class="ic">&#128274;</span><b>Travelling</b><small>locked</small></div>' + AR
 + '<div class="nd bad"><span class="ic">&#128064;</span><b>Service computer</b><small>UNLOCKED to do sums</small></div>' + AR
 + '<div class="nd ok"><span class="ic">&#128274;</span><b>Travelling back</b><small>locked</small></div></div>'
 + W('encryption','ciphertext','tls') +
 '<div class="three">' + card('&#127970; The service company','Its systems can see the raw patient values.') + card('&#9729;&#65039; The cloud operator','Whoever runs the computers may be able to see them too.') + card('&#129399; An intruder','Someone who breaks into the server can read them.') + '</div>'
 '<p><b>Who is hurt:</b> patients, whose health details are exposed, and hospitals, which are responsible for protecting them.</p>'
 '<h2>There is a lock that can stay closed, but it is heavy</h2><p>A special kind of encryption avoids unlocking at all. The catch is size and speed. The closest published study, by Haq and colleagues <a href="#r5">[5]</a>, reported this for 60 heart-disease test records:</p>'
 '<div class="vs"><div><small>One patient record</small><b>52 bytes</b><span>readable</span></div><div class="ar">&#10140;</div><div class="hot"><small>The same record, locked</small><b>about 477 KB</b><span>more than 9,000 times larger</span></div></div>'
 '<div class="vs"><div><small>Predicting, readable</small><b>0.0003 s</b><span>all 60 records</span></div><div class="ar">&#10140;</div><div class="hot"><small>Predicting, locked</small><b>4.71 s</b><span>all 60 records</span></div></div>'
 + W('ms') +
 '<div class="ask"><b>So the real question is:</b> how much of this extra weight can be removed, while the answers stay the same and the server still sees nothing?</div>'))

# ------------------------------------------------------------------ 3 idea
pages.append(sec('idea','3','The big idea','teal',
 'The hospital locks the patient details, the server does the sums without unlocking them, and only the hospital can open the answer.',
 '<div class="big">&#128230; Sums inside a locked box.</div>'
 '<p>Picture a sealed box with built-in gloves. A helper can use the gloves to work on what is inside, but can never open the box or see through it. Only you hold the key.</p>'
 + W('he','ckks','key') +
 '<h2>Before and after</h2><table class="cmp"><tr><th></th><th class="r">Ordinary service</th><th class="g">Our system</th></tr>'
 '<tr><td>What the server reads</td><td>The patient\'s details</td><td>Only scrambled data</td></tr>'
 '<tr><td>Who can read the result</td><td>The server and the hospital</td><td>Only the hospital</td></tr>'
 '<tr><td>Who holds the secret key</td><td>Not applicable to the sums</td><td>The hospital\'s browser, and it never leaves</td></tr>'
 '<tr><td>Cost</td><td>Light and fast</td><td>Heavier and slower: this is what we work on</td></tr></table>'
 '<h2>The fuller version</h2><p>Our users are <b>hospitals</b>. The hospital\'s ' + T('browser','web browser') + ' locks each patient value separately. The service provider\'s server adds up a risk ' + T('score','score') + ' on the locked values. The browser unlocks the score, turns it into a percentage, and shows <b>low</b> or <b>high</b> risk.</p>'
 + W('browser','score') +
 '<div class="two">' + card('Track 1: make it lighter (main work)','<p>Change the encryption settings one step at a time and measure each. In our tests the upload fell from 16.3 MB to 326 KB per patient with every decision unchanged.</p><a href="#cheaper">See section 9 &rsaquo;</a>','amber')
 + card('Track 2: a better model, only if affordable','<p>Test whether a stronger model gives better answers without breaking a fixed cost budget. If not, keep the simple one.</p><a href="#better">See section 10 &rsaquo;</a>','amber') + '</div>'
 '<div class="note"><b>What we do not claim:</b> encryption does not make predictions more accurate. At best, it matches the ordinary model.</div>'))

# ------------------------------------------------------------------ 4 pipeline
pipe = ('<div class="journey">'
 + box('s-train','&#127891;','0. Teach the model','done beforehand','prep') + DN
 + '<div class="lane hosp"><div class="lh">&#127973; AT THE HOSPITAL (browser)</div><div class="flow">' + box('s-input','&#9000;&#65039;','1. Enter','details') + AR + box('s-scale','&#128207;','2. Scale','same size') + AR + box('s-keys','&#128477;&#65039;','3. Keys','made locally') + AR + box('s-encrypt','&#128274;','4. Lock','each value') + '</div></div>' + DN
 + '<div class="lane net"><div class="lh">&#127760; AT THE SERVICE PROVIDER (sees only locked data)</div><div class="flow">' + box('s-gate','&#128737;&#65039;','5. Gateway','checks') + AR + box('s-compute','&#9881;&#65039;','6. Sums','on locked data') + AR + box('s-return','&#128230;','7. Send back','locked score') + '</div></div>' + DN
 + '<div class="lane hosp"><div class="lh">&#127973; BACK AT THE HOSPITAL</div><div class="flow">' + box('s-decrypt','&#128275;','8. Unlock','and sigmoid') + AR + box('s-result','&#10084;&#65039;','9. Answer','low or high') + '</div></div></div>')
pages.append(sec('pipeline','4','How it works, step by step','teal',
 'The model is taught in advance; then each patient goes lock, send, calculate, return, unlock.',
 '<p>Follow Mr. Yusuf\'s information. <b>Click any box</b> to read about that step. Throughout, ' + T('ciphertext','ciphertext') + ' means locked data.</p>' + pipe
 + '<div class="cont teal"><div class="bar"><span class="num">4</span><h1>The big picture</h1><a class="back" href="#map">&#8617; Overview map</a></div></div><h2>The overall hospital scenario, from the research paper we follow</h2><div class="fig"><img src="haq_fig1.png" alt="Hospital and service provider workflow"><p class="cap">Reproduced (cropped) from Figure 1 of Haq, Chen and Chen (2025) <a href="#r5">[5]</a>, licensed CC BY 4.0. The hospital shares non-sensitive data for teaching the model; current patient data is encrypted. Our own system design is in <a href="#build">section 5</a>.</p></div>'))

pages.append('<section class="sec np teal" id="steps-a"><div class="bar"><span class="num">4</span><h1>The steps</h1><a class="back" href="#map">&#8617; Overview map</a></div>'
 + stage('s-train','0','&#127891;','Teach the model (done beforehand)',
   'The computer studies past, public, de-identified heart records and learns one weight for each feature.',
   'Without a learned model there is nothing to calculate.',
   T('lr','Logistic regression') + ' from the scikit-learn ' + T('library','library') + ' (strength setting C = 1.0, up to 1,000 learning rounds). Training uses ordinary, readable data. <span class="tag built">BUILT</span>',
   'Public heart ' + T('dataset','datasets') + ' (<a href="#data">section 6</a>)', 'A small model file: ' + T('weights','weights and bias') + ', the scaling numbers, and a decision line of 0.5')
 + W('dataset','lr','weights','library')
 + stage('s-input','1','&#9000;&#65039;','Enter the patient details',
   'Hospital staff enter 13 values (heart disease model) or 9 yes/no items (heart attack model) into a web page.',
   'These are the facts the model uses.',
   'An ordinary web form (HTML and JavaScript). It checks that each value is filled in and in a sensible range. <span class="tag built">BUILT</span>',
   'Mr. Yusuf\'s readings', 'A list of numbers that has not left the browser')
 + stage('s-scale','2','&#128207;','Put the numbers on the same footing',
   'Each value is ' + T('scaling','scaled') + ': new value = (value &minus; average) &divide; spread.',
   'The model learned from scaled numbers, so new numbers must be prepared in exactly the same way.',
   'The server sends the averages and spreads (these are public) and the browser does the arithmetic. It also checks that the form fields are in the order the model expects. <span class="tag built">BUILT</span>',
   'Raw values', 'Scaled values')
 + W('scaling') + '</section>')

pages.append('<section class="sec np teal"><div class="bar"><span class="num">4</span><h1>The steps</h1><a class="back" href="#map">&#8617; Overview map</a></div>'
 + stage('s-keys','3','&#128477;&#65039;','Make the keys at the hospital',
   'The browser creates a secret key and a public key.',
   'Whoever holds the secret key can read the data, so it must stay with the hospital.',
   'node-seal 7.0.0 <a href="#r8">[8]</a>, which brings Microsoft SEAL <a href="#r9">[9]</a> into the browser. The secret key exists only in the page\'s memory and is never stored: reloading the page makes new keys. <span class="tag built">BUILT</span>',
   'The agreed ' + T('params','encryption settings'), 'A secret key (stays) and public key material')
 + W('params')
 + stage('s-encrypt','4','&#128274;','Lock each value',
   'Each scaled value is encrypted into its <b>own</b> ciphertext: 13 locked boxes for Mr. Yusuf.',
   'The server must never receive readable values.',
   'CKKS <a href="#r2">[2]</a>. Settings chosen by testing: ' + T('n','N') + ' = 4096, ' + T('chain','chain') + ' 41/41, ' + T('scale','scale') + ' 2<sup>22</sup>, ' + T('security','128-bit security') + '. The browser uses ' + T('seeded','seeded encryption') + ' and ' + T('compression','compression') + ', so about 326 KB is sent for a Cleveland patient. Seeded encryption locks with the secret key, which never leaves the browser. We also measured putting all values in one box (<a href="#cheaper">section 9</a>). <span class="tag built">BUILT</span>',
   'Scaled values + secret key', 'One ciphertext per feature')
 + W('n','chain','scale','security','seeded','compression')
 + '</section>')

pages.append('<section class="sec np teal"><div class="bar"><span class="num">4</span><h1>The steps</h1><a class="back" href="#map">&#8617; Overview map</a></div>'
 + stage('s-gate','5','&#128737;&#65039;','The gateway checks the request',
   'A front-door program receives the locked data, checks it, and passes it inside.',
   'It keeps out unwanted, oversized or repeated requests.',
   'Node.js with Express. It checks an ' + T('token','access token') + ', applies a ' + T('ratelimit','rate limit') + ' (20 per minute by default), checks size and format, drops unexpected fields, and logs only basic facts, never the data. <span class="tag built">BUILT</span>',
   'Locked data and encryption settings', 'A checked request for the calculation service')
 + W('gateway','token','ratelimit')
 + stage('s-compute','6','&#9881;&#65039;','Do the sums on locked data',
   'The server multiplies each locked value by its weight, adds the results together, then adds the bias.',
   'This produces the risk score without ever unlocking anything.',
   'Python, FastAPI and TenSEAL 0.3.16 <a href="#r6">[6]</a>, using its direct access to SEAL. It first refuses any encryption settings that are not on the ' + T('whitelist','approved list') + '. Formula: <span class="f">z = b + w<sub>1</sub>&times;ct<sub>1</sub> + w<sub>2</sub>&times;ct<sub>2</sub> + &hellip; + w<sub>n</sub>&times;ct<sub>n</sub></span> (ct = a locked value, w = a weight, b = the bias). It needs only 1 ' + T('level','multiplication level') + '. <span class="tag built">BUILT</span>',
   'Locked values + the model\'s weights', 'A locked score')
 + W('level','whitelist')
 + '<div class="mini"><b>A tiny made-up example</b> (shown readable so you can follow; the server only ever sees it locked)<table><tr><th>Feature</th><th>Scaled value</th><th>Weight</th><th>Value &times; weight</th></tr><tr><td>A</td><td>2.0</td><td>0.5</td><td>1.0</td></tr><tr><td>B</td><td>&minus;1.0</td><td>0.3</td><td>&minus;0.3</td></tr><tr><td>C</td><td>1.0</td><td>0.9</td><td>0.9</td></tr></table><p>Add them (1.6) and add a made-up bias of &minus;0.6. The score is <b>1.0</b>.</p></div>'
 + '</section>')

sig = ('<div class="curve"><svg viewBox="0 0 420 190" width="100%"><line x1="30" y1="160" x2="400" y2="160" stroke="#889" /><line x1="215" y1="15" x2="215" y2="160" stroke="#ccd" />'
 '<path d="M30 158 C140 156 175 140 215 88 S290 20 400 18" fill="none" stroke="#0f766e" stroke-width="4"/>'
 '<circle cx="215" cy="88" r="6" fill="#b45309"/><text x="225" y="94" font-size="12">score 0 &#8594; 50%</text><text x="40" y="178" font-size="12">negative score: low chance</text><text x="255" y="178" font-size="12">positive score: high chance</text></svg></div>')

pages.append('<section class="sec np teal"><div class="bar"><span class="num">4</span><h1>The steps</h1><a class="back" href="#map">&#8617; Overview map</a></div>'
 + stage('s-return','7','&#128230;','Send the locked answer back',
   'The server shrinks the locked score where it can, then returns it through the gateway (about 50 KB with our settings).',
   'Only the hospital can open it.',
   'The result is sent as ' + T('base64','Base64') + ' text. The server never holds the secret key; an automated test checks that the server code contains no unlocking step. <span class="tag built">BUILT</span>',
   'Locked score', 'The same locked score, now at the hospital')
 + W('base64')
 + stage('s-decrypt','8','&#128275;','Unlock, then turn the score into a chance',
   'The browser unlocks the score with the secret key and passes it through the ' + T('sigmoid','sigmoid') + '.',
   'People understand a percentage better than a raw score. Doing it here means the server needs fewer, simpler calculations.',
   'The exact formula 1 &divide; (1 + e<sup>&minus;z</sup>), computed in the browser (e is a fixed number, about 2.718). This is the <b>main method</b>, as in Haq et al. <a href="#r5">[5]</a>. <span class="tag built">BUILT</span>',
   'Locked score + secret key', 'A chance between 0% and 100%')
 + sig + '<p class="center">Examples: a score of &minus;2 gives about 12%, 0 gives 50%, and +3 gives about 95%.</p>' + W('sigmoid')
 + '</section>')

pages.append('<section class="sec np teal"><div class="bar"><span class="num">4</span><h1>The steps</h1><a class="back" href="#map">&#8617; Overview map</a></div>'
 + stage('s-result','9','&#10084;&#65039;','Show low or high risk',
   'At 50% or more the page shows <b>higher risk</b>; otherwise <b>lower risk</b>.',
   'It gives staff a clear screening signal. It is not a diagnosis.',
   'A fixed decision line of 0.5. (This is the same as asking whether the score is 0 or more.) The page refuses a result that is impossibly large (a basic sanity check). It can also show a sample of what the server received: only scrambled text. <span class="tag built">BUILT</span>',
   'The chance', 'Salma sees "lower risk" or "higher risk"')
 + '<div class="alt"><h3>&#128257; The add-on mode: the sigmoid on the server</h3><p>As an extra, the server can also apply the curve while the score is still locked. Locked data allows only adding and multiplying, so the curve is replaced by a close ' + T('poly','cubic polynomial') + ', fitted by ' + T('leastsq','least squares') + '. This needs about 3 multiplication levels, ' + T('relin','relinearisation keys') + ' and a bigger box (N = 8192). We keep it to measure what it costs; it is not the main method. <a href="#research">How the curve is fitted &rsaquo;</a></p></div>'
 + W('poly','leastsq','relin') + '</section>')

# ------------------------------------------------------------------ 5 build
arch = ('<div class="arch">'
 '<a class="col blue" href="#c-browser"><b>&#127973; Hospital browser</b><small>node-seal 7.0.0</small><ul><li>form and scaling</li><li>keys (secret stays)</li><li>lock and unlock</li><li>sigmoid, answer</li></ul></a><div class="harr">&#8644;</div>'
 '<a class="col grey" href="#c-gateway"><b>&#128737;&#65039; Gateway</b><small>Node.js / Express</small><ul><li>token check</li><li>rate limit</li><li>size and format</li><li>basic logs only</li></ul></a><div class="harr">&#8644;</div>'
 '<a class="col green" href="#c-service"><b>&#9881;&#65039; Calculation service</b><small>FastAPI + TenSEAL 0.3.16</small><ul><li>holds the weights</li><li>sums on locked data</li><li>cubic add-on</li><li>no secret key</li></ul></a></div>'
 '<div class="wire">&#10140; goes up: locked values + encryption settings (+ relinearisation keys in add-on mode) &nbsp; | &nbsp; &#11013; comes back: locked result</div>'
 '<a class="files" href="#c-model">&#128196; Model files (weights, bias, scaling numbers) feed the calculation service</a>')
def part(i, name, does, conn, status):
    return '<tr id="%s"><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (i,name,does,conn,status)
B='<span class="tag built">BUILT</span>'; Pl='<span class="tag plan">PLANNED</span>'; Pi='<span class="tag pilot">PILOT</span>'
pages.append(sec('build','5','What is built','teal',
 'Three connected programs, a data and model pipeline, a backup client, and tools for testing and measuring.',
 '<p>Click a column to jump to its description.</p>' + arch
 + W('api','prototype') +
 '<table class="parts"><tr><th>Part</th><th>What it does</th><th>Connects to</th><th>Status</th></tr>'
 + part('c-browser','Hospital web page','Form, scaling, key creation, locking, unlocking, sigmoid and answer.','Gateway, over the web',B)
 + part('c-gateway','Gateway','Serves the web page. Offers three requests: is the system running; what does the model need; predict.','Web page and calculation service',B)
 + part('c-service','Calculation service','Checks the locked data against SEAL and does the sums. It listens only on the same machine or a private network.','Gateway only, with its own pass',B)
 + part('c-model','Data and model pipeline','Downloads the data, cleans, splits, scales, teaches the model, fits the cubic and writes one model file per dataset.','Calculation service',B)
 + part('c-planb','Backup Python client','Does the browser\'s job in Python if a browser cannot run node-seal.','Gateway',B)
 + part('c-packed','Packed arrangement','All of one patient\'s values in a single ciphertext. The calculation code supports it and it is measured; the web page and gateway do not offer it, because one box per value is the chosen layout.','Calculation code and tests',Pi)
 + part('c-tests','Tests and automation','34 tests for the calculation code, 30 for the gateway, an end-to-end test and a check that drives the real web page. Unit and end-to-end tests run automatically on proposed code changes.','All parts',B)
 + part('c-bench','Measurement programs','The settings sweep, the browser benchmark, the model comparison and the network cost test (section 8).','All parts',B)
 + part('c-sec','Security self-check','Seven tests on one laptop and added protections (section 11). An independent review has not been done.','All parts',B)
 + '</table>'
 '<div class="note"><b>No database.</b> The design has no database of patients. Each request is calculated and answered; the gateway\'s counters live in memory, and its logs (its diary of what happened) hold basic facts only.</div>'
 '<div class="cont teal"><div class="bar"><span class="num">5</span><h1>How the parts talk</h1><a class="back" href="#map">&#8617; Overview map</a></div></div><h2>The three requests the gateway understands</h2><table><tr><th>Request</th><th>Meaning</th></tr><tr><td class="f">GET /api/health</td><td>Is the system running?</td></tr><tr><td class="f">GET /api/model/{dataset}</td><td>Which values, in which order, how to scale them, and the two approved encryption settings (main and add-on). The weights are never sent.</td></tr><tr><td class="f">POST /api/predict</td><td>Here is locked data; return the locked result. A token is required.</td></tr></table>'
 '<p>When something is wrong, the system answers with a short error code (for example: not allowed, too large, bad locked data, too many requests) and never repeats the data back.</p>'
 '<h2>The tools, in plain words</h2><table><tr><th>Tool</th><th>What it is</th></tr><tr><td><b>Python</b></td><td>A popular programming language. Versions 3.10 to 3.13.</td></tr><tr><td><b>Node.js</b></td><td>Runs JavaScript programs outside a browser. Version 22 or newer.</td></tr><tr><td><b>HTML and JavaScript</b></td><td>The languages that web pages are written in.</td></tr><tr><td><b>Microsoft SEAL</b></td><td>The core encryption library from Microsoft.</td></tr><tr><td><b>node-seal 7.0.0</b></td><td>SEAL packaged so that it works from JavaScript, including in a browser.</td></tr><tr><td><b>TenSEAL 0.3.16</b></td><td>SEAL packaged so that it is usable from Python.</td></tr><tr><td><b>Express</b></td><td>A toolkit for building the gateway in Node.js.</td></tr><tr><td><b>FastAPI</b></td><td>A toolkit for building the calculation service in Python.</td></tr><tr><td><b>scikit-learn</b></td><td>A Python toolbox for teaching and scoring models.</td></tr><tr><td><b>NumPy, pandas, Matplotlib</b></td><td>Python tools for arithmetic, tables and charts.</td></tr><tr><td><b>pytest and Node test runner</b></td><td>Tools that run automated checks on the code.</td></tr></table><p>The versions node-seal 7.0.0 and TenSEAL 0.3.16 are fixed on purpose: in our trial, TenSEAL 0.3.15 and 0.3.16 accepted the locked data made by node-seal, while 0.3.17 and 0.3.18 rejected it.</p>'))

# ------------------------------------------------------------------ 6 data
feats = [('Age','years'),('Sex','male or female'),('Chest pain type','four kinds'),('Resting blood pressure','mm Hg'),('Cholesterol','mg/dl in blood'),('Fasting blood sugar above 120','yes or no'),('Resting heart tracing (ECG)','three kinds'),('Highest heart rate reached','beats per minute'),('Chest pain during exercise','yes or no'),('ST depression after exercise','a dip in the heart tracing'),('Slope of that part of the tracing','up, flat or down'),('Major vessels seen on an X-ray dye test','0 to 3'),('Thallium stress test','a scan of blood flow: three results')]
pages.append(sec('data','6','The data and the model','teal',
 'The model learns from two public, de-identified heart datasets, each handled and reported separately.',
 '<div class="two">' + card('&#10084;&#65039; Cleveland heart disease <a href="#r10">[10]</a> <a href="#r16">[16]</a>','<p>303 records; 6 with missing values are removed, leaving <b>297</b>. <b>13 features</b>. The answer column (0 to 4) becomes two groups: no disease, or disease.</p>')
 + card('&#127975; Edinburgh heart attack <a href="#r17">[17]</a>','<p><b>1,253</b> records, <b>9 yes/no features</b>. We use the public copy shared with Kim et al. <a href="#r11">[11]</a>, where the columns are only named x1 to x9. Its licence allows non-commercial academic use.</p>') + '</div>'
 '<h2>The 13 Cleveland features in plain words</h2><div class="feats">' + ''.join('<div><b>%s</b><small>%s</small></div>' % f for f in feats) + '</div>'
 '<h2>Preparing the data</h2><div class="flow">' + '<div class="nd plain"><b>Clean</b><small>drop incomplete rows</small></div>' + AR + '<div class="nd plain"><b>Split</b><small>75% learn, 25% test</small></div>' + AR + '<div class="nd plain"><b>Scale</b><small>using learning rows only</small></div>' + AR + '<div class="nd plain"><b>Teach</b><small>logistic regression</small></div></div>'
 '<ul><li>The ' + T('split','split') + ' keeps a similar mix of sick and healthy people in both parts, and uses a fixed random starting number (42) so it can be repeated.</li>'
 '<li>This gives <b>75</b> Cleveland test people and <b>314</b> Edinburgh test people.</li>'
 '<li>Averages and spreads come from the learning rows only, so the test stays fair.</li>'
 '<li>Category features, such as chest pain type, are used as plain numbers. This is a simplification: splitting them into several yes/no columns would mean more locked boxes.</li>'
 '<li>The program can optionally tune the model\'s strength setting; the pilot did not use this.</li>'
 '<li>No patient data is collected, and the raw data files are not stored in the project\'s code store.</li></ul>' + W('split')))

# ------------------------------------------------------------------ 7 measure ... 11 safety (v2)
import json
RES = os.path.join(HERE, '..', 'code', 'results', 'benchmarks')
BJ = {r['id']: r for r in json.load(open(RES + r'\browser.json'))['results']}
SW = json.load(open(RES + r'\sweep.json'))['rows']
CV = json.load(open(RES + r'\model_cv.json'))['datasets']
ML = json.load(open(RES + r'\mlp_cost.json'))['datasets']


def sz(n):
    return '%.0f KB' % (n / 1024) if n < 1048576 else '%.1f MB' % (n / 1048576)


def cont_(num, title, colour):
    return ('<div class="cont %s"><div class="bar"><span class="num">%s</span><h1>%s</h1>'
            '<a class="back" href="#map">&#8617; Overview map</a></div></div>') % (colour, num, title)


def table(head, rows, cls=''):
    return '<table class="%s"><tr>%s</tr>%s</table>' % (cls, ''.join('<th>%s</th>' % h for h in head),
        ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))


def bar(label, value, biggest, text, colour):
    return ('<div class="hb"><span>%s</span><div><i style="width:%.1f%%;background:%s"></i></div><b>%s</b></div>'
            % (label, max(0.8, 100.0 * value / biggest), colour, text))


def brow(cid, ds, name):
    d = BJ[cid]['datasets'][ds]
    keys = d['galois_key_bytes'] + d['relin_key_bytes']
    return [name, sz(d['upload_bytes']), sz(keys) if keys else 'none', sz(d['result_bytes']),
            '%.0f' % d['encrypt_ms'], '%.0f' % d['server_ms'], '%.0f' % d['server_total_ms'], '%.1f' % d['decrypt_ms'],
            '%.0f%%' % (100 * d['decision_match'])]


HEAD = ['Setting', 'Sent per patient', 'Keys (once)', 'Reply', 'Lock ms', 'Sums ms', 'Server total ms', 'Unlock ms', 'Same decision']

pages.append(sec('measure','7','How we judge it','amber',
 'We ask two questions: are the decisions still the same, and how heavy is the privacy?',
 '<h2>Two questions</h2><div class="two">' + card('1. Is the answer still the same?','<p>Measured by ' + T('match','decision match') + '. The project passes if at least <b>90%</b> of test people get the same decision. Every encrypted test we ran reached <b>100%</b>.</p>') + card('2. What does privacy cost?','<p>Size of locked data and keys, size of the reply, and the time to lock, calculate and unlock.</p>') + '</div>'
 '<h2>Quality scores for a model</h2><div class="quad"><div class="tp"><b>Sick, flagged</b><small>a correct catch</small></div><div class="fn"><b>Sick, missed</b><small>the costly mistake</small></div><div class="fp"><b>Healthy, flagged</b><small>a false alarm</small></div><div class="tn"><b>Healthy, cleared</b><small>correct</small></div></div>'
 + W('match','accuracy','precision','recall','f1','auc','baseline') +
 '<p><b>The ordinary (unlocked) model on the fixed test rows</b></p>' + table(['Dataset','Accuracy','Precision','Recall','F1','ROC-AUC'], [['Cleveland (75)','0.853','0.853','0.829','0.841','0.947'], ['Edinburgh (314)','0.927','0.871','0.783','0.824','0.963']]) +
 '<p class="cap">Here 0.853 means 85.3%.</p>'))

pages.append(sec('testing','8','How we tested it','amber',
 'Five kinds of test: find good settings, time them in a real browser, compare models, price the neural network, and check the code.',
 '<h2>The testing journey</h2><div class="flow">' + box('t-sweep','&#128269;','A. Sweep','which settings are safe') + AR + box('t-browser','&#127760;','B. Browser','how heavy and fast') + AR + box('t-models','&#129504;','C. Models','is another better') + AR + box('t-mlp','&#9878;&#65039;','D. Network cost','what would it cost') + AR + box('t-code','&#9989;','E. Code checks','does it all work') + '</div>'
 + W('sweep','headless','ms') +
 '<div class="stage" id="t-sweep"><div class="sh"><span class="si">&#128269;</span><h2>A. The settings sweep</h2><a class="back2" href="#testing">&#8617; testing</a></div>'
 + table(['Question','Which encryption settings still give the right answers?'], [
   ['How', 'The Python client locks <b>every</b> test patient (75 Cleveland, 314 Edinburgh). The <b>same server code the system uses</b> calculates. We unlock and compare with the ordinary model.'],
   ['Tried', '%d runs: different N, chain and scale, in both layouts, for the main method and the add-on.' % len(SW)],
   ['Pass rule', '100% of decisions the same <b>and</b> the unlocked score within 0.01 of the ordinary one. The second condition (our addition) stops a setting passing by luck.'],
   ['Result', '%d passed and %d failed. Too little precision or too small a box broke answers or made the result impossible to compute.' % (sum(r['pass'] for r in SW), sum(not r['pass'] for r in SW))],
   ['Run it', '<span class="f">python benchmarks/sweep.py</span>']]) + '</div>'
 + cont_('8','How we tested it, continued','amber') +
 '<div class="stage" id="t-browser"><div class="sh"><span class="si">&#127760;</span><h2>B. The browser benchmark</h2><a class="back2" href="#testing">&#8617; testing</a></div>'
 + table(['Question','How heavy and how fast is each setting when a real browser does the hospital\'s part?'], [
   ['How', 'A ' + T('headless','headless browser') + ' (Microsoft Edge) runs node-seal: it makes keys, locks each patient, sends the data to a small local server that runs the real calculation code, then unlocks the reply.'],
   ['Tried', '%d settings: for each test-plan row, the smallest setting that passed the sweep, in both layouts (the delivered rows use the setting chosen in section 9). Plus the Haq-style settings.' % len(BJ)],
   ['People', '75 per dataset (the Haq-style run with the full set of rotation keys: 20).'],
   ['Measured', 'Bytes sent, key bytes, reply bytes, time to lock, calculate and unlock, and whether each decision matched.'],
   ['Fairness', 'Same computer, same data split, same model. Client and server share one laptop, so there is <b>no network delay</b>.'],
   ['Problems met', 'The laptop\'s standby mode froze runs, so the program now tells Windows to stay awake. Three runs lost a local connection and were repeated with automatic retry.'],
   ['Trust', '<b>Sizes are exact. Times are rough.</b> So the five main settings were later run five more times each (section 9).'],
   ['Run it', '<span class="f">python benchmarks/browser/make_configs.py</span><br><span class="f">python benchmarks/browser/run_all.py</span>']]) + '</div>'
 '<div class="stage" id="t-models"><div class="sh"><span class="si">&#129504;</span><h2>C. The model comparison</h2><a class="back2" href="#testing">&#8617; testing</a></div>'
 + table(['Question','Does another model give clearly better answers?'], [
   ['How', T('cv','10-fold cross-validation, repeated 10 times') + ' = 100 test rounds per model per dataset.'],
   ['No peeking', 'Scaling and every tuning choice are made using only the training part of each round.'],
   ['Rule', 'A model must beat logistic regression by more than the ' + T('sd','spread') + ' of logistic regression\'s round scores.'],
   ['One honest note', 'The neural network\'s first tuning options let it memorise the small Cleveland data (0.753). We added options that hold it back, still chosen inside training data only.'],
   ['Run it', '<span class="f">python benchmarks/model_compare.py</span>']]) + '</div>' + W('cv','sd')
 + cont_('8','How we tested it, continued','amber') +
 '<div class="stage" id="t-mlp"><div class="sh"><span class="si">&#9878;&#65039;</span><h2>D. The neural network\'s locked cost</h2><a class="back2" href="#testing">&#8617; testing</a></div>'
 + table(['Question','What would it cost to run the small neural network on locked data?'], [
   ['How', 'We wrote its locked calculation (12 weighted sums, 12 squarings, one final sum; 3 multiplication levels) and ran all fixed test rows with the Python client.'],
   ['Setting', 'The smallest in a short list that kept every decision and a score error of at most 0.01.'],
   ['Run it', '<span class="f">python benchmarks/mlp_cost.py</span>']]) + '</div>'
 '<div class="stage" id="t-code"><div class="sh"><span class="si">&#9989;</span><h2>E. Checking the code</h2><a class="back2" href="#testing">&#8617; testing</a></div>'
 + table(['Check','What it proves','Result'], [
   ['34 calculation-code tests', 'Locked sums match ordinary sums in both layouts; bad, oversized, damaged or unapproved data is refused; the server code never unlocks.', 'all passed'],
   ['30 gateway tests', 'Token, rate limit, quota, allowed websites, file integrity, size checks, error codes, logs without data.', 'all passed'],
   ['End-to-end test (both datasets)', 'node-seal &#8594; gateway &#8594; calculation service &#8594; node-seal, both modes.', 'passed'],
   ['Python backup client (both modes)', 'The backup way of using the system works.', 'worked'],
   ['Real web page in a headless browser', 'Fill the form, lock, send, unlock, show the answer: both datasets, both modes.', 'all passed']]) +
 '<p class="f">python -m pytest &nbsp;|&nbsp; npm test &nbsp;|&nbsp; node benchmarks/browser/webpage_check.mjs</p></div>' + W('unit')))

C = 'cleveland'
big = BJ['row0-pf']['datasets'][C]['upload_bytes']
MG = json.load(open(RES + r'\security_margin.json'))['rows']
TM = json.load(open(RES + r'\timings\windows-laptop.json'))


def margin_rows():
    out = []
    for r in MG:
        worst = max(d['worst_max_abs_error'] for d in r['datasets'].values())
        name = '%d + %d' % tuple(r['chain'])
        if r['chain'] == [41, 41] and r['scale_bits'] == 22:
            name = '<b>%s (chosen)</b>' % name
        out.append([name, str(r['total_bits']), '2<sup>%d</sup>' % r['scale_bits'], '100%' if r['pass'] else 'failed', '%.4f' % worst])
    return out


NAMES = {'row0-pf': 'Starting point', 'row4-pf': 'N=4096, not seeded', 'row5-pf': '<b>Delivered</b>', 'row5-pk': 'Packed (compared only)', 'rowH-pf': 'Haq-style'}


def timing_rows(ds):
    out = []
    for k, name in NAMES.items():
        t = TM['settings'][k][ds]
        cell = lambda m: '%.0f <small>(%.0f&ndash;%.0f)</small>' % (t[m]['median'], t[m]['min'], t[m]['max'])
        out.append([name, str(t['runs']), cell('encrypt_ms'), cell('server_total_ms'), '%.1f' % t['decrypt_ms']['median'],
                    '%.0f%%' % (100 * t['decision_match_all_runs'])])
    return out


def net_rows(ds):
    out = []
    for k, name in NAMES.items():
        v = TM['settings'][k][ds]['calculated_network_ms']
        out.append([name] + ['%.2f / %.2f' % (x['first_patient'] / 1000, x['each_further_patient'] / 1000) for x in v.values()])
    return out


settle = (cont_('9','Choosing the final setting','amber')
 + '<p>Each encryption setting must also be strong enough. The ' + 'HE security standard <a href="#r18">[18]</a> gives, for each box size N, a limit on the total size of the number chain. It has four tables: some assume stronger attackers, including quantum computers. For N = 4096 the limits are <b>109, 88, 101 and 82</b> bits.</p>'
 + '<p>Our first choice (46 + 46 = 92 bits) was inside the first and third limits only. So we tested smaller chains on <b>every</b> test patient, five times each with new keys:</p>'
 + table(['Chain', 'Total bits', 'Scale', 'Same decision', 'Largest score error'], margin_rows(), 'tight')
 + '<div class="ask"><b>Chosen: 41 + 41 = 82 bits.</b> It is inside all four limits and sends the least. Every decision matched. The largest score error with this choice was within about a quarter of our 0.01 limit.</div>'
 + '<div class="warn"><b>What we give up:</b> a little accuracy room compared with 46 + 46. With the chosen setting the error stayed under 0.003, so only a patient whose score is that close to the boundary, where the model itself is undecided, could be expected to flip.</div>'
 + cont_('9','How much do the times vary?','amber')
 + '<p>Five main settings, five runs each, on the same laptop. Shown: the middle value, with the lowest and highest in brackets (milliseconds). <b>Cleveland:</b></p>'
 + table(['Setting', 'Runs', 'Lock', 'Server total', 'Unlock', 'Same decision'], timing_rows('cleveland'), 'tight')
 + '<p><b>Edinburgh:</b></p>' + table(['Setting', 'Runs', 'Lock', 'Server total', 'Unlock', 'Same decision'], timing_rows('edinburgh'), 'tight')
 + '<h2>What a network might add (calculated, not measured)</h2><p>Using the exact sizes: seconds for the first patient / each further patient, Cleveland.</p>'
 + table(['Setting', 'Fast office<br><small>100/100 Mbit/s</small>', 'Home-style<br><small>20 up / 50 down</small>', 'Slow link<br><small>5 up / 10 down</small>'], net_rows('cleveland'), 'tight')
 + '<p class="cap">Size divided by speed, plus one round trip. A real network was not tested, and neither was a second computer.</p>')

track1 = (
 '<h2>The headline</h2><p>Sent per Cleveland patient (shorter bar = lighter):</p>'
 + bar('Starting point (first web version)', big, big, sz(big), '#b4232a')
 + bar('Haq-style settings, one box per value', BJ['rowH-pf']['datasets'][C]['upload_bytes'], big, sz(BJ['rowH-pf']['datasets'][C]['upload_bytes']), '#b45309')
 + bar('<b>Our delivered setting</b> (one box per value)', BJ['row5-pf']['datasets'][C]['upload_bytes'], big, sz(BJ['row5-pf']['datasets'][C]['upload_bytes']), '#0f766e')
 + bar('Compared only: packed (+241 KB keys once)', BJ['row5-pk']['datasets'][C]['upload_bytes'], big, sz(BJ['row5-pk']['datasets'][C]['upload_bytes']), '#5b3a99')
 + '<div class="ask"><b>What we can now say:</b> on our laptop, the delivered setting sends about 51 times less per Cleveland patient than our starting point, and about 19 times less than the Haq-style setting in the same layout. Every decision stayed the same.</div>'
 '<h2>"Cost" means weight, not money</h2><p>It is the size of what is sent (data, keys, reply) and the time spent locking, calculating and unlocking.</p>'
 '<h2>Two ways to arrange the data</h2><div class="two">'
 + card('&#128274;&#128274;&#128274; One box per value (delivered)','<p><b>Good:</b> no rotation keys. The reply only reveals the score.<br><b>Bad:</b> 13 ciphertexts per patient.</p>' + B)
 + card('&#128230; All values in one box (compared only)','<p><b>Good:</b> smallest data per patient.<br><b>Bad:</b> needs rotation keys, and as built, other slots of the reply hold part-sums from which a user could work out the model\'s weights.</p>' + Pi) + '</div>' + W('slots','rotation','ablation')
 + cont_('9','Row by row','amber') + '<h2>What each change did (one box per value, Cleveland)</h2>'
 + table(HEAD, [brow('row0-pf',C,'0. Start: N=16384, no compression'), brow('row1-pf',C,'1. Shorter chain (40/30/40), zstd'),
    brow('row2-pf',C,'2. N=8192 (50/50)'), brow('row3-none-pf',C,'3. N=4096, no compression'), brow('row3-zlib-pf',C,'3. N=4096, zlib'),
    brow('row4-pf',C,'4. N=4096 (41/41), zstd'), brow('row5-pf',C,'<b>5. + seeded encryption (delivered)</b>'),
    brow('rowH-pf',C,'H. Haq-style settings')], 'tight')
 + '<ul><li><b>Rows 1, 2 and 4 (smaller settings):</b> the biggest saving. N = 4096 with a two-number chain still kept every decision. (Row 1 also switches compression on, so part of its drop comes from that.)</li>'
 '<li><b>Row 3 (compression):</b> saved about 22%. zstd and zlib gave the same size, and zstd was much faster. Our first web version had compression <b>off</b>.</li>'
 '<li><b>Row 5 (seeded encryption):</b> halved the upload. It works between our two libraries.</li>'
 '<li><b>Row 6 (keys):</b> the main method makes no relinearisation keys, and one box per value needs no rotation keys. Keys are made when the page loads and never stored. Shrinking the reply saves nothing at the two-number setting, because there is nothing left to drop.</li></ul>'
 '<h2>The same rows on Edinburgh</h2>' + table(HEAD, [brow('row0-pf','edinburgh','0. Start'), brow('row4-pf','edinburgh','4. N=4096'), brow('row5-pf','edinburgh','<b>5. Delivered</b>'), brow('rowH-pf','edinburgh','H. Haq-style')], 'tight')
 + cont_('9','Add-on and packed results','amber')
 + '<h2>Row 7: what the server sigmoid costs (Cleveland)</h2>' + table(HEAD, [brow('row5-pf',C,'Main method (for comparison)'), brow('row7-ref-pf',C,'Server cubic, starting settings'), brow('row7-8192-pf',C,'Server cubic, N=8192')], 'tight')
 + '<p>The cubic did work at N = 8192 with smaller scales than the pilot used. It still sends about 11 times more than the main method and needs extra keys. That is why it is only an add-on.</p>'
 '<h2>Packed layout and Haq-style packed (Cleveland)</h2>' + table(HEAD, [brow('row0-pk',C,'Packed, starting settings'), brow('row2-pk',C,'Packed, N=8192'), brow('row5-pk',C,'Packed, N=4096, seeded'), brow('rowH-pk',C,'Haq-style, full rotation keys (20 people)')], 'tight')
 + '<div class="warn"><b>An honest finding.</b> With only the four rotation keys it needs, packed is lighter even for one patient (30 KB plus 241 KB of keys, against 326 KB), and about 11 times lighter for each further patient. The 164 MB in our early pilot came from making a full default set of keys. We still deliver one box per value, as planned: it needs no extra keys and its reply reveals only the score. Whether to switch is a decision for the team.</div>'
 '<h2>Can we compare with Haq et al.\'s published times?</h2><p><b>No.</b> Their computer, test sizes and setup differ. Our fair comparison is row H: their settings on our laptop with our model and data. In their own paper, going from 8 chain numbers to 5 cut time from 15.60 s to 5.88 s and input from 476,922 to 276,395 bytes <a href="#r5">[5]</a>.</p>')
pages.append(sec('cheaper','9','Results: making it lighter (Track 1)','amber',
 'The delivered setting cut the upload per Cleveland patient from 16.3 MB to 326 KB with every decision unchanged.', track1 + settle))


def cvrows(ds):
    out = []
    for name, m in CV[ds]['models'].items():
        out.append([name, '%.4f &plusmn; %.4f' % (m['accuracy_mean'], m['accuracy_sd']), '%.4f' % m['auc_mean'],
                    '&ndash;' if name == 'LR' else '%+.4f' % m['gain_vs_lr'], '&ndash;' if name == 'LR' else ('yes' if m['passes_rule_a'] else '<b>no</b>')])
    return out


CVH = ['Model', 'Accuracy &plusmn; spread', 'ROC-AUC', 'Gain over LR', 'Bigger than spread?']
mrows = [[d.title(), 'one box per value' if l == 'per_feature' else 'packed', sz(r['upload_bytes']), '%.0f' % r['server_ms_mean']] for d, e in ML.items() for l, r in e['layouts'].items()]
pages.append(sec('better','10','Results: a better model? (Track 2)','amber',
 'No candidate was clearly better, so logistic regression stays.',
 '<h2>The three candidates</h2><div class="three">' + card('M1: tuned logistic regression','<p>Same kind of sums, no extra locked cost.</p>') + card('M2: linear SVM','<p>Also needs 1 multiplication level.</p>') + card('M4: small neural network','<p>Squares numbers in its middle layer. Needs about 3 levels.</p>') + '</div>' + W('svm','mlp')
 + '<h2>The rule: all three must be true</h2><div class="gate"><div><b>&#127919; Better</b><p>Gain larger than the spread between test rounds.</p></div><div><b>&#128230; Not much bigger</b><p>Upload per patient at most 1.5 times.</p></div><div><b>&#9201;&#65039; Not much slower</b><p>Server time at most 2 times.</p></div></div>'
 '<h2>Cleveland (LR spread %.4f)</h2>' % CV['cleveland']['spread_lr_sd'] + table(CVH, cvrows('cleveland'))
 + '<h2>Edinburgh (LR spread %.4f)</h2>' % CV['edinburgh']['spread_lr_sd'] + table(CVH, cvrows('edinburgh'))
 + '<p class="cap">These are averages over 100 rounds, so they differ a little from the single fixed test in section 7.</p>'
 + cont_('10','What the neural network would cost','amber')
 + table(['Dataset','Layout','Sent per patient','Sums ms'], mrows)
 + '<p>For comparison, logistic regression with the same kind of locking (not seeded) sends about 648 KB in about 1 ms (one box per value). The network sends about 5 times more and calculates far more than 2 times longer. So it fails <b>all three</b> parts.</p>'
 '<div class="ask"><b>Conclusion: the simplest model is the best balance.</b> That is a real result, not a failure.</div>'
 '<h2>But did Haq et al. not find the network better?</h2><p>They reported 0.8167 against 0.7883 on 60 Cleveland test records and 0.9737 against 0.9211 on a breast-cancer dataset, with the network about 14 to 18 times slower <a href="#r5">[5]</a>. That was one split of a small dataset, and some of their Cleveland figures do not agree with each other. Over our 100 rounds the difference on heart data disappears.</p>'
 '<p><b>Left out:</b> the ' + T('hybrid','hybrid models') + ', tree-based models (comparisons are expensive on locked data) and graphics processors (our libraries use the ordinary processor).</p>' + W('hybrid')))

pages.append(sec('safety','11','Safety: what is protected and what is not','teal',
 'The design keeps patient values and results unreadable to the server, but encryption cannot solve every risk.',
 '<h2>Who holds what</h2>' + table(['Item','Hospital browser','Server side'], [['Secret key','&#9989; only here','&#10060; never'],['Readable patient values and result','&#9989;','&#10060; never'],['Locked values and locked result','&#9989;','&#9989; (cannot read them)'],['Model weights','&#10060;','&#9989;']])
 + '<p>The hospital owns the data, so its authorised staff can see the inputs and the result.</p>' + W('threat') +
 '<p>Our ' + T('threat','threat model') + ' lists 15 threats and 5 kinds of attacker. It was first written for a single person as the user and still has to be updated to the hospital setting.</p>'
 '<h2>Three risks that remain</h2><div class="three">' + card('&#128025; Tampered page','<p>The server delivers the web page\'s code. A broken-into server could send altered code that leaks data before it is locked. This is the main remaining risk.</p>','red') + card('&#10067; Wrong answer','<p>Locking keeps data secret. It does <b>not</b> prove the server calculated correctly.</p>','red') + card('&#128064; Traffic clues','<p>Sizes, timing and how often requests arrive are still visible.</p>','red') + '</div>'
 '<h2>In the system today</h2><div class="two">' + card('&#9989; In place','<ul><li>Access token, limit per minute and ' + T('quota','daily quota') + '</li><li>A cap on requests handled at once</li><li>' + T('cors','Allowed-websites rule') + '</li><li>Only the two approved encryption settings, exactly</li><li>Size and format checks; damaged locked data rejected</li><li>' + T('sri','Integrity checks') + ' on the web page files</li><li>Logs without patient data</li><li>Known-flaw checks on libraries</li></ul>')
 + card('&#9744; Still missing','<ul><li>An independent security review</li><li>Testing a real deployment with a real certificate and firewall</li><li>Real user accounts (tokens are shared passes)</li><li>The container setup is only checked by the automatic tests on GitHub</li><li>Nothing proves the server calculated honestly</li></ul>') + '</div>'
 + cont_('11','The security self-check','teal') +
 '<p>Seven planned tests were run on one laptop, with AI assistance. It is a <b>self-check</b>: the team still has to review it, and it is not an independent assessment.</p>'
 + table(['Test', 'What we did', 'Result'], [
   ['1. Server never has the secret key', 'Automatic check of the server code.', 'passed'],
   ['2. No readable patient data on the server side', 'Recorded all traffic and searched it, both logs and the memory of both server programs for 84 forms of the patient\'s values and result. In every place a value known to be there was found, which shows the search works.', 'nothing readable found'],
   ['3. Bad input', '11,000 randomly damaged locked inputs and 2,000 damaged requests (' + T('fuzz','fuzz testing') + ').', 'no crash'],
   ['4. Overload', '200 requests with guessed passwords; 96 real requests, 24 at once; a 49 MB request.', 'limits worked; system stayed healthy'],
   ['5. Page and libraries', 'Altered three page files one at a time; checked libraries for known flaws.', 'altered files refused; one flaw in a test tool fixed'],
   ['6. Who may call', 'Wrong passwords and foreign websites.', 'refused'],
   ['7. Same answers', 'Decision comparison after changes.', 'same decisions'],
   ['Protected connection', 'Ran the gateway with a temporary certificate.', 'modern protection (TLS 1.3) worked']])
 + W('quota','cors','sri','fuzz')
 + '<div class="warn"><b>A real flaw was found and fixed.</b> The limit on requests could be reset by sending a new made-up password each time, so passwords could be guessed without limit. We confirmed it, fixed it, and added a test so it cannot come back.</div>'
 + '<p><b>Honest reading:</b> encryption does not notice damage. Some damaged locked data is accepted and simply gives a wrong number. The integrity checks catch altered files, but not an attacker who controls the whole server.</p>'
 '<h2>One more thing about the packed layout</h2><p>If packed were ever used, the reply would need an extra step to hide the part-sums, which needs a bigger setting. The model is built from public data, so little is at stake, but it is a real difference between the layouts.</p>'
 '<h2>Ethics</h2><p>Only public datasets are used. No data is collected from people. Demonstrations use dataset rows or made-up values. This is a screening research prototype, <b>not a diagnostic device</b>.</p>'))

# ------------------------------------------------------------------ 11 research
def borrow(title, cite, what, how, theirs, ours):
    return ('<div class="paper"><h3>%s</h3><p class="cite">%s</p><p><b>What it does, simply:</b> %s</p><p><b>How we use or change it:</b> %s</p>'
            '<div class="own"><div class="th"><small>FROM THE SOURCE</small>%s</div><div class="us"><small>OUR OWN WORK</small>%s</div></div></div>') % (title, cite, what, how, theirs, ours)
pages.append(sec('research','12','Ideas borrowed from research','purple',
 'The encryption method, the hospital scenario and several tools come from published work; the system, the tests and the comparisons are ours to build.',
 borrow('The CKKS encryption method','Cheon, Kim, Kim and Song (2017), "Homomorphic encryption for arithmetic of approximate numbers", ASIACRYPT <a href="#r2">[2]</a>.',
  'Locks lists of decimal numbers so they can be added and multiplied while locked. It accepts tiny rounding errors in exchange for working with decimals.',
  'We use it, through existing libraries, to lock patient values and calculate the score.','The mathematics of the encryption.','Choosing and testing settings for our model. We did not invent or change the encryption.')
 + borrow('The hospital scenario and sigmoid at the hospital','Haq, Chen and Chen (2025), "Privacy-preserving classification of medical tabular data with homomorphic encryption", Algorithms 18(12), 731 <a href="#r5">[5]</a>.',
  'A hospital gives non-sensitive data to a service provider to teach a model. Current patient data stays locked outside the hospital. The server returns a locked score; the hospital unlocks it and applies the curve (or simply checks whether the score is 0 or more).',
  'We follow the same scenario and the same main method. We change the client into a hospital web browser separate from the server, and send one ciphertext per value in the reference system. The authors do not say how they arranged the values; their use of rotation keys and constant data size suggest they were packed together.',
  'The scenario, the figure in section 4, and sigmoid-at-the-hospital.','The browser, gateway and service design, and measuring key sizes and client times, which their paper does not report.')
 + borrow('A paper-style baseline (row H)','Haq, Chen and Chen (2025) <a href="#r5">[5]</a>.',
  'They used one setting for every model (N = 8192, chain 31/26&times;6/31, scale 2<sup>26</sup>) and also showed that shorter chains cut time and size while too small a scale harms accuracy. They state that better guidance for choosing settings is needed.',
  'We ran their settings on our own data and computer, so comparisons are fair (<a href="#cheaper">section 9</a>). ' + B, 'The settings and the early evidence.', 'The re-run, the one-change-at-a-time tests, and a choice that must pass our checks and stay inside the security standard&rsquo;s limits.')
 + '<div class="cont purple"><div class="bar"><span class="num">12</span><h1>Borrowed ideas, continued</h1><a class="back" href="#map">&#8617; Overview map</a></div></div>'
 + borrow('Replacing the curve with a cubic (add-on mode)','Kim, Song, Kim, Lee and Cheon (2018), "Logistic regression model training based on the approximate homomorphic encryption", BMC Medical Genomics 11 (Suppl 4), 83 <a href="#r11">[11]</a>.',
  'Their work teaches a logistic regression model on encrypted data, using simple polynomial stand-ins for the sigmoid curve, fitted by least squares.',
  'We use least squares to fit our own cubic. We pick the fitting range from the scores of the <i>learning</i> rows (covering 99% of them, plus a margin of 1), and keep the formula symmetric around 50%, which saves one multiplication. We use their published cubic on the range &minus;8 to 8 only as a comparison.',
  'The idea of a least-squares polynomial; their comparison formula; the public copy of the Edinburgh data shared with their work.', 'Our fitted coefficients, range rule and checks. In our plain-number check, our cubic gave the same decisions as the true curve on both test sets. Our task is prediction, not teaching a model on locked data.')
 + borrow('Squaring as the middle step of a neural network (candidate M4)','Dowlin, Gilad-Bachrach, Laine, Lauter, Naehrig and Wernsing (2016), "CryptoNets", ICML <a href="#r12">[12]</a>; used in a small network by Haq et al. <a href="#r5">[5]</a>.',
  'Locked data cannot use the usual curved steps inside a neural network. Squaring a number is only a multiplication, so it works.',
  'We tested a small network with a squaring step (12 middle units) as one candidate. ' + B, 'The squaring idea and the earlier network results.', 'The cost-budget rule and repeated cross-validation to decide whether it is worth using.')
 + borrow('TenSEAL','Benaissa, Retiat, Cebere and Belfedhal (2021), "TenSEAL: A library for encrypted tensor operations using homomorphic encryption", arXiv:2104.03152 <a href="#r6">[6]</a>.',
  'A Python toolbox built on Microsoft SEAL <a href="#r9">[9]</a> that makes calculations on locked lists of numbers easier.',
  'Its direct access to SEAL runs our calculation service, including the packed measurements. Its easy interface was used only in the early trial.', 'The library.', 'The server logic and its input checks.')
 + '<div class="note"><b>Related work we mention but do not copy:</b> Naresh and Reddi (2025) <a href="#r7">[7]</a> also built encrypted logistic regression for heart disease. GuardML by Frimpong et al. (2024) <a href="#r13">[13]</a> mixes ordinary and homomorphic encryption to lighten the client\'s work; we leave that idea for the future. The browser tool node-seal <a href="#r8">[8]</a> and model tool scikit-learn are software we use as they are.</div>'))

# ------------------------------------------------------------------ 13 why, 14 questions, 15 limits (v2)
pages.append(sec('why','13','Why we made these choices','teal',
 'Each main choice has a simple reason, and most now have a measurement behind them.',
 table(['Choice','Why'], [
  ['Hospitals are the users', 'They own the patient data and need help with predictions without handing the data over.'],
  ['CKKS encryption', 'Heart measurements are numbers with decimals, and CKKS works with those.'],
  ['Logistic regression', 'It needs only multiplying and adding, and no tested alternative was clearly better.'],
  ['Sigmoid in the hospital\'s browser', 'The decision needs only whether the score is above 0. Doing the curve at home is lighter, and only the hospital can see the score either way.'],
  ['Server cubic kept as an add-on', 'It returns a locked percentage, and we measured what that extra costs.'],
  ['One box per value', 'No rotation keys, and the reply reveals only the score. Packed was measured and is lighter: a team decision to revisit.'],
  ['N = 4096, chain 41/41, scale 2<sup>22</sup>', 'Passed both checks on every test patient, sends the least, and is inside all four limits of the security standard.'],
  ['Seeded encryption and zstd compression', 'Measured: seeding halves the upload and compression saves about another 22%.'],
  ['Only two approved settings accepted', 'A sender cannot make the server use weak or strange settings.'],
  ['Fixed library versions', 'Newer TenSEAL versions rejected data locked by our browser library.'],
  ['No database', 'Nothing about patients needs to be kept.'],
  ['Compare with Haq-style settings on our own laptop', 'Times from different computers cannot be compared fairly.']])))

def qa(q, a_):
    return '<div class="card"><h3>&#10067; %s</h3><p>%s</p></div>' % (q, a_)

pages.append(sec('qa','14','Questions you may be asked','teal',
 'Short, honest answers for presenting the project.',
 qa('What is new here, if others have done encrypted prediction?', 'We build a working hospital-browser-to-server version and measure its weight step by step, including key sizes and browser times. Haq et al. do not report those. We do not claim to have invented the encryption or the sigmoid-at-the-hospital idea.')
 + qa('Does encryption make the prediction more accurate?', 'No. At best it matches the ordinary model. In our tests it gave the same decision every time.')
 + qa('How do you know the encrypted answers are right?', 'Every encrypted test compared each person\'s decision with the ordinary model: 100% matched. The sweep also required the score to be within 0.01.')
 + qa('Is 100% guaranteed for every future patient?', 'No. It was measured on 75 and 314 test people. A score extremely close to 0 could in principle flip because the encryption is approximate.')
 + qa('Why not use the packed layout, if it is lighter?', 'It is lighter and we say so. One box per value was the planned layout: it needs no rotation keys and its reply reveals only the score. Switching is a decision for the team.')
 + qa('Is it faster than Haq et al.?', 'We cannot say. Different computers and setups. We only compare their settings with ours on our own laptop.')
 + cont_('14','More questions','teal')
 + qa('Why is the neural network not used?', 'Over 100 test rounds it was not clearly better, and it sent about 5 times more data and took far longer.')
 + qa('What can a hacked server do?', 'It cannot read locked patient values. But it could send altered page code, or return a wrong answer. These are the main remaining risks.')
 + qa('Why are the times only rough?', 'They were measured on one laptop with client and server together. Repeated runs vary (section 9). Sizes are exact.')
 + qa('How strong is the encryption?', 'The main setting is rated 128-bit: its 82 bits are inside all four limits of the 2018 HE security standard, including the two that assume quantum computers. Newer guidelines were not checked, and meeting a table does not certify the whole system.')
 + qa('Has the security been tested?', 'Yes, as a self-check on one laptop. It found and fixed a flaw in the request limit. It is not an independent review.')
 + qa('Does the server learn the model\'s answer?', 'No. It only handles locked data. It does hold the model weights.')
 + qa('Is this ready for a hospital?', 'No. It is a research prototype. It needs an independent security review, a real protected deployment, tests on a real network and medical validation.')))

pages.append('<section id="limits" class="sec np amber"><div class="bar"><span class="num">15</span><h1>Limits and next steps</h1><a class="back" href="#map">&#8617; Overview map</a></div>'
 '<div class="one"><b>In one sentence:</b> The measurements are encouraging, but the system still needs an independent security review and real-world checks.</div>'
 '<h2>Current limits</h2><ul><li>Test sets are small, especially Cleveland (75 people).</li><li>Edinburgh features are unnamed (x1 to x9) in the copy we use.</li><li>All timings come from one laptop with no network delay, and are rough.</li><li>The web system offers one box per value only.</li><li>The security check was a self-check on one laptop, not an independent review.</li><li>Encryption does not check that the server calculated honestly.</li><li>The review of earlier research is incomplete (some papers could not be obtained) and cannot be exhaustive.</li></ul>'
 '<h2>What we can and cannot say</h2><table><tr><th>Statement</th><th>Allowed?</th></tr><tr><td>Same decisions as the ordinary model</td><td>Yes: 100% in every encrypted test we ran (pass mark 90%)</td></tr><tr><td>Lighter than the Haq-style fixed setting</td><td>Yes in sizes, on our laptop, for our model (row H)</td></tr><tr><td>One box per value is the lightest layout</td><td>No: packed measured lighter</td></tr><tr><td>A different model is better</td><td>No: none passed the rule</td></tr><tr><td>Encryption makes answers more accurate</td><td>No</td></tr><tr><td>We are faster than Haq et al. in absolute terms</td><td>No: different computers and setups</td></tr><tr><td>A graphics processor would speed it up</td><td>No: our libraries use the ordinary processor</td></tr></table>'
 '<h2>Next steps</h2><div class="road">' + ''.join('<div><span>%s</span>%s</div>' % r for r in [('Decide','Keep one box per value, or switch to packed'),('Secure','Get an independent security review and test a real deployment'),('Measure','Time the system on other computers and over a real network'),('Finish','Complete the review of earlier research'),('Present','Final report and demonstration')]) + '</div>'
 '<h2>Who looks after what</h2><table><tr><th>Person</th><th>Area</th></tr><tr><td>Abdullah</td><td>Web page, request system, architecture</td></tr><tr><td>Saif</td><td>Encryption pipeline and security tests</td></tr><tr><td>Hassan</td><td>Measurements and results tables</td></tr><tr><td>Khalid and Sarim</td><td>Data, sigmoid and model comparison</td></tr><tr><td>Naif</td><td>Security model, literature and reports (group leader)</td></tr></table>'
 '<p><b>Later ideas:</b> hybrid encryption to lighten the client (as in GuardML <a href="#r13">[13]</a>), and a locally installed client to reduce the tampered-page risk.</p></section>')

# ------------------------------------------------------------------ run it yourself
def cmd(text_):
    return '<pre class="cmd">%s</pre>' % text_.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

pages.append(sec('run','16','Run it yourself','teal',
 'A few typed commands run the automatic tests and show the whole system working on one laptop.',
 '<p>These steps are for the team\'s Windows laptop, where everything is already set up. Type them in <b>PowerShell</b>. The code is in <span class="f">c:\\dev\\fhe-heart-risk\\code</span>.</p>'
 '<h2>A. Test the calculation code</h2>'
 + cmd('cd c:\\dev\\fhe-heart-risk\\code\\fhe-ml-service\n..\\..\\.venv\\Scripts\\python.exe -m pytest')
 + '<p><b>You should see:</b> 34 tests passed.</p>'
 '<h2>B. Test the gateway</h2>'
 + cmd('cd c:\\dev\\fhe-heart-risk\\code\\backend\nnpm test')
 + '<p><b>You should see:</b> 31 tests: 30 passed, 0 failed, 1 skipped. The skipped one is the end-to-end test, which needs a running service.</p>'
 '<div class="note"><b>These results were checked on 29 November 2026.</b> If your numbers differ, something has changed: read the error message before going on.</div>'))
pages.append(cont_('16','See the system working','teal') +
 '<p>You need <b>two PowerShell windows</b>. Keep both open.</p>'
 '<h2>Window 1: the calculation service</h2>'
 + cmd('cd c:\\dev\\fhe-heart-risk\\code\\fhe-ml-service\n$env:FHE_SERVICE_TOKEN="dev-internal"\n..\\..\\.venv\\Scripts\\python.exe -m uvicorn app:app --port 8001')
 + '<h2>Window 2: the gateway and web page</h2>'
 + cmd('cd c:\\dev\\fhe-heart-risk\\code\\backend\n$env:FHE_SERVICE_TOKEN="dev-internal"\n$env:API_TOKENS="dev-client"\nnpm start')
 + '<h2>In your browser</h2><ol><li>Open <span class="f">http://127.0.0.1:3000</span></li><li>Open <b>Advanced</b> and type <span class="f">dev-client</span> as the API token.</li><li>Click <b>Fill with an example patient</b>.</li><li>Click <b>Encrypt and check risk</b>. With the Cleveland model and default choices you should see <b>Higher risk, about 88%</b>.</li><li>Open <b>What the server received</b>: only scrambled text.</li></ol>'
 '<p>When finished, press <b>Ctrl+C</b> in both windows. The two passwords above are only for this demonstration on your own laptop.</p>'
 '<h2>If something goes wrong</h2><table><tr><th>You see</th><th>What to do</th></tr>'
 '<tr><td>"Address already in use"</td><td>An old copy is still running. Close the old windows, then start again.</td></tr>'
 '<tr><td>"UNAUTHORIZED" on the page</td><td>The API token in Advanced must be exactly <span class="f">dev-client</span>.</td></tr>'
 '<tr><td>"FHE service is not reachable"</td><td>Window 1 is not running. Start it first.</td></tr>'
 '<tr><td>"REFUSING TO START: files differ"</td><td>A web page file was changed. If you changed it on purpose, run <span class="f">npm run integrity</span> in the gateway folder.</td></tr>'
 '<tr><td>"no model for dataset"</td><td>The model files are not stored in GitHub. Train them using the steps in <span class="f">code/README.md</span>.</td></tr></table>'
 '<p>On another computer, follow the setup steps in <span class="f">code/README.md</span> first.</p>')

# ------------------------------------------------------------------ 13 glossary
pages.append('<section id="glossary" class="sec np purple"><div class="bar"><span class="num">17</span><h1>Glossary</h1><a class="back" href="#map">&#8617; Overview map</a></div><div class="gl">'
 + ''.join('<div class="ge" id="g-%s"><b>%s</b><p>%s</p></div>' % (k, v[0], v[1]) for k, v in sorted(G.items(), key=lambda kv: kv[1][0].lower()))
 + '</div><p><a href="#map">&#8617; Back to the overview map</a></p></section>')

# ------------------------------------------------------------------ 14 refs
R = [
 (1,'State of Qatar (2016). Law No. (13) of 2016 on Personal Data Privacy Protection.'),
 (2,'Cheon, J. H., Kim, A., Kim, M., and Song, Y. (2017). Homomorphic encryption for arithmetic of approximate numbers. ASIACRYPT, Hong Kong.'),
 (5,'Haq, F., Chen, C., and Chen, Z. (2025). Privacy-preserving classification of medical tabular data with homomorphic encryption. Algorithms, 18(12), 731. https://doi.org/10.3390/a18120731 (CC BY 4.0).'),
 (6,'Benaissa, A., Retiat, B., Cebere, B., and Belfedhal, A. E. (2021). TenSEAL: A library for encrypted tensor operations using homomorphic encryption. arXiv:2104.03152.'),
 (7,'Naresh, V. S., and Reddi, S. (2025). Exploring the future of privacy-preserving heart disease prediction: A fully homomorphic encryption-driven logistic regression approach. Journal of Big Data, 12, 52.'),
 (8,'node-seal, version 7.0.0 (npm package). https://www.npmjs.com/package/node-seal'),
 (9,'Microsoft Research. Microsoft SEAL, release 4.1. https://github.com/microsoft/SEAL'),
 (10,'UCI Machine Learning Repository. Heart Disease. https://archive.ics.uci.edu/dataset/45/Heart+Disease'),
 (11,'Kim, A., Song, Y., Kim, M., Lee, K., and Cheon, J. H. (2018). Logistic regression model training based on the approximate homomorphic encryption. BMC Medical Genomics, 11 (Suppl 4), 83.'),
 (12,'Dowlin, N., Gilad-Bachrach, R., Laine, K., Lauter, K., Naehrig, M., and Wernsing, J. (2016). CryptoNets: Applying neural networks to encrypted data with high throughput and accuracy. ICML, New York.'),
 (13,'Frimpong, E., Nguyen, K., Budzys, M., Khan, T., and Michalas, A. (2024). GuardML: Efficient privacy-preserving machine learning services through hybrid homomorphic encryption. ACM/SIGAPP Symposium on Applied Computing.'),
 (16,'Detrano, R., et al. (1989). International application of a new probability algorithm for the diagnosis of coronary artery disease. American Journal of Cardiology, 64(5), 304-310.'),
 (17,'Kennedy, R. L., Burton, A. M., Fraser, H. S., McStay, L. N., and Harrison, R. F. (1996). Early diagnosis of acute myocardial infarction using clinical and electrocardiographic data at presentation: derivation and evaluation of logistic regression models. European Heart Journal, 17(8), 1181-1191.'),
 (18,'Albrecht, M., Chase, M., Chen, H., et al. (2018). Homomorphic Encryption Security Standard. HomomorphicEncryption.org.'),
]
pages.append('<section id="refs" class="sec np purple"><div class="bar"><span class="num">18</span><h1>References</h1><a class="back" href="#map">&#8617; Overview map</a></div>'
 '<p>Numbers [1] to [13] match the corrected Practicum Proposal Defense Report; numbers not used in this guide are skipped. [16] and [17] are the original dataset papers, as cited in Progress Report 2. [18] is the security standard. Facts about our own design, tests and plans come from the corrected defense report and the project\'s code and saved test results.</p>'
 + ''.join('<p class="ref" id="r%d"><b>[%d]</b> %s</p>' % (n, n, t) for n, t in R)
 + '<p><a href="#map">&#8617; Back to the overview map</a></p></section>')

CSS = r'''
@page{size:A4;margin:12mm 12mm 14mm 12mm;@bottom-right{content:counter(page);font:9pt "Segoe UI";color:#667}}
@page:first{@bottom-right{content:""}}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10.3pt/1.5 "Segoe UI",Arial,sans-serif;color:#1f2937;background:#fff}
a{color:#1d4ed8;text-decoration:none} .term{color:#1d4ed8;border-bottom:1px dotted #1d4ed8}
p{margin:5px 0 8px} ul{margin:4px 0 8px 18px;padding:0} li{margin:2px 0}
h2{font-size:13pt;margin:13px 0 5px;color:#0f2a43;break-after:avoid} h3{font-size:11pt;margin:2px 0 4px;break-after:avoid}
.sec.np{break-before:page}.cont{break-before:page}
.bar{display:flex;align-items:center;gap:10px;border-radius:10px;padding:8px 14px;color:#fff}
.bar h1{font-size:18pt;margin:0;flex:1;line-height:1.25}.num{background:#ffffff33;border-radius:50%;width:34px;height:34px;display:flex;align-items:center;justify-content:center;font-weight:700}
.back{color:#fff;font-size:8.5pt;border:1px solid #ffffff88;border-radius:20px;padding:2px 9px}
.red .bar{background:#b4232a}.teal .bar{background:#0f766e}.amber .bar{background:#b45309}.purple .bar{background:#5b3a99}.navy .bar{background:#0f2a43}
.one{border:2px solid #cbd5e1;border-radius:10px;padding:8px 12px;margin:10px 0;font-size:11pt;background:#f8fafc}
.cover{text-align:center;padding-top:8mm}
.cover h1{font-size:30pt;line-height:1.15;color:#0f2a43;margin:8px 20px}.kicker{letter-spacing:4px;color:#0f766e;font-weight:700}
.lede{font-size:12pt;color:#475569}
.summary{display:flex;gap:10px;margin:16px 0}.sbox{flex:1;border-radius:12px;padding:12px;text-align:center}.sbox span{font-size:28pt;display:block}.sbox.p{background:#fdecec}.sbox.i{background:#e3f4f1}.sbox.c{background:#fdf1dd}
.status{background:#f1f5f9;border-radius:10px;padding:10px;text-align:left;margin-top:16px}.small{font-size:8.8pt;color:#64748b}
.flow{display:flex;align-items:stretch;justify-content:center;gap:4px;margin:8px 0;break-inside:avoid}
.nd{flex:1;border:2px solid #0f766e;border-radius:10px;padding:6px 3px;text-align:center;background:#fff;color:#1f2937;display:flex;flex-direction:column;justify-content:center}
.nd .ic{font-size:18pt;line-height:1.3}.nd b{font-size:9.3pt;line-height:1.25}.nd small{font-size:8pt;color:#475569;line-height:1.25}
.nd.plain{border-color:#64748b}.nd.ok{border-color:#15803d;background:#ecfdf3}.nd.bad{border-color:#b4232a;background:#fdecec}.nd.prep{max-width:210px;margin:0 auto;border-style:dashed}
.harr{align-self:center;color:#64748b;font-size:13pt}.darr{text-align:center;color:#64748b;font-size:13pt;line-height:1.2}
.journey{break-inside:avoid}.lane{border-radius:12px;padding:5px 8px}.lane.hosp{background:#e8f0fe}.lane.net{background:#eaf5ea}.lh{font-size:8.5pt;font-weight:700;letter-spacing:.5px}
.toc{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin:12px 0}.stop{display:flex;gap:10px;align-items:center;border:2px solid #cbd5e1;border-radius:12px;padding:10px;color:#1f2937}
.stop>span{background:#0f2a43;color:#fff;border-radius:50%;min-width:30px;height:30px;display:flex;align-items:center;justify-content:center;font-weight:700}.stop small{display:block;color:#64748b}
.chip,.tag{border-radius:20px;padding:1px 8px;font-size:8pt;font-weight:700;color:#fff;white-space:nowrap}.chip.red{background:#b4232a}.chip.teal{background:#0f766e}.chip.amber{background:#b45309}.chip.purple{background:#5b3a99}
.tag.built{background:#15803d}.tag.pilot{background:#b45309}.tag.plan{background:#64748b}
.wdtm{break-inside:avoid;border:1.5px dashed #5b3a99;background:#f6f2fd;border-radius:10px;padding:6px 11px;margin:8px 0}.wh{font-weight:700;color:#5b3a99;font-size:9.5pt}
.w{font-size:9.2pt;margin:3px 0;break-inside:avoid}.w b{margin-right:6px}.more{font-size:7.8pt;white-space:nowrap}
.comic{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}.panel{border:3px solid #1f2937;border-radius:8px;padding:9px;display:flex;gap:10px;align-items:center;background:#fffdf5;break-inside:avoid}.panel span{font-size:30pt}
.note{background:#eef6ff;border-left:5px solid #1d4ed8;border-radius:6px;padding:7px 11px;margin:8px 0;break-inside:avoid}
.warn{background:#fff6e5;border-left:5px solid #c77700;border-radius:6px;padding:7px 11px;margin:8px 0;break-inside:avoid}
.ask{background:#0f2a43;color:#fff;border-radius:10px;padding:10px 14px;margin:10px 0;break-inside:avoid}
.three{display:flex;gap:9px;margin:8px 0}.two{display:flex;gap:10px;margin:8px 0}.card{flex:1;border:1.5px solid #cbd5e1;border-radius:10px;padding:8px 11px;break-inside:avoid}.card.red{background:#fdecec;border-color:#e8a5a8}.card.amber{background:#fdf6e8;border-color:#e6c58a}
.vs{display:flex;align-items:center;gap:10px;margin:7px 0;break-inside:avoid}.vs>div:not(.ar){flex:1;text-align:center;border-radius:10px;background:#ecfdf3;padding:6px}.vs .hot{background:#fdecec!important}.vs b{display:block;font-size:16pt}.vs small,.vs span{font-size:8.5pt;color:#475569}
.big{font-size:20pt;font-weight:700;text-align:center;color:#0f766e;margin:6px}
table{width:100%;border-collapse:collapse;margin:7px 0;font-size:9.2pt}th,td{border:1px solid #cbd5e1;padding:3.5px 6px;text-align:left;vertical-align:top}th{background:#eef2f7}tr{break-inside:avoid}
.cmp th.r{background:#fdecec}.cmp th.g{background:#e3f4f1}
.stage{break-inside:avoid;border:2px solid #0f766e;border-radius:12px;padding:6px 10px;margin:10px 0}.sh{display:flex;align-items:center;gap:8px}.sh h2{margin:0;flex:1}.si{font-size:18pt}.back2{font-size:8pt}
.st th{width:105px;background:#e3f4f1}
.io{display:flex;align-items:center;gap:8px}.io .in,.io .out{flex:1;border-radius:8px;padding:5px 9px;font-size:9.2pt}.io .in{background:#e8f0fe}.io .out{background:#ecfdf3}.io small{display:block;font-size:7.5pt;font-weight:700;color:#475569}
.fig{text-align:center;break-inside:avoid}.fig img{width:88%}.cap{font-size:8.5pt;color:#64748b}.center{text-align:center}.f{font-family:Consolas,monospace;font-size:9.3pt}pre.cmd{font:9.2pt/1.5 Consolas,monospace;background:#0f2a43;color:#fff;border-radius:8px;padding:8px 12px;margin:6px 0;white-space:pre-wrap;break-inside:avoid}
.mini{border:1.5px solid #cbd5e1;border-radius:10px;padding:7px 11px;break-inside:avoid;background:#f8fafc}
.curve{width:70%;margin:0 auto;break-inside:avoid}.alt{border:2px dashed #b45309;border-radius:12px;padding:8px 12px;background:#fdf6e8;break-inside:avoid}
.arch{display:flex;gap:6px;break-inside:avoid}.col{flex:1;border-radius:12px;padding:9px;color:#1f2937;border:2.5px solid}.col small{display:block;color:#475569}.col.blue{border-color:#2f5597;background:#e8f0fe}.col.grey{border-color:#64748b;background:#f1f5f9}.col.green{border-color:#548235;background:#eaf5ea}
.wire{text-align:center;font-size:8.8pt;background:#f1f5f9;border-radius:8px;padding:4px;margin-top:5px}.files{display:block;text-align:center;border:1.5px dashed #548235;border-radius:8px;padding:4px;margin-top:5px;font-size:9pt}
.feats{display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px}.feats div{background:#f1f5f9;border-radius:7px;padding:4px 8px;font-size:9pt}.feats small{display:block;color:#64748b}
.quad{display:grid;grid-template-columns:1fr 1fr;gap:5px;width:66%;margin:6px auto;break-inside:avoid}.quad div{text-align:center;border-radius:8px;padding:6px}.quad small{display:block}.tp,.tn{background:#dcfce7}.fn{background:#fecaca}.fp{background:#fef3c7}
.boxes{font-size:12pt;text-align:center}.boxes.big1{font-size:24pt}
.gate{display:flex;gap:9px;break-inside:avoid}.gate div{flex:1;border:2px solid #b45309;border-radius:10px;padding:8px;text-align:center}
.paper{border:1.5px solid #c4b5e8;border-radius:12px;padding:7px 11px;margin:9px 0;break-inside:avoid}.cite{font-size:8.8pt;color:#475569;font-style:italic}
.own{display:flex;gap:8px}.own>div{flex:1;border-radius:8px;padding:5px 9px;font-size:9.1pt}.own .th{background:#f1ecfb}.own .us{background:#e3f4f1}.own small{display:block;font-weight:700;font-size:7.5pt}
.road div{display:flex;gap:10px;border-left:5px solid #b45309;padding:4px 10px;margin:3px 0;background:#fdf6e8;break-inside:avoid}.road span{min-width:92px;font-weight:700}
.gl{column-count:2;column-gap:16px;margin-top:8px}.ge{break-inside:avoid;border-bottom:1px solid #e2e8f0;padding:4px 0}.ge p{margin:1px 0;font-size:9.2pt}
.ref{padding-left:30px;text-indent:-30px}
#idea{font-size:9.7pt}#idea .big{margin:6px 0}#limits{font-size:9.3pt}#limits h2{margin:8px 0 3px}#limits table td,#limits table th{padding:2.5px 6px}#limits .road div{padding-top:2px;padding-bottom:2px}
.hb{display:flex;align-items:center;gap:8px;margin:3px 0;break-inside:avoid}.hb span{width:210px;font-size:9pt}.hb>div{flex:1;background:#f1f5f9;border-radius:5px;height:15px}.hb i{display:block;height:15px;border-radius:5px}.hb b{width:62px;font-size:9pt}table.tight{font-size:8pt}table.tight td,table.tight th{padding:2.5px 3px}.card{break-inside:avoid;margin:5px 0}
'''

doc = '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Project Guide: Private Heart-Risk Prediction</title><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join(pages))

# ---------- checks: links resolve; each term is explained in a box no later than the section of first use
ids = re.findall(r'\sid="([^"]+)"', doc)
dups = sorted({i for i in ids if ids.count(i) > 1})
missing = sorted({h for h in re.findall(r'href="#([^"]+)"', doc) if h not in ids})
body = doc[doc.index('<body>'):doc.index('id="glossary"')]
chunks = body.split('<section')
seen_box = set(); late = []
for c in chunks:
    here = set()
    for m in re.finditer(r'data-keys="([^"]+)"', c):
        here |= set(m.group(1).split())
    for k in re.findall(r'class="term" href="#g-([a-z0-9]+)"', c):
        if k not in here and k not in seen_box:
            late.append(k)
    seen_box |= here
unboxed = sorted(set(G) - seen_box)
print('duplicate ids:', dups)
print('broken links:', missing)
print('terms linked before explanation:', sorted(set(late)))
print('glossary terms with no box:', unboxed)
print('internal links:', len(re.findall(r'href="#', doc)))
open(os.path.join(HERE, 'guide.html'), 'w', encoding='utf-8').write(doc)
