# MATH 4543 — Numerical Methods: Complete Study Guide

**Sources used (all read in full):** Lecture 1–4 slide decks (Syed Rifat Raiyan, IUT), Kaw chapter notes (*Measuring Errors*, *Sources of Error*, *Bisection*, *False-Position*, *Newton-Raphson*, *Secant*), and **Quiz 1** (5 Dec 2025) from `PrevExams`.

> **How to read this guide**
> - 🏷️ **[EXAM-CRITICAL]** = the topic appeared in, or closely resembles, a question in **Quiz 1** (the only past paper supplied).
> - 🏷️ **[PROOF-CANDIDATE]** = a derivation the slides/notes prove, so it is fair game for "prove that…" questions.
> - Figures are rasterised straight from the lecture PDFs. Captions cite the slide number **printed on the slide footer**.
> - Where the slides and Kaw's notes disagree numerically (e.g. $f'(2)\approx 10.263$ in the slides vs. $10.265$ in the notes), I follow the **slides**.
> - Items I added that are **not stated in the slides** (e.g. the iteration-count formula for bisection, a justification of the significant-digit rule) are marked ✳️ *(added)*.
> - Maths uses LaTeX (`$…$`) and flowcharts use Mermaid. Both render in Obsidian, GitHub, and VS Code (with the Markdown Preview Mermaid extension).

### What Quiz 1 actually asked (use this to prioritise)

| Quiz 1 question | Marks | Topic | Where in this guide |
|---|---|---|---|
| Q1 — *Prove* NR formula for the $k$-th root of $R$ | 3 | Newton–Raphson derivation | [T8](#t8), [Proof P3](#p3) |
| Q2a — Define significant digits; relate $m$ to $\epsilon_a$ | 1 | Significant digits | [T3](#t3), [Proof P8](#p8) |
| Q2b — Count sig. digits of six numbers | 3 | Sig-digit rules | [T3](#t3), [Bank F5](#f5) |
| Q3 — Sketch $f_1$ (False Position beats Bisection) and $f_2$ (Bisection beats False Position) | 3 | Bisection vs False Position | [T7](#t7), [T10](#t10) |
| Q4 — 4 iterations of False Position with $\lvert\epsilon_a\rvert$, $m$, $f(x_r)$ | 5 | False Position + error + sig. digits | [T7](#t7), [Bank F9](#f9), [Appendix A](#appA) |

---

<a id="index"></a>
# 📚 INDEX & BIG PICTURE

## The whole course in one diagram

```mermaid
flowchart TD
    NM["NUMERICAL METHODS<br/>approximate mathematical processes<br/>(integrals, ODEs, nonlinear equations)"]

    NM --> ERR["PART A — ERRORS<br/>How wrong is my answer?"]
    NM --> ROOT["PART B — ROOT FINDING<br/>Solve f(x) = 0 numerically"]

    ERR --> MEAS["T2 Measuring errors"]
    ERR --> SIG["T3 Significant digits"]
    ERR --> SRC["T4 Sources of error"]

    MEAS --> ET["True error Et<br/>needs the true value"]
    MEAS --> EA["Approximate error Ea<br/>needs only previous iterate"]
    ET --> RET["Relative true error εt"]
    EA --> REA["Relative approx. error εa"]
    REA --> SIG
    SIG --> MRULE["|εa| ≤ 0.5×10^(2−m) %<br/>m = digits at least correct"]

    SRC --> RO["Round-off error<br/>approximating NUMBERS<br/>(finite bits)"]
    SRC --> TR["Truncation error<br/>approximating PROCESSES"]
    TR --> TR1["chopping a series<br/>(Maclaurin e^x)"]
    TR --> TR2["finite step h<br/>instead of h→0"]
    TR --> TR3["finite rectangles<br/>instead of ∞"]

    ROOT --> BR["T5 BRACKETING methods<br/>guaranteed to converge<br/>need f(xl)·f(xu) < 0"]
    ROOT --> OP["T5 OPEN methods<br/>may diverge, but fast<br/>no bracket needed"]

    BR --> BIS["T6 Bisection<br/>xm = (xl+xu)/2"]
    BR --> FP["T7 False Position<br/>secant line between brackets"]
    OP --> NR["T8 Newton–Raphson<br/>tangent line, 1 guess"]
    OP --> SEC["T9 Secant<br/>secant line, 2 guesses"]

    BIS -. "replace midpoint by<br/>x-intercept of secant" .-> FP
    NR -. "replace f′ by<br/>finite difference" .-> SEC
    SEC -. "keep the bracket" .-> FP
    NR --> KR["k-th root, reciprocal<br/>(applications)"]

    REA ==>|"stopping test |εa| ≤ εs"| BIS
    REA ==>|"stopping test"| FP
    REA ==>|"stopping test"| NR
    REA ==>|"stopping test"| SEC

    classDef crit fill:#ffd6d6,stroke:#c00,stroke-width:2px;
    class SIG,MRULE,REA,FP,NR,BIS crit;
```

*(Red = appeared in Quiz 1.)*

## Relationship cheat-diagram of the four root-finders

```mermaid
flowchart LR
    A["Bisection<br/>bracketed · 2 guesses<br/>slow · always converges"] -->|"use f-values, not just signs<br/>(secant intercept instead of midpoint)"| B["False Position<br/>bracketed · 2 guesses<br/>often faster · always converges"]
    C["Newton–Raphson<br/>open · 1 guess + f′<br/>quadratic · may diverge"] -->|"approximate f′ by<br/>[f(xi) − f(xi−1)]/(xi − xi−1)"| D["Secant<br/>open · 2 guesses, no f′<br/>super-linear · may diverge"]
    D -->|"force the two guesses<br/>to always bracket the root"| B
```

## Table of contents

| # | Topic | Tag |
|---|---|---|
| [T1](#t1) | What are numerical methods? Analytical vs numerical | |
| [T2](#t2) | Measuring errors ($E_t,\epsilon_t,E_a,\epsilon_a$) | **[EXAM-CRITICAL]** |
| [T3](#t3) | Significant digits & the $m$–$\epsilon_a$ rule | **[EXAM-CRITICAL]** |
| [T4](#t4) | Sources of error: round-off & truncation | |
| [T5](#t5) | Root finding: bracketing vs open methods | |
| [T6](#t6) | Bisection method | **[EXAM-CRITICAL]** (compared in Q3) |
| [T7](#t7) | False Position (Regula Falsi) | **[EXAM-CRITICAL]** (Q3, Q4) |
| [T8](#t8) | Newton–Raphson | **[EXAM-CRITICAL]** (Q1) |
| [T9](#t9) | Secant method | [PROOF-CANDIDATE] |
| [T10](#t10) | Which method when? (comparison) | **[EXAM-CRITICAL]** (Q3) |
| [Part C](#partC) | **Step-by-step proofs P1–P11 with flowcharts** | |
| [Part D](#partD) | **Math problem banks F1–F13** | |
| [Part E](#partE) | **Q&A practice (35 questions incl. proof questions)** | |
| [App. A](#appA) | Quiz 1 fully solved | |
| [App. B](#appB) | One-page formula sheet | |

---

# PART A — ERRORS

<a id="t1"></a>
## T1 · What are numerical methods?

> 🧒 **Imagine this.** You want the exact height of a tree. You can't climb it, so you measure its shadow, do some geometry, and get "about 12.3 m". A numerical method is that: a recipe that gives a *good enough* answer when the *perfect* answer is too hard, too slow, or impossible to get.

**Bookish definition.** *Numerical methods are techniques to approximate mathematical processes (examples: integrals, differential equations, nonlinear equations).* They are one step in solving an engineering problem: **Problem description → Mathematical model → Solution of the mathematical model → Using the solution.**

**Easy definition.** Step-by-step approximation recipes that you repeat until the answer is "good enough".

**Real-world example.** Computing the standard-normal probability $\Phi(x)=\frac1{\sqrt{2\pi}}\int_{-\infty}^{x}e^{-t^2/2}dt$ — this integral has **no closed form**, so every statistics table or calculator uses a numerical method.

![Lecture 1 slide 5 — engineering problem-solving pipeline](img/L1_s05.png)
*Lecture 1, slide 5 — numerical methods are just one step in solving an engineering problem.*

### Analytical vs numerical solution (two "types" of solution)

| | **Analytical solution** | **Numerical solution** |
|---|---|---|
| 🧒 Imagine | Looking up the exact answer in a formula book | Walking toward the answer and stopping when close enough |
| Bookish | A closed-form symbolic expression giving the **exact** solution | An iterative procedure producing an **approximate** solution, refined until a stopping criterion is met |
| Easy | Exact, but lots of symbol-pushing | Approximate, converge till "good enough" |
| Example | Quadratic formula $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$ | Bisection applied to $ax^2+bx+c=0$ |

![Lecture 1 slide 6 — analytic vs numeric](img/L1_s06.png)
*Lecture 1, slide 6 — analytic (exact, symbol-heavy) vs numeric (approximate, converge till "good enough").*

### Why we need approximations (two reasons from slide 9)

1. **Cannot be solved analytically** — e.g. the standard normal CDF has no elementary antiderivative.
2. **Analytically intractable** — e.g. solving 1000 simultaneous linear equations in 1000 unknowns by hand-style symbolic manipulation.

---

<a id="t2"></a>
## T2 · Measuring errors  **[EXAM-CRITICAL]**

> 🧒 **Imagine this.** You and a friend guess a jar's number of candies. "I was off by 5" sounds small — but is it small if the jar had 10 candies? No. It's tiny if the jar had 10,000. So we always want errors *as a fraction of the size of the thing*. That's the whole story of this topic: **raw error → relative error**.

In any numerical analysis we (A) **identify** where the error comes from, (B) **quantify** it, (C) **minimise** it. This topic is (B).

There are **four** error measures, in two families:

| | Needs the true value? | Raw (absolute scale) | Relative (scale-free) |
|---|---|---|---|
| **True family** | Yes | True error $E_t$ | Relative true error $\epsilon_t$ |
| **Approximate family** | **No** (uses previous iterate) | Approximate error $E_a$ | Relative approximate error $\epsilon_a$ |

### 2.1 True error $E_t$

- 🧒 *How far off am I from the real answer, with sign?*
- **Bookish.** True error is the difference between the true (exact / ground-truth) value and the approximate value:
$$E_t=\text{True value}-\text{Approximate value}$$
- **Easy.** "Truth minus my guess."
- **Example (slides 5–7).** Forward-difference estimate of $f'(2)$ for $f(x)=7e^{0.5x}$, $h=0.3$:
  $f'(2)\approx\dfrac{f(2.3)-f(2)}{0.3}=\dfrac{22.107-19.028}{0.3}=10.263$. Exact: $f'(x)=3.5e^{0.5x}\Rightarrow f'(2)=9.5140$. So $E_t=9.5140-10.263=-0.749$.

![True error example, slide 6](img/L2_s06.png)
*Lecture 2, slide 6 — computing the approximate value $f'(2)\approx 10.263$.*

![True error example, slide 7](img/L2_s07.png)
*Lecture 2, slide 7 — exact value 9.5140 and $E_t=-0.749$.*

- **Problem:** $E_t=-0.749$ *looks* small, but for $f(x)=7\times10^{-6}e^{0.5x}$ the same set-up gives $E_t=-0.749\times10^{-6}$ — smaller yet the *relative* quality is identical. A low true error **doesn't** necessarily mean a good approximation; we need **scale invariance** (slide 8).

### 2.2 Relative true error $\epsilon_t$

- 🧒 *What **fraction** of the true value am I off by?*
- **Bookish.** The ratio of the true error to the true value: $\;\epsilon_t=\dfrac{\text{True error}}{\text{True value}}$.
- **Easy.** Error ÷ truth. Multiply by 100 for %.
- **Example (slides 9–10).** $\epsilon_t=\dfrac{-0.749}{9.5140}=-0.078726=-7.8726\%$; absolute: $|\epsilon_t|=7.8726\%$. For the $7\times10^{-6}$ version it's *also* $-0.078726$ — now the error is interpretable.

![Relative true error, slide 10](img/L2_s10.png)
*Lecture 2, slide 10 — relative true error, and the "spoiler": the scaled version gives the same $\epsilon_t$.*

### 2.3 Approximate error $E_a$

- 🧒 *I don't know the truth (that's why I'm computing!). So I compare my new answer with my last answer.*
- **Bookish.** The difference between the present approximation and the previous approximation:
$$E_a=\text{Present approximation}-\text{Previous approximation}$$
- **Easy.** "New guess minus old guess."
- **Example (slides 12–13).** $h=0.3\to10.263$; $h=0.15\to9.8800$. $E_a=9.8800-10.263=-0.38300$.

![Approximate error example](img/L2_s13.png)
*Lecture 2, slide 13 — $f'(2)$ with $h=0.3$ and $h=0.15$, then $E_a=-0.38300$.*

- **Same interpretability problem** (slide 14): with $f=7\times10^{-6}e^{0.5x}$, $E_a=-0.38300\times10^{-6}$.

### 2.4 Relative approximate error $\epsilon_a$   ← the workhorse

- 🧒 *What **fraction of my new answer** changed since last time? If tiny, I've stopped learning → stop iterating.*
- **Bookish.** The ratio of the approximate error to the present approximation:
$$\epsilon_a=\frac{E_a}{\text{Present approximation}}=\frac{\text{Current}-\text{Previous}}{\text{Current}}$$
 In percent and in absolute value (used in every algorithm):
$$\boxed{\;|\epsilon_a|=\left|\frac{\text{Current approximation}-\text{Previous approximation}}{\text{Current approximation}}\right|\times100\%\;}$$
- **Easy.** Percent change from the last iterate, measured against the new one.
- **Example (slides 15–16).** $\epsilon_a=\dfrac{-0.38300}{9.8800}=-0.038765=-3.8765\%$, $|\epsilon_a|=3.8765\%$.

![Relative approximate error slide 15](img/L2_s15.png)
*Lecture 2, slide 15 — definition of relative approximate error.*

### 2.5 How $\epsilon_a$ is used: the stopping rule

A pre-specified tolerance $\epsilon_s$ is chosen. After each iteration compute $|\epsilon_a|$:
- if $|\epsilon_a|\le\epsilon_s$ → **stop** (acceptable error reached);
- else iterate again (but also stop if a **maximum iteration count** is exceeded).

Alternatively specify how many significant digits you want → T3.

> ⚠️ **Common slip.** In bisection/false-position, "Current" = $x_m^{new}$ and "Previous" = $x_m^{old}$ (from the *previous iteration's* estimate), **not** the bracket ends. After iteration 1 there is **no** $\epsilon_a$ (dash "—" in the Quiz 1 table).

---

<a id="t3"></a>
## T3 · Significant digits  **[EXAM-CRITICAL]**

> 🧒 **Imagine this.** A ruler marked in millimetres. If you say "the pencil is 14.3 cm", the 1, 4 and 3 mean something. Writing "14.3000000" would be lying — the ruler can't see that far. **Significant digits are the digits you've earned the right to write.**

**Bookish definition.** *Significant figures (significant digits, precision, resolution) of a number in positional notation are the digits that are **reliable and necessary** to indicate the quantity of something — the digits known reliably in a reported number.*

**Easy definition.** The digits that carry real information (not just place-holding zeros).

**Real-world example.** Thermal expansion coefficient of steel $=6.47\ \mu\text{in/in/}^\circ\text{F}=0.00000647$ in/in/°F. Writing it to 2 decimal places gives $0.00$ — **all information lost**. That's why engineers use **scientific notation**.

![Significant digits intro](img/L2_s17.png)
*Lecture 2, slide 17 — why scientific format matters.*

### 3.1 The four rules (slide 18)

| Rule | Significant? | Example (from slide 18) |
|---|---|---|
| Non-zero digits | **Always** | 2.789 → 4 s.d. |
| Zeros **between** non-zero digits | **Always** | 4008 → 4; 4208.07 → 6 |
| **Leading** zeros | **Never** | 0.0439 → 3 |
| **Trailing** zeros | **Only if** the number has a decimal point (or deliberately declared significant) | 4.590 → 4; 4008.0 → 5; 4000.0 → 5 |

![Rules for significant digits](img/L2_s18.png)
*Lecture 2, slide 18 — the four rules with examples.*

### 3.2 Subtypes / special cases

| Case | 🧒 Imagine | Bookish | Example |
|---|---|---|---|
| **Ambiguous trailing zeros in an integer** | "15000 people" — did you count to the nearest person, or round to thousands? | Trailing zeros in an integer *may or may not* be significant → we report the **minimum** | 15000 may be 2, 3, 4 or 5 s.d. → minimum **2** |
| **Scientific (floating-point) notation** | Writing exactly how many digits you trust | **All** digits of the significand/coefficient are significant | $1.5\times10^4$ → 2; $1.50\times10^4$ → 3; $1.5000\times10^4$ → 5 |
| **Exact numbers** | "5 books" is exactly 5, not 4.9 | An exact number has **infinitely many** significant digits | $5.000\ldots$ ("arbitrary precision") |

![Scientific notation removes ambiguity](img/L2_s19.png)
*Lecture 2, slide 19 — scientific notation removes ambiguity; exact numbers have arbitrary precision.*

### 3.3 Mini-quiz (slide 20–21) and Quiz 1 Q2b

| Number  | Count | Why                                  |
| ------- | ----- | ------------------------------------ |
| 81      | 2     | non-zero                             |
| 26.2    | 3     | non-zero                             |
| 0.007   | 1     | leading zeros no                     |
| 5200.38 | 6     | between-zeros yes                    |
| 380.0   | 4     | trailing zeros after a decimal point |
| 78800   | 3     | trailing zeros in integer: minimum   |
| 78800.  | 5     | the "." makes the zeros significant  |

**Quiz 1 Q2b answers:** (a) 69.0 → **3**; (b) 69,420 → **4**; (c) $6.94200\times10^{911}$ → **6**; (d) 69.00420 → **7**; (e) 069420 → **4**; (f) 0.069420 → **5**.

### 3.4 The key relationship: $m$ vs $|\epsilon_a|$  **[EXAM-CRITICAL — Quiz 1 Q2a]**

> 🧒 **Imagine.** Each time you get one more correct digit, the relative error shrinks by a factor of 10. So "how small is $\epsilon_a$?" and "how many digits are right?" are the same question asked two ways — like measuring a distance in km or in m.

**Bookish.** If we want **at least $m$ significant digits to be correct** in an iterative answer, the absolute relative approximate error must satisfy
$$\boxed{\;|\epsilon_a|\le0.5\times10^{\,2-m}\ \%\;}$$
**Easy.** $m=1\Rightarrow\le5\%$; $m=2\Rightarrow\le0.5\%$; $m=3\Rightarrow\le0.05\%$; $m=4\Rightarrow\le0.005\%$.
Equivalent solve-for-$m$ form: $\;m\le2-\log_{10}\!\left(\dfrac{|\epsilon_a|}{0.5}\right)$, and **$m$ is the largest integer satisfying it** (if the right side is negative, $m=0$).

![Relationship m vs epsilon_a](img/L2_s22.png)
*Lecture 2, slide 22 — the rule $|\epsilon_a|\le0.5\times10^{2-m}\%$.*

**Worked example (slides 23).** Estimate $e^{0.7}$ with the Maclaurin series.
6 terms: $2.0136$; 5 terms: $2.0122$. $|\epsilon_a|=\left|\frac{2.0136-2.0122}{2.0136}\right|\times100=0.069527\%$.
Solve: $0.069527\le0.5\times10^{2-m}\Rightarrow0.1391\le10^{2-m}\Rightarrow\log_{10}0.1391=-0.8567\le2-m\Rightarrow m\le2.8567\Rightarrow\boxed{m=2}$.

![Example sig digits part 1](img/L2_s23.png)
*Lecture 2, slide 23 — computing the two approximations and $|\epsilon_a|$.*

![Example sig digits part 2](img/L2_s24.png)
*Lecture 2, slide 23 (second half) — solving the inequality for $m$.*

> ⚠️ **Common slip.** $m$ must be an **integer**: $2.8567\to2$ (round **down**, never up). A value of $|\epsilon_a|$ above 5% gives $m=0$ ("none of the significant digits are at least correct").

---

<a id="t4"></a>
## T4 · Sources of error

> 🧒 **Imagine this.** Baking from a recipe. Error 1: your scale only shows whole grams, so "0.4 g" becomes "0" (**round-off** — the *number* got squeezed). Error 2: the recipe says "bake until perfectly done" but you only check at 20, 30, 40 minutes (**truncation** — the *process* got cut short).

**Bookish.** Errors in solving an engineering problem arise from: (i) the **modelling** technique (unacceptable assumptions — e.g. assuming drag ∝ velocity when it is ∝ velocity²), (ii) **mistakes** in programs or in measurement of physical quantities, and — the two errors *inherent to numerical methods* —
- **Round-off error:** caused by approximating a **number**.
- **Truncation error:** caused by approximating a **mathematical process** (or modelling technique).

![Sources of error](img/L2_s25.png)
*Lecture 2, slide 24 — modelling, mistakes, and the two inherent errors.*

### 4.1 Round-off error

- 🧒 A calculator screen with 8 digits can't hold $\frac13$ forever.
- **Bookish.** A computer represents a number only approximately because registers have a **finite number of bits** (infinitely many bits would be required for most binary expansions), so numbers are **chopped or rounded**. Round-off error is the difference between the true number and its stored representation.
- **Easy.** Error from storing a number with too few digits/bits.
- **Example.** $\frac13\to0.333333$: round-off $=\frac13-0.333333=0.00000003\overline3$. Also $\pi$ and $\sqrt2$ must be approximated.
- **Famous consequence (Kaw notes, Patriot missile, 1991).** $\frac1{10}$ in a 24-bit register $=0.00011001100110011001100_2$, error $\approx9.537\times10^{-8}$ s per tick. After 100 hours: $9.537\times10^{-8}\times100\times3600\times10=0.3433$ s → range-gate shift $\approx687$ m vs the 137 m tolerance → missile failed; 28 people died.

![Round-off error](img/L2_s26.png)
*Lecture 2, slide 25 — a computer needs infinitely many bits; registers are finite, so we chop or round.*

**Subtypes of finite-precision storage:** *chopping* (just drop extra digits: $0.3333333\to0.333333$) vs *rounding* (round to nearest: $0.66666667\to0.666667$). Rounding gives smaller average error.

### 4.2 Truncation error

- 🧒 Stopping a never-ending recipe early.
- **Bookish.** Truncation error is the error caused by **approximating a mathematical procedure**. Examples: an infinite series with only the first few terms used; integrals where the number of rectangles is finite rather than infinite; a derivative approximated by a **secant** slope rather than a **tangent** slope.
- **Easy.** Error from "cutting the process short".

![Truncation error overview](img/L2_s27.png)
*Lecture 2, slide 26 — three families of truncation error: series, derivative step size, rectangles.*

There are **three subtypes** shown in the lectures:

**(a) Chopping terms of a series.**
- *Bookish:* using $n$ terms of an infinite series. $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$ approximated by three terms; truncation error $=e^x-\left(1+x+\frac{x^2}2\right)=\frac{x^3}{3!}+\frac{x^4}{4!}+\cdots$.
- *Easy:* the terms you threw away.
- *Example:* $e^{1.2}$ — terms $n=1..6$: $1,\ 2.2,\ 2.92,\ 3.208,\ 3.2944,\ 3.3151$ with $|\epsilon_a|=54.5,\ 24.7,\ 8.98,\ 2.62,\ 0.626\%$ → six terms give $|\epsilon_a|<1\%$.
- *How to reduce it?* **Use more terms.**

![Series truncation](img/L2_s28.png)
*Lecture 2, slide 27 — truncation error of a 3-term Maclaurin series; "Think: how to reduce this?"*

**(b) Finite step size instead of $h\to0$.**
- *Bookish:* $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}h$ is replaced by $f'(x)\approx\frac{f(x+h)-f(x)}h$ with finite $h$ (secant instead of tangent).
- *Example (slide 29):* $f(x)=x^2$, $f'(3)=6$ exactly; with $h=0.2$: $\frac{10.24-9}{0.2}=6.2$; truncation error $=6-6.2=-0.2$.
- *How to reduce it?* Make $h$ smaller — **but** see the mini-quiz below.

![Derivative limit definition](img/L2_s29.png)
*Lecture 2, slide 28 — replacing $h\to0$ with a finite $h$.*

![Derivative example](img/L2_s30.png)
*Lecture 2, slide 29 — $f'(3)$ for $x^2$ with $h=0.2$: exact 6, approx 6.2, error $-0.2$.*

**(c) Finite number of rectangles for an integral.**
- *Bookish:* $\int_a^bf(x)\,dx$ approximated by a finite sum of rectangle areas.
- *Example (slide 31):* $\int_3^9x^2dx=234$ exactly; two equal rectangles (left-endpoint heights) give $3^2\cdot3+6^2\cdot3=27+108=135$; truncation error $=234-135=99$. With 4 rectangles → approx $182.25$ (error $51.75$) — error falls as rectangles increase.

![Rectangles](img/L2_s32.png)
*Lecture 2, slide 31 — two rectangles under $y=x^2$ from 3 to 9: truncation error 99.*

### 4.3 Mini-quiz (slide 30): is $h=10^{-20}$ a good step size for $f'(3)$?

![h = 1e-20 mini quiz](img/L2_s31.png)
*Lecture 2, slide 30.*

**Answer: No.** Truncation error *would* be tiny, but in floating point $3+10^{-20}=3$ exactly (the increment is smaller than machine precision), so $f(x+h)-f(x)=0$ and the estimate is $0$ — a catastrophic **round-off (cancellation)** error. Moral: **reducing truncation error by shrinking $h$ eventually increases round-off error.** The two errors trade off.

### 4.4 Round-off vs Truncation — comparison

| | Round-off | Truncation |
|---|---|---|
| Caused by approximating | **numbers** (finite bits) | **processes** (series, limits, sums) |
| Typical cause | register length | few terms / large $h$ / few rectangles |
| Reduce by | more precision (double vs single) | more terms, smaller $h$, more rectangles |
| Slide example | $\frac13\to0.333333$ | $e^x$ with 3 terms; $f'(3)$ with $h=0.2$; 2 rectangles |
| Tension | shrinking $h$ ↑ round-off | |

---


# PART B — SOLVING NONLINEAR EQUATIONS $f(x)=0$

<a id="t5"></a>
## T5 · Root finding: the two families

> 🧒 **Imagine this.** You're looking for the spot where a hilly road crosses sea level. **Bracketing:** you find one point below sea level and one above, so you *know* the crossing lies between — you keep shrinking that window. **Open:** you just start somewhere and follow the slope of the road toward sea level — usually quicker, but you might walk off the map.

- **Root** of $f(x)=0$: a value $x$ with $f(x)=0$. **Nonlinear equation:** $f$ is not a straight line (e.g. $x^3-20=0$).

|             | **Bracketing methods**                                                                                           | **Open methods**                                                                                                         |
| ----------- | ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Bookish     | Start with two guesses $x_l,x_u$ that **enclose** the root ($f(x_l)f(x_u)<0$) and repeatedly reduce the interval | Start with one or two guesses that need **not** enclose the root; each new estimate is computed from the previous one(s) |
| Easy        | Trap the root, squeeze                                                                                           | Chase the root, no trap                                                                                                  |
| Convergence | **Guaranteed** (interval shrinks)                                                                                | **Not guaranteed**, but *much faster* when it works                                                                      |
| Examples    | **Bisection, False Position**                                                                                    | **Newton–Raphson, Secant**                                                                                               |

**Universal algorithm skeleton (all four methods).**

```mermaid
flowchart TD
    S(["Start"]) --> G["Choose initial guess/guesses"]
    G --> E["Compute new estimate of the root<br/>(method-specific formula)"]
    E --> ER["Compute |εa| = |(new − old)/new| × 100"]
    ER --> T{"|εa| ≤ εs ?"}
    T -- "yes" --> D(["Stop: report root and m"])
    T -- "no" --> M{"iterations > max ?"}
    M -- "yes" --> F(["Terminate and notify user"])
    M -- "no" --> U["Update guesses/bracket"]
    U --> E
```

---

<a id="t6"></a>
## T6 · Bisection method  **[EXAM-CRITICAL: baseline in Quiz 1 Q3]**

> 🧒 **Imagine this.** The game "guess my number between 1 and 100": I say "higher/lower" and you always guess the middle. Each guess halves the possibilities. Bisection is exactly that, with "higher/lower" replaced by "does $f$ change sign on the left half?"

**Bookish definition.** *The bisection method (binary-search method) finds a root of $f(x)=0$ by repeatedly halving an interval $[x_l,x_u]$ over which a continuous $f$ changes sign, keeping the half that still brackets the root.* It is based on the **theorem:**

> **Theorem.** If $f(x)$ is a real **continuous** function on $[x_l,x_u]$ and $f(x_l)\,f(x_u)<0$, then $f(x)=0$ has **at least one root** between $x_l$ and $x_u$.
> - If $f(x_l)f(x_u)>0$ there **may or may not** be a root (an even number of roots, or none).
> - If $f(x_l)f(x_u)<0$ there may be **more than one** (an odd number of) roots — the theorem only *guarantees one*.

**Easy definition.** Pick two points with opposite signs, test the midpoint, keep the half with opposite signs, repeat.

**Real-world example.** Finding $\sqrt[3]{20}$: solve $x^3-20=0$ on $[1,4]$ (below).

![Bisection theorem slide 10](img/L1_s10.png)
*Lecture 1, slide 10 — the theorem and Figure 1 (sign change ⇒ root).*

### 6.1 The four sign-change cases (subtypes of bracket)

| Case                          | Condition        | What it means                                                                        | Figure |
| ----------------------------- | ---------------- | ------------------------------------------------------------------------------------ | ------ |
| ① Sign change, one root       | $f(x_l)f(x_u)<0$ | At least one root guaranteed                                                         | Fig. 1 |
| ② Sign change, many roots     | $f(x_l)f(x_u)<0$ | Odd number (1, 3, …) of roots; bisection finds **one**                               | Fig. 4 |
| ③ No sign change, roots exist | $f(x_l)f(x_u)>0$ | Even number of roots in between (e.g. dips in and out) — *test fails to detect them* | Fig. 2 |
| ④ No sign change, no roots    | $f(x_l)f(x_u)>0$ | Genuinely no root                                                                    | Fig. 3 |

![Cases without sign change](img/L1_s11.png)
*Lecture 1, slide 11 — no sign change: roots may (Fig. 2) or may not (Fig. 3) exist.*

![Cases with sign change](img/L1_s12.png)
*Lecture 1, slide 12 — sign change: at least one root (Fig. 1); possibly more (Fig. 4).*

**Mini-quiz (slide 13) — "Does the theorem fail?"** The graph has a *jump* between $x_l\approx3.5$ and $x_u\approx5.8$ (sign change, but **no root**). The theorem does **not** fail — its hypothesis (**continuity**) is violated. This is the same pitfall as $f(x)=1/x$.

![Edge case](img/L1_s13.png)
*Lecture 1, slide 13 — a discontinuous function can change sign without having a root.*

### 6.2 The algorithm (slide 14)

1. Choose $x_l,x_u$ with $f(x_l)f(x_u)<0$.
2. $x_m=\dfrac{x_l+x_u}{2}$.
3. Check: if $f(x_l)f(x_m)<0$ → root in $[x_l,x_m]$ so $x_u\leftarrow x_m$; if $f(x_l)f(x_m)>0$ → root in $[x_m,x_u]$ so $x_l\leftarrow x_m$; if $=0$ → root is $x_m$, **stop**.
4. Recompute $x_m=\frac{x_l+x_u}2$.
5. $|\epsilon_a|=\left|\dfrac{x_m^{new}-x_m^{old}}{x_m^{new}}\right|\times100$.
6. If $|\epsilon_a|>\epsilon_s$ go to step 3, else stop (also stop if max iterations exceeded).

![Bisection algorithm](img/L1_s14.png)
*Lecture 1, slide 14 — the six-step algorithm.*

```mermaid
flowchart TD
    A(["Start"]) --> B["Choose xl, xu"]
    B --> C{"f(xl)·f(xu) < 0 ?"}
    C -- "no" --> B2["Choose new guesses<br/>(no bracket guaranteed)"] --> B
    C -- "yes" --> D["xm = (xl + xu)/2"]
    D --> E{"f(xl)·f(xm)"}
    E -- "< 0" --> F["xu = xm"]
    E -- "> 0" --> G["xl = xm"]
    E -- "= 0" --> H(["Root = xm. STOP"])
    F --> I["New xm = (xl + xu)/2<br/>|εa| = |(xm_new − xm_old)/xm_new|×100"]
    G --> I
    I --> J{"|εa| ≤ εs ?"}
    J -- "yes" --> K(["STOP: root ≈ xm"])
    J -- "no" --> E
```

### 6.3 Worked example (slides 15–21): $x^3=20$, $x_l=1$, $x_u=4$, three iterations

![Problem](img/L1_s16.png)
*Lecture 1, slide 16 — sanity check: $f(1)f(4)=(-19)(44)<0$, so $[1,4]$ is a valid bracket.*

$f(x)=x^3-20$.

| Iter | $x_l$ | $x_u$ | $x_m$ | $f(x_m)$ | $f(x_l)f(x_m)$ | new bracket | $\lvert\epsilon_a\rvert\%$ | $m$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 4 | 2.5 | −4.375 | (−19)(−4.375) > 0 | $[2.5,4]$ | — | — |
| 2 | 2.5 | 4 | 3.25 | 14.3281 | (−4.375)(14.3281) < 0 | $[2.5,3.25]$ | 23.1 | 0 |
| 3 | 2.5 | 3.25 | 2.875 | — | — | — | 13.0 | 0 |

Iteration 2: $|\epsilon_a|=\left|\frac{3.25-2.5}{3.25}\right|\times100=23.1\%$ (>5% ⇒ no correct digit). Iteration 3: $\left|\frac{2.875-3.25}{2.875}\right|\times100=13.0\%$. (True root $=2.7144$.)

![Iteration 2](img/L1_s19.png)
*Lecture 1, slide 19 — iteration 2: $x_m=3.25$, $|\epsilon_a|=23.1\%$.*

### 6.4 Advantages and drawbacks (slides 22–25)

| ✅ Advantages                                                             | ❌ Drawbacks                                                                                                                            |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| (a) **Always convergent** — the root is bracketed                        | (a) **Slow** — it only halves the interval                                                                                             |
| (b) Interval halves each step so the error can be **guaranteed/bounded** | (b) If one guess is already very near the root it still needs **many** iterations (Fig. slide 23)                                      |
|                                                                          | (c) **Cannot bracket a root that only touches the axis**, e.g. $f(x)=x^2=0$ (never negative)                                           |
|                                                                          | (d) **Singularity that flips sign**, e.g. $f=1/x$ on $[-2,3]$: $f(x_l)f(x_u)<0$ but no root; method converges to the singularity $x=0$ |

![Drawback b](img/L1_s23.png)
*Lecture 1, slide 23 — root very near $x_l$, but bisection still halves blindly.*

![Drawback c](img/L1_s24.png)
*Lecture 1, slide 24 — $x^2=0$ touches the axis; no bracket possible.*

![Drawback d](img/L1_s25.png)
*Lecture 1, slide 25 — $1/x$: sign change at a singularity, not a root.*

### 6.5 ✳️ *(added)* How many iterations are needed?
After $n$ iterations the bracket width is $\dfrac{x_u-x_l}{2^n}$ (see [Proof P10](#p10)). To get width $\le\delta$: $\;n\ge\log_2\!\dfrac{x_u-x_l}{\delta}$.

---

<a id="t7"></a>
## T7 · False Position (Regula Falsi)  **[EXAM-CRITICAL: Quiz 1 Q3 and Q4]**

> 🧒 **Imagine this.** You're hunting for the level where a lake is exactly "full". At level 0 it's 1 unit short; at level 10 it's 99 units over. Is the answer in the exact middle (5)? Obviously not — it's much closer to 0, because 0 was *almost* right. False Position uses that hint: it connects the two readings with a straight line and uses where the line hits zero as the guess.

**Bookish definition.** *The False Position (Regula Falsi) method is the **bracketed version of the secant method**: given $x_L,x_U$ with $f(x_L)f(x_U)<0$, the next estimate $x_r$ is the point where the **secant line through $(x_L,f(x_L))$ and $(x_U,f(x_U))$ crosses the $x$-axis**; the bracket is then updated by sign, as in bisection.* Historically it appears in Problem 26 of the Rhind Mathematical Papyrus.

![[Pasted image 20261122190355.png]]

**Easy definition.** Bisection, but instead of the midpoint you use the **x-intercept of the straight line** joining the two ends.

**Real-world example (Kaw notes).** Float ball of specific gravity 0.6, radius 5.5 cm: depth $x$ satisfies $x^3-0.165x^2+3.993\times10^{-4}=0$. From $[0,0.11]$: $x_r=0.0660,\ 0.0611,\ 0.0624$ with $|\epsilon_a|\approx8\%,\ 2.05\%$; $m=1$ after iteration 3.

![False position: what is it](img/L4_s09.png)
*Lecture 4, slide 9 — Regula Falsi: bracketed version of Secant; root must be bracketed; convergence guaranteed.*

![False position: why](img/L4_s10.png)
*Lecture 4, slide 10 — the secant/x-axis intersection is closer to the true root than the mid-point.*

### 7.1 Formula

$$\boxed{\,x_r=\frac{x_U\,f(x_L)-x_L\,f(x_U)}{f(x_L)-f(x_U)}\,}\qquad\text{equivalently}\quad x_r=x_U-\frac{f(x_U)\,(x_L-x_U)}{f(x_L)-f(x_U)}=x_L-\frac{f(x_L)\,(x_U-x_L)}{f(x_U)-f(x_L)}$$
(derived in [Proof P6/P7](#p6)). **The only difference from bisection is the formula for the new estimate** (steps 2 and 4).

![Derivation slide](img/L4_s11.png)
*Lecture 4, slide 11 — similar triangles $\triangle ABC\sim\triangle DAE$ give the formula.*

### 7.2 Algorithm (slide 12)

1. Choose $x_L,x_U$ with $f(x_L)f(x_U)<0$.
2. $x_r=\dfrac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}$.
3. If $f(x_L)f(x_r)<0$: $x_U\leftarrow x_r$. If $>0$: $x_L\leftarrow x_r$. If $=0$: root $=x_r$, stop.
4. Recompute $x_r$.
5. $|\epsilon_a|=\left|\dfrac{x_r^{new}-x_r^{old}}{x_r^{new}}\right|\times100$; compare with $\epsilon_s$; stop or repeat.

![Algorithm](img/L4_s12.png)
*Lecture 4, slide 12 — the False Position algorithm.*

```mermaid
flowchart TD
    A(["Start"]) --> B["Choose xL, xU with f(xL)·f(xU) < 0"]
    B --> C["xr = (xU·f(xL) − xL·f(xU)) / (f(xL) − f(xU))"]
    C --> D{"f(xL)·f(xr)"}
    D -- "< 0" --> E["xU = xr"]
    D -- "> 0" --> F["xL = xr"]
    D -- "= 0" --> G(["root = xr. STOP"])
    E --> H["recompute xr; |εa| = |(xr_new − xr_old)/xr_new|×100"]
    F --> H
    H --> I{"|εa| ≤ εs ?"}
    I -- "yes" --> J(["STOP; m from |εa| ≤ 0.5×10^(2−m)"])
    I -- "no" --> D
```

### 7.3 Types / behaviour (subtypes by function shape — Quiz Q3)

| Shape of $f$ on $[x_l,x_u]$ | Who wins? | Why |
|---|---|---|
| Nearly **linear** (or gently curved) | **False Position** (often 1–2 steps) | The secant is almost the function itself, so its x-intercept is almost the root |
| Strongly **curved** — flat for a long stretch then shoots up (or the reverse) | **Bisection** | The secant intercept lands far from the root and **one end stays fixed** ("stagnant endpoint"), so False Position creeps; bisection keeps halving regardless |
| Root very close to one endpoint, mild curvature | False Position | The intercept is dragged toward the endpoint with the smaller $\vert f\vert $ |

**Quiz 1 Q3 solution sketches.**

![Quiz 1 Q3 solution](img/Q1-3.png)
*Quiz 1, page 3 — official sketches. $f_1$ (False Position better): a smooth curve, close to a straight line near the crossing, with $x_{root}$ very near $x_l$ (it is the same shape as Lecture 1 slide 23, where bisection wastes iterations). $f_2$ (Bisection better): a curve that stays flat and then rises steeply, crossing the axis near $x_u$.*

*Lecture 4, slide 14 (mini-quiz): flat–then–steep function, $x_l=0.1$, $x_u=1$, root ≈ 0.83.*

![Mini quiz FP vs bisection](img/L4_s14.png)
*Lecture 4, slide 14 — for this shape the secant intercept (≈0.3) is far from the root (0.83): **Bisection** performs better.*

### 7.4 Advantages and disadvantages (slide 13)
✅ May converge faster than bisection; ✅ bracketed ⇒ convergence **guaranteed**.
❌ Essentially the same drawbacks as bisection (tangent roots, singularities, discontinuity) plus the stagnant-endpoint slowness on strongly curved functions.

### 7.5 Worked example = Quiz 1 Q4
Fully solved in **[Appendix A](#appA)** (plastic ratio, $f(x)=x^3-x-1$, $x_l=-1$, $x_u=2$).

---

<a id="t8"></a>
## T8 · Newton–Raphson method  **[EXAM-CRITICAL: Quiz 1 Q1]**

> 🧒 **Imagine this.** You're skiing down a slope in fog toward a valley floor (height 0). You can't see the floor, but you can feel the slope under your skis. You slide in a *straight line along the slope* until that line would hit the floor; from there you feel the new slope and do it again. Each straight slide gets you much closer.

**Bookish definition.** *The Newton–Raphson method is an **open** method for $f(x)=0$ based on the principle that if the guess of the root is $x_i$, drawing the **tangent** to the curve at $(x_i,f(x_i))$, the point $x_{i+1}$ where that tangent crosses the $x$-axis is an improved estimate:*
$$\boxed{\,x_{i+1}=x_i-\frac{f(x_i)}{f'(x_i)}\,}$$

**Easy definition.** New guess = old guess − (height ÷ slope).

**Real-world example.** $x^3=20$ from $x_0=3$: $x_1=2.74074,\ x_2=2.71467,\ x_3=2.71442$ (true root 2.71442).

![NR geometry](img/L3_s05.png)
*Lecture 3, slide 5 — the tangent at $x_i$ hits the axis at $x_{i+1}$.*

### 8.1 Derivations (two "types"): geometry and Taylor series → [Proofs P1, P2](#p1)

![NR derivation geometry](img/L3_s06.png)
*Lecture 3, slide 6 — slope $=\tan\theta=\frac{f(x_i)-0}{x_i-x_{i+1}}$ gives Eq. (1).*

![NR derivation Taylor](img/L3_s07.png)
*Lecture 3, slide 7 — Taylor series, keep first two terms, set $f(x_{i+1})=0$.*

### 8.2 Algorithm (slide 8)
1. Evaluate $f'(x)$ **symbolically**.
2. $x_{i+1}=x_i-\dfrac{f(x_i)}{f'(x_i)}$.
3. $|\epsilon_a|=\left|\dfrac{x_{i+1}-x_i}{x_{i+1}}\right|\times100$.
4. If $|\epsilon_a|>\epsilon_s$ go to step 2, else stop; also stop if max iterations exceeded.

![NR algorithm](img/L3_s08.png)
*Lecture 3, slide 8 — algorithm.*

```mermaid
flowchart TD
    A(["Start: f(x), x0, εs, max iterations"]) --> B["Compute f′(x) symbolically"]
    B --> C["x(i+1) = x(i) − f(x(i)) / f′(x(i))"]
    C --> D["|εa| = |(x(i+1) − x(i)) / x(i+1)| × 100"]
    D --> E{"|εa| ≤ εs ?"}
    E -- "yes" --> F(["STOP: root ≈ x(i+1)"])
    E -- "no" --> G{"max iterations reached?"}
    G -- "yes" --> H(["Terminate; notify user"])
    G -- "no" --> I["x(i) ← x(i+1)"] --> C
```

### 8.3 Worked example (slides 9–12): $x^3=20$, $x_0=3$

$f(x)=x^3-20$, $f'(x)=3x^2$.

| Iter | $x_i$ | $x_{i+1}$ | $\lvert\epsilon_a\rvert\%$ | $m$ |
|---|---|---|---|---|
| 1 | 3 | $3-\frac{7}{27}=2.74074$ | $\left\lvert\frac{2.74074-3}{2.74074}\right\rvert\!\times\!100=9.46$ | 0 |
| 2 | 2.74074 | $2.74074-\frac{0.587495}{22.5350}=2.71467$ | 0.960 | 1 |
| 3 | 2.71467 | $2.71467-\frac{5.57925\times10^{-3}}{22.1083}=2.71442$ | 0.00921 | 3 |

$m$: largest with $|\epsilon_a|\le0.5\times10^{2-m}$ → 0.960: $m\le1.7167$ ⇒ 1; 0.00921: $m\le3.7347$ ⇒ 3. Note the digits roughly **double** per step.

![NR example iteration 1](img/L3_s10.png)
*Lecture 3, slide 10 — iteration 1.*

![NR example iteration 2](img/L3_s11.png)
*Lecture 3, slide 11 — iteration 2.*

![NR example iteration 3](img/L3_s12.png)
*Lecture 3, slide 12 — iteration 3.*

**Mini-quiz (slide 13) — piecewise-linear $f$.** With $x_0$ on the steep first segment, the tangent cuts the axis at a point lying on the **second (shallower) segment**; the next tangent *is* that segment's line and lands **exactly** on the root. So **2 iterations** (a line is solved exactly in one NR step).

![Piecewise linear](img/L3_s13.png)
*Lecture 3, slide 13 — the piecewise-linear mini-quiz.*

### 8.4 Advantages (slide 14)
1. **Fast (quadratic) convergence** — number of correct significant digits roughly **squares** each iteration (watch: 1 → 3 → 6).
2. **Only one initial estimate** needed (open method) — but then convergence isn't guaranteed.

### 8.5 Drawbacks — four subtypes (slides 15–18)

| # | Drawback | 🧒 Imagine | Bookish | Example |
|---|---|---|---|---|
| 1 | **Divergence at inflection points** | Tangent at an S-bend flattens and flings you far away | If the guess or an iterate is near an **inflection point** (where concavity changes; $f''=0$) of $f$, NR may diverge away, then possibly converge back | $f(x)=(x-1)^3-0.512$ from $x_0=5$: iterates $5,\ 3.656,\ \dots,\ 0.92589,\ -30.119,\dots$ finally $0.2$ after 18 iterations; $\arctan x$ from $x_0=2$ diverges |
| 2 | **Division by zero** | Horizontal tangent never meets the axis | $f'(x_i)=0$ makes the formula undefined | $f(x)=x^3-0.03x^2+2.4\times10^{-6}$, $f'=3x^2-0.06x=0$ at $x=0$ and $0.02$ |
| 3 | **Oscillation near local max/min** | Bouncing in a bowl that never touches the floor | Iterates can oscillate around a local extremum without reaching a root, eventually dividing by a near-zero slope | $f(x)=x^2+2$ (no real root): iterates $-1.75,\ -0.304,\ 3.142,\dots$ |
| 4 | **Root jumping** | Tangent from a wave crest throws you to a different crossing | With an oscillating $f$ and several roots, a guess near one root may converge to **another** | $\sin$-like curve: guess $0.5499\to4.462\to7.5398$ |

![Inflection divergence](img/L3_s15.png)
*Lecture 3, slide 15 — divergence near an inflection point ($\arctan x$).*

![Division by zero](img/L3_s16.png)
*Lecture 3, slide 16 — $f'(x)=0$ gives division by zero.*

![Oscillations](img/L3_s17.png)
*Lecture 3, slide 17 — oscillation around a local minimum; $x^2+2=0$ has no real roots.*

![Root jumping](img/L3_s18.png)
*Lecture 3, slide 18 — root jumping.*

### 8.6 Application: replacing costly operations (slide 19)  — division without dividing

To compute $b/a=b\cdot\frac1a$, find $c=\frac1a$ by solving $f(c)=a-\frac1c=0$. Since $f'(c)=\frac1{c^2}$,
$$c_{i+1}=c_i-\frac{a-1/c_i}{1/c_i^2}=c_i-c_i^2\!\left(a-\tfrac1{c_i}\right)=\boxed{c_i\,(2-c_i\,a)}$$
— **no division** inside the iteration (only multiplications and a subtraction). Each iteration costs $3+3+3=9$ clock cycles (two fmul + one fadd/fsub at 3 cycles each); typically 1–6 iterations (2 with a look-up table; can use fused multiply-subtract `fmsub`). Floating-point **division costs 15–25 cycles**, so this is a win. *Think question:* for **square roots** use $f(x)=x^2-R$ → $x_{i+1}=\frac12\!\left(x_i+\frac R{x_i}\right)$ (this is the $k=2$ case of [Proof P3](#p3)). See [Proof P9](#p9).

![Division application](img/L3_s19.png)
*Lecture 3, slide 19 — NR for reciprocals and typical functional-unit speeds.*

---

<a id="t9"></a>
## T9 · Secant method  [PROOF-CANDIDATE]

> 🧒 **Imagine this.** Newton–Raphson needs the exact slope, which is expensive to compute. Instead, take your **last two positions**, draw the straight line through them, and slide along it to the axis. You've replaced "the slope right here" by "the average slope between my last two points".

**Bookish definition.** *The secant method is an open method that approximates the derivative in Newton–Raphson by the backward finite difference $f'(x_i)\approx\dfrac{f(x_i)-f(x_{i-1})}{x_i-x_{i-1}}$, giving*
$$\boxed{\,x_{i+1}=x_i-\frac{f(x_i)\,(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}\,}$$
*It requires **two** initial guesses, which need **not** bracket the root.*

**Easy definition.** Newton's method with the slope estimated from the two latest points.

**Real-world example.** Float-ball equation with $x_{-1}=0.02$, $x_0=0.05$: $x_1=0.06461$ ($|\epsilon_a|=22.62\%$, $m=0$), $x_2=0.06241$ (3.525%, $m=1$), $x_3=0.06238$ (0.0595%, $m=2$).

![Secant what is it](img/L4_s03.png)
*Lecture 4, slide 3 — two guesses, may not bracket, open method.*

![Secant why](img/L4_s04.png)
*Lecture 4, slide 4 — derivative is "costly" so approximate it.*

### 9.1 Two derivations → [Proofs P4, P5](#p4)

![Secant geometry](img/L4_s05.png)
*Lecture 4, slide 5 — similar triangles $ABE$ and $DCE$.*

### 9.2 Algorithm (slide 6)
1. Approximate $f'(x_i)=\frac{f(x_i)-f(x_{i-1})}{x_i-x_{i-1}}$.
2. $x_{i+1}=x_i-\frac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$.
3. $|\epsilon_a|=\left|\frac{x_{i+1}-x_i}{x_{i+1}}\right|\times100$.
4. If $|\epsilon_a|>\epsilon_s$ repeat (shift: $x_{i-1}\leftarrow x_i$, $x_i\leftarrow x_{i+1}$); else stop. Check max iterations.

![Secant algorithm](img/L4_s06.png)
*Lecture 4, slide 6 — algorithm.*

```mermaid
flowchart TD
    A(["Start: x(i−1), x(i), εs"]) --> B["x(i+1) = x(i) − f(x(i))·(x(i) − x(i−1)) / (f(x(i)) − f(x(i−1)))"]
    B --> C["|εa| = |(x(i+1) − x(i)) / x(i+1)| × 100"]
    C --> D{"|εa| ≤ εs ?"}
    D -- "yes" --> E(["STOP"])
    D -- "no" --> F["x(i−1) ← x(i); x(i) ← x(i+1)"] --> B
```

### 9.3 Pros and cons (slide 7)
✅ Avoids the cost of symbolic derivatives; ✅ typically faster than bracketing methods (bisection).
❌ **Division by zero** if $f(x_i)=f(x_{i-1})$; ❌ slower than Newton–Raphson (derivative only approximated); ❌ **no guarantee** of convergence.

![Pros and cons](img/L4_s07.png)
*Lecture 4, slide 7 — advantages / disadvantages.*

**Mini-quiz (slide 8): which pair is inappropriate for $\sin x=0$?** **(B) $\frac\pi4$ and $\frac{3\pi}4$**: $\sin\frac\pi4=\sin\frac{3\pi}4=\frac{\sqrt2}2$ ⇒ $f(x_i)-f(x_{i-1})=0$ ⇒ **division by zero**. The other pairs have different $f$-values.

![Secant mini quiz](img/L4_s08.png)
*Lecture 4, slide 8 — bad initial guesses for $\sin x$.*

---

<a id="t10"></a>
## T10 · Comparison: which method, when?  **[EXAM-CRITICAL: Quiz 1 Q3]**

| Property | Bisection | False Position | Newton–Raphson | Secant |
|---|---|---|---|---|
| Family | Bracketing | Bracketing | Open | Open |
| Initial guesses | 2 (bracket) | 2 (bracket) | **1** | 2 (any) |
| Needs $f'$? | No | No | **Yes (symbolic)** | No |
| New-estimate formula | $\frac{x_l+x_u}2$ | $\frac{x_uf(x_l)-x_lf(x_u)}{f(x_l)-f(x_u)}$ | $x_i-\frac{f(x_i)}{f'(x_i)}$ | $x_i-\frac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$ |
| Convergence guaranteed? | **Yes** | **Yes** | No | No |
| Speed | Slow (halves interval) | Often faster, can stagnate | **Fastest** (quadratic) | Between bisection and NR |
| Main failure modes | $x^2=0$, $1/x$, slow | same + stagnant endpoint | inflection, $f'=0$, oscillation, root jumping | $f(x_i)=f(x_{i-1})$, divergence |
| Slide example result | $x^3=20$: 13.0% after 3 its | Quiz 1 Q4 | $x^3=20$: 0.009% after 3 its | float ball: 0.06% after 3 its |

> **Rule of thumb:** Bisection when you need *certainty*; False Position when $f$ is smooth and nearly linear; Newton–Raphson when $f'$ is cheap and you have a good guess; Secant when $f'$ is awkward.

---


<a id="partC"></a>
# PART C — STEP-BY-STEP PROOFS (every line explained + flowchart)

> **How to answer a "prove that…" question in the exam (Quiz 1 rubric for Q1: 1 mark for *starting from the right formula*, 2 marks for *correct derivation*).**
> 1. Write the **starting formula** you are allowed to assume (e.g. the NR formula).
> 2. State the **substitution** (what is $f$?).
> 3. Do the algebra **one small step per line**, with a reason beside each line.
> 4. End with the exact target expression and **Q.E.D.**

| Proof | Result proved | Source | Tag |
|---|---|---|---|
| [P1](#p1) | NR formula (geometry/slope) | Lecture 3 slide 6 | [PROOF-CANDIDATE] |
| [P2](#p2) | NR formula (Taylor series) | Lecture 3 slide 7 | [PROOF-CANDIDATE] |
| [P3](#p3) | NR for $k$-th root: $x_{i+1}=\frac1k\big[(k-1)x_i+\frac R{x_i^{k-1}}\big]$ | **Quiz 1 Q1** | **[EXAM-CRITICAL]** |
| [P4](#p4) | Secant formula (finite-difference substitution) | Lecture 4 slide 4 | [PROOF-CANDIDATE] |
| [P5](#p5) | Secant formula (similar triangles) | Lecture 4 slide 5 | [PROOF-CANDIDATE] |
| [P6](#p6) | False-position formula (similar triangles) | Lecture 4 slide 11 | [PROOF-CANDIDATE] |
| [P7](#p7) | Equivalent forms (6),(7) of False Position (secant resemblance) | Lecture 4 slide 11 | [PROOF-CANDIDATE] |
| [P8](#p8) | $\lvert\epsilon_a\rvert\le0.5\times10^{2-m}\%$ ⇒ $m$ correct digits ✳️ | Lecture 2 slide 22 | **[EXAM-CRITICAL]** (Q2a) |
| [P9](#p9) | NR for reciprocal: $c_{i+1}=c_i(2-ac_i)$ | Lecture 3 slide 19 | [PROOF-CANDIDATE] |
| [P10](#p10) | Bisection guarantee & halving ✳️ | Lecture 1 / Kaw | |
| [P11](#p11) | Truncation errors: $e^x$ series and $f'(x)$ for $x^2$ | Lecture 2 slides 27–29 | |

---

<a id="p1"></a>
## P1 · Newton–Raphson formula from geometry  [PROOF-CANDIDATE]

**Claim.** If the tangent to $y=f(x)$ at $(x_i,f(x_i))$ meets the $x$-axis at $x_{i+1}$, then $x_{i+1}=x_i-\dfrac{f(x_i)}{f'(x_i)}$.

**Given:** $f$ differentiable at $x_i$, $f'(x_i)\ne0$. **Goal:** solve for $x_{i+1}$.

![Geometry for P1](img/L3_s06.png)
*Lecture 3, slide 6 — the triangle formed by the tangent, the vertical drop and the $x$-axis.*

| Step | Line | Explanation of the line |
|---|---|---|
| 1 | $f'(x_i)=\tan\theta$ | The derivative at a point is **the slope of the tangent** there; the slope of a line is the tangent of the angle $\theta$ it makes with the $x$-axis. |
| 2 | $\tan\theta=\dfrac{\text{rise}}{\text{run}}=\dfrac{f(x_i)-0}{x_i-x_{i+1}}$ | In the right-angled triangle, **rise** = vertical side = $f(x_i)$ (from the axis height 0 up to the curve). **Run** = horizontal side = from where the tangent hits the axis ($x_{i+1}$) to $x_i$, i.e. $x_i-x_{i+1}$. |
| 3 | $f'(x_i)=\dfrac{f(x_i)}{x_i-x_{i+1}}$ | Combine steps 1–2 (and drop "−0"). |
| 4 | $x_i-x_{i+1}=\dfrac{f(x_i)}{f'(x_i)}$ | Multiply both sides by $(x_i-x_{i+1})$ and divide by $f'(x_i)$ (allowed since $f'(x_i)\ne0$). |
| 5 | $x_{i+1}=x_i-\dfrac{f(x_i)}{f'(x_i)}$ | Rearrange: move $x_{i+1}$ to the left, the fraction to the right. **Q.E.D.** |

**Flowchart of P1**
```mermaid
flowchart TD
    A["Start: tangent at (xi, f(xi)) meets x-axis at x(i+1)"] --> B["Slope of tangent = f′(xi) = tanθ"]
    B --> C["Read slope from the triangle:<br/>rise = f(xi) − 0, run = xi − x(i+1)"]
    C --> D["f′(xi) = f(xi) / (xi − x(i+1))"]
    D --> E["Solve: xi − x(i+1) = f(xi)/f′(xi)"]
    E --> F["x(i+1) = xi − f(xi)/f′(xi)  ∎"]
```

---

<a id="p2"></a>
## P2 · Newton–Raphson formula from the Taylor series  [PROOF-CANDIDATE]

**Claim.** Truncating the Taylor series after the linear term and demanding $f(x_{i+1})=0$ gives the same formula.

![Taylor derivation](img/L3_s07.png)
*Lecture 3, slide 7.*

| Step | Line | Explanation |
|---|---|---|
| 1 | $f(x+h)=f(x)+f'(x)h+f''(x)\dfrac{h^2}{2!}+f'''(x)\dfrac{h^3}{3!}+\cdots$ | **Taylor series**: the value at a nearby point $x+h$ is rebuilt from derivatives at $x$. |
| 2 | Put $x=x_i$, $h=x_{i+1}-x_i$: $\;f(x_{i+1})=f(x_i)+f'(x_i)(x_{i+1}-x_i)+\dfrac{f''(x_i)}{2!}(x_{i+1}-x_i)^2+\cdots$ | Rename: the base point is the current guess; the step is the move to the next guess. |
| 3 | $f(x_{i+1})=0$ ⇒ $0=f(x_i)+f'(x_i)(x_{i+1}-x_i)+\dfrac{f''(x_i)}{2!}(x_{i+1}-x_i)^2+\cdots$ | We **want** $x_{i+1}$ to be a root, so set LHS to 0. |
| 4 | $0\approx f(x_i)+f'(x_i)(x_{i+1}-x_i)$ | **Keep only the first two terms.** If $x_{i+1}$ is close to $x_i$, $(x_{i+1}-x_i)^2$ is tiny and the rest is negligible. *This is an approximation — the "≈" replaces "=".* |
| 5 | $f'(x_i)(x_{i+1}-x_i)\approx-f(x_i)$ | Subtract $f(x_i)$ from both sides. |
| 6 | $x_{i+1}-x_i\approx-\dfrac{f(x_i)}{f'(x_i)}$ | Divide by $f'(x_i)\ne0$. |
| 7 | $x_{i+1}\approx x_i-\dfrac{f(x_i)}{f'(x_i)}$ | Add $x_i$. This is the **same** formula as P1. **Q.E.D.** |

> 💡 *Bonus insight:* the dropped terms ($\frac{f''}{2!}(\cdot)^2+\dots$) are exactly the **truncation error** of NR — it is the method's built-in approximation, and why NR is exact for linear $f$ (where $f''=0$), consistent with the piecewise-linear mini-quiz.

```mermaid
flowchart TD
    A["Taylor series of f around xi"] --> B["Evaluate at x(i+1)"]
    B --> C["Impose f(x(i+1)) = 0"]
    C --> D["Truncate: keep f(xi) + f′(xi)(x(i+1) − xi)"]
    D --> E["0 ≈ f(xi) + f′(xi)(x(i+1) − xi)"]
    E --> F["Isolate x(i+1)"]
    F --> G["x(i+1) ≈ xi − f(xi)/f′(xi)  ∎"]
```

---

<a id="p3"></a>
## P3 · Newton–Raphson for the $k$-th root  **[EXAM-CRITICAL — Quiz 1 Q1, 3 marks]**

**Claim.** Let $R>0$, $k\ne0$ (in practice a positive integer, $k\ge2$). The NR formula for $\sqrt[k]{R}$ is
$$x_{i+1}=\frac1k\left[(k-1)x_i+\frac{R}{x_i^{\,k-1}}\right].\tag{1}$$

**Strategy.** (a) Turn "find $\sqrt[k]R$" into "find a root of some $f$". (b) Plug into NR. (c) Simplify to match (1).

![Quiz 1 Q1](img/Q1-1.png)
*Quiz 1, page 1 — Question 1 and the official solution.*

| Step | Line | Explanation of the line |
|---|---|---|
| 0 | $x_{i+1}=x_i-\dfrac{f(x_i)}{f'(x_i)}$ | **(1 mark)** The NR formula for solving $f(x)=0$. State it first — it is the thing we are allowed to assume. |
| 1 | Let $x=\sqrt[k]R$ | Name the unknown we want. |
| 2 | $\Rightarrow x^k=R$ | Raise both sides to the power $k$ (undoes the $k$-th root). |
| 3 | $\Rightarrow x^k-R=0$ | Move $R$ over so that the right side is 0 — NR needs the form $f(x)=0$. |
| 4 | Take $f(x)=x^k-R$ | The function whose root is $\sqrt[k]R$. (Any root of $f$ satisfies $x^k=R$.) |
| 5 | $f'(x)=kx^{k-1}$ | Power rule; $R$ is a constant so its derivative is 0. |
| 6 | $x_{i+1}=x_i-\dfrac{x_i^k-R}{k\,x_i^{k-1}}$ | **Substitute** $f$ and $f'$ evaluated at $x_i$ into step 0. |
| 7 | $=\dfrac{k\,x_i\cdot x_i^{k-1}-x_i^k+R}{k\,x_i^{k-1}}$ | Put everything over the **common denominator** $kx_i^{k-1}$: $x_i=\dfrac{x_i\cdot kx_i^{k-1}}{kx_i^{k-1}}$. |
| 8 | $=\dfrac{k\,x_i^k-x_i^k+R}{k\,x_i^{k-1}}$ | Since $x_i\cdot x_i^{k-1}=x_i^{k}$ (add exponents). |
| 9 | $=\dfrac{(k-1)\,x_i^k+R}{k\,x_i^{k-1}}$ | **Combine like terms**: $kx_i^k-x_i^k=(k-1)x_i^k$. |
| 10 | $=\dfrac1k\cdot\dfrac{(k-1)x_i^k+R}{x_i^{k-1}}$ | Pull the factor $\frac1k$ out of the denominator. |
| 11 | $=\dfrac1k\left[\dfrac{(k-1)x_i^k}{x_i^{k-1}}+\dfrac{R}{x_i^{k-1}}\right]$ | **Split the fraction** into two terms with the same denominator. |
| 12 | $=\dfrac1k\left[(k-1)x_i+\dfrac R{x_i^{k-1}}\right]$ | $\dfrac{x_i^k}{x_i^{k-1}}=x_i^{\,k-(k-1)}=x_i$ (subtract exponents). **(2 marks for correct derivation) Q.E.D.** |

**Flowchart of P3**
```mermaid
flowchart TD
    A["Recall NR: x(i+1) = xi − f(xi)/f′(xi)  [1 mark]"] --> B["Let x = k-th root of R"]
    B --> C["x^k = R"]
    C --> D["x^k − R = 0"]
    D --> E["Choose f(x) = x^k − R"]
    E --> F["f′(x) = k·x^(k−1)"]
    F --> G["Substitute: x(i+1) = xi − (xi^k − R)/(k·xi^(k−1))"]
    G --> H["Common denominator: [k·xi^k − xi^k + R] / (k·xi^(k−1))"]
    H --> I["Combine: [(k−1)·xi^k + R] / (k·xi^(k−1))"]
    I --> J["Factor out 1/k and split the fraction"]
    J --> K["Simplify xi^k / xi^(k−1) = xi"]
    K --> L["x(i+1) = (1/k)[(k−1)xi + R/xi^(k−1)]  ∎  [2 marks]"]
```

**Special cases (frequent follow-ups).**
- $k=2$: $x_{i+1}=\frac12\!\left(x_i+\dfrac R{x_i}\right)$ — the **Babylonian / Heron** square-root method (the "Think: square roots?" question on Lecture 3 slide 19). E.g. $\sqrt2$, $x_0=1.5$ → $1.416667\to1.414216\to1.414214$.
- $k=3$: $x_{i+1}=\frac13\!\left(2x_i+\dfrac R{x_i^2}\right)$.

---

<a id="p4"></a>
## P4 · Secant formula by replacing $f'$ in Newton–Raphson  [PROOF-CANDIDATE]

**Claim.** Replacing $f'(x_i)$ by the backward difference gives $x_{i+1}=x_i-\dfrac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$.

![Secant why](img/L4_s04.png)
*Lecture 4, slide 4.*

| Step | Line | Explanation |
|---|---|---|
| 1 | $x_{i+1}=x_i-\dfrac{f(x_i)}{f'(x_i)}$ | Start from NR (needs a derivative — costly). |
| 2 | $f'(x_i)\approx\dfrac{f(x_i)-f(x_{i-1})}{x_i-x_{i-1}}$ | The derivative is a limit of slopes of secants; we use the slope of the secant through the **last two points** (finite difference, the slope between the two points). |
| 3 | $x_{i+1}=x_i-\dfrac{f(x_i)}{\dfrac{f(x_i)-f(x_{i-1})}{x_i-x_{i-1}}}$ | Substitute step 2 into step 1. |
| 4 | $x_{i+1}=x_i-\dfrac{f(x_i)\,(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$ | Dividing by a fraction = multiplying by its reciprocal: $\dfrac{A}{B/C}=\dfrac{AC}{B}$. **Q.E.D.** |

```mermaid
flowchart TD
    A["NR: x(i+1) = xi − f(xi)/f′(xi)"] --> B["Problem: f′ is costly"]
    B --> C["Approximate f′(xi) ≈ [f(xi) − f(x(i−1))]/[xi − x(i−1)]"]
    C --> D["Substitute into NR"]
    D --> E["Invert the fraction in the denominator"]
    E --> F["x(i+1) = xi − f(xi)(xi − x(i−1)) / [f(xi) − f(x(i−1))]  ∎"]
```

---

<a id="p5"></a>
## P5 · Secant formula by similar triangles  [PROOF-CANDIDATE]

**Set-up (Lecture 4 slide 5).** Points on the axis: $x_{i+1}$ (= **E**, where the line crosses the axis), $x_{i-1}$ (= **D**), $x_i$ (= **A**). **B** $=(x_i,f(x_i))$, **C** $=(x_{i-1},f(x_{i-1}))$ lie on the curve; the secant line passes through C, B and E. Right triangles **ABE** and **DCE** share the angle at E and each has a right angle on the axis ⇒ they are **similar**.

![Secant geometry](img/L4_s05.png)
*Lecture 4, slide 5 — Figure 1: similar triangles ABE and DCE.*

| Step | Line | Explanation |
|---|---|---|
| 1 | $\dfrac{AB}{AE}=\dfrac{DC}{DE}$ | **Similar triangles** ⇒ ratios of corresponding sides are equal. |
| 2 | $AB=f(x_i),\ AE=x_i-x_{i+1},\ DC=f(x_{i-1}),\ DE=x_{i-1}-x_{i+1}$ | Read the lengths off the axes: vertical sides are function values; horizontal sides are differences of $x$'s. |
| 3 | $\dfrac{f(x_i)}{x_i-x_{i+1}}=\dfrac{f(x_{i-1})}{x_{i-1}-x_{i+1}}$ | Substitute step 2 into step 1. |
| 4 | $f(x_i)\,(x_{i-1}-x_{i+1})=f(x_{i-1})\,(x_i-x_{i+1})$ | **Cross-multiply.** |
| 5 | $f(x_i)x_{i-1}-f(x_i)x_{i+1}=f(x_{i-1})x_i-f(x_{i-1})x_{i+1}$ | Expand both sides. |
| 6 | $x_{i+1}\big[f(x_{i-1})-f(x_i)\big]=f(x_{i-1})x_i-f(x_i)x_{i-1}$ | Gather the $x_{i+1}$ terms on the left: add $f(x_{i-1})x_{i+1}$ to both sides and subtract $f(x_i)x_{i-1}$ from both sides, then factor out $x_{i+1}$. |
| 7 | $x_{i+1}=\dfrac{f(x_{i-1})x_i-f(x_i)x_{i-1}}{f(x_{i-1})-f(x_i)}$ | Divide by the bracket. |
| 8 | $x_i-\dfrac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}=\dfrac{x_i[f(x_i)-f(x_{i-1})]-f(x_i)x_i+f(x_i)x_{i-1}}{f(x_i)-f(x_{i-1})}=\dfrac{f(x_i)x_{i-1}-x_if(x_{i-1})}{f(x_i)-f(x_{i-1})}$ | **Verify the target form**: put the right side of the secant formula over one denominator; $x_if(x_i)$ cancels. Multiply top and bottom by $-1$ to see it equals step 7. **Q.E.D.** |

```mermaid
flowchart TD
    A["Two guesses x(i−1), xi; line through (x(i−1), f(x(i−1))) and (xi, f(xi)) meets axis at x(i+1)"] --> B["Triangles ABE and DCE are similar"]
    B --> C["AB/AE = DC/DE"]
    C --> D["f(xi)/(xi − x(i+1)) = f(x(i−1))/(x(i−1) − x(i+1))"]
    D --> E["Cross-multiply"]
    E --> F["Collect x(i+1) terms"]
    F --> G["x(i+1) = [f(x(i−1))·xi − f(xi)·x(i−1)] / [f(x(i−1)) − f(xi)]"]
    G --> H["Rewrite = xi − f(xi)(xi − x(i−1))/[f(xi) − f(x(i−1))]  ∎"]
```

---

<a id="p6"></a>
## P6 · False-position formula by similar triangles  [PROOF-CANDIDATE]

**Set-up (Lecture 4 slide 11).** The secant line passes through $(x_L,f(x_L))$ and $(x_U,f(x_U))$ and crosses the axis at $x_r$. Triangles $\triangle ABC\sim\triangle DAE$ (right angles on the axis; the angle at the crossing is shared/vertical). Equivalently: *the slope from $(x_L,f(x_L))$ to $(x_r,0)$ equals the slope from $(x_r,0)$ to $(x_U,f(x_U))$ because all three points lie on one straight line.*

![FP derivation](img/L4_s11.png)
*Lecture 4, slide 11 — Equations (4)–(7).*

| Step | Line | Explanation |
|---|---|---|
| 1 | $\dfrac{DE}{AE}=\dfrac{BC}{AC}$ | Similar triangles: corresponding sides have equal ratios. |
| 2 | $\dfrac{0-f(x_L)}{x_r-x_L}=\dfrac{0-f(x_U)}{x_r-x_U}\quad(4)$ | Insert lengths: vertical drop from the axis (0) to the function value, over the horizontal distance from $x_r$. Using signed differences keeps the signs right (same as "slope = rise/run" at both ends). |
| 3 | $\big(x_r-x_L\big)f(x_U)=\big(x_r-x_U\big)f(x_L)$ | Cross-multiply and cancel the common minus signs on both sides. |
| 4 | $x_rf(x_U)-x_Lf(x_U)=x_rf(x_L)-x_Uf(x_L)$ | Expand. |
| 5 | $x_Uf(x_L)-x_Lf(x_U)=x_r\{f(x_L)-f(x_U)\}$ | Collect the $x_r$ terms on the right and the others on the left: add $x_Uf(x_L)$ to both sides and subtract $x_rf(x_U)$. |
| 6 | $x_r=\dfrac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}\quad(5)$ | Divide by $f(x_L)-f(x_U)$ (nonzero because the signs are opposite). **Q.E.D.** |

```mermaid
flowchart TD
    A["Secant through (xL, f(xL)) and (xU, f(xU)); crosses x-axis at xr"] --> B["Similar triangles ⇒ equal slopes on both sides of xr"]
    B --> C["[0 − f(xL)]/(xr − xL) = [0 − f(xU)]/(xr − xU)    (4)"]
    C --> D["Cross-multiply: (xr − xL)·f(xU) = (xr − xU)·f(xL)"]
    D --> E["Expand: xr·f(xU) − xL·f(xU) = xr·f(xL) − xU·f(xL)"]
    E --> F["Group xr: xU·f(xL) − xL·f(xU) = xr·[f(xL) − f(xU)]"]
    F --> G["xr = [xU·f(xL) − xL·f(xU)] / [f(xL) − f(xU)]   (5)  ∎"]
```

---

<a id="p7"></a>
## P7 · Equivalent forms (6) and (7) — "resemblance to the secant method"  [PROOF-CANDIDATE]

**Claim.** $x_r=x_U-\dfrac{f(x_U)(x_L-x_U)}{f(x_L)-f(x_U)}$ (6) and $x_r=x_L-\dfrac{f(x_L)(x_U-x_L)}{f(x_U)-f(x_L)}$ (7) both equal (5).

| Step | Line | Explanation |
|---|---|---|
| 1 | Start from (6): $x_U-\dfrac{f(x_U)(x_L-x_U)}{f(x_L)-f(x_U)}$ | We show it simplifies to (5). |
| 2 | $=\dfrac{x_U[f(x_L)-f(x_U)]-f(x_U)(x_L-x_U)}{f(x_L)-f(x_U)}$ | Common denominator for $x_U$. |
| 3 | $=\dfrac{x_Uf(x_L)-x_Uf(x_U)-x_Lf(x_U)+x_Uf(x_U)}{f(x_L)-f(x_U)}$ | Expand the numerator. |
| 4 | $=\dfrac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}$ | $-x_Uf(x_U)+x_Uf(x_U)=0$. This **is** (5). |
| 5 | For (7): $x_L-\dfrac{f(x_L)(x_U-x_L)}{f(x_U)-f(x_L)}=\dfrac{x_L f(x_U)-x_Lf(x_L)-x_Uf(x_L)+x_Lf(x_L)}{f(x_U)-f(x_L)}=\dfrac{x_Lf(x_U)-x_Uf(x_L)}{f(x_U)-f(x_L)}$ | Same steps; $x_Lf(x_L)$ cancels. |
| 6 | Multiply top and bottom of step 5 by $-1$: $=\dfrac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}$ | Equal to (5). **Q.E.D.** |

**Why it matters:** compare (6)/(7) with $x_{i+1}=x_i-\dfrac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$: setting $x_i=x_U$, $x_{i-1}=x_L$ gives (6) exactly — **False Position = Secant + keep the bracket**.

```mermaid
flowchart TD
    A["Take form (6): xU − f(xU)(xL − xU)/[f(xL) − f(xU)]"] --> B["Common denominator"]
    B --> C["Expand numerator"]
    C --> D["Cancel −xU·f(xU) + xU·f(xU)"]
    D --> E["= (5)  ∎"]
    A2["Take form (7)"] --> B2["Same algebra; cancel xL·f(xL)"] --> C2["Multiply by −1/−1"] --> E
```

---

<a id="p8"></a>
## P8 · Why $|\epsilon_a|\le0.5\times10^{2-m}\%$ guarantees $m$ correct digits  ✳️ *(justification added — the slides state the rule without proof)*  **[EXAM-CRITICAL: Q2a]**

> The exam only requires you to **state** the relationship. The reasoning below is a standard justification so you understand where the $0.5$ and the "$2-m$" come from.

**Claim.** If a number is correct to $m$ significant digits then its relative error is at most $0.5\times10^{1-m}$, i.e. $0.5\times10^{2-m}\%$.

| Step | Line | Explanation |
|---|---|---|
| 1 | Write the value in scientific form $x=d_1.d_2d_3\cdots\times10^{n}$, $1\le d_1.d_2\ldots<10$ | Fixes the position of the first significant digit: $10^n\le \vert x\vert <10^{n+1}$. |
| 2 | The $m$-th significant digit sits in the place value $10^{\,n-m+1}$ | Digit 1 ↔ $10^n$, digit 2 ↔ $10^{n-1}$, …, digit $m$ ↔ $10^{n-m+1}$. |
| 3 | "Correct to $m$ digits" means the **absolute error** is at most half a unit in that place: $\;\vert E\vert \le0.5\times10^{\,n-m+1}$ | A correctly rounded $m$-digit number is wrong by at most half a unit of its last kept digit. |
| 4 | $\left\vert \dfrac{E}{x}\right\vert \le\dfrac{0.5\times10^{\,n-m+1}}{\vert x\vert }\le\dfrac{0.5\times10^{\,n-m+1}}{10^n}=0.5\times10^{\,1-m}$ | Divide by $\vert x\vert \ge10^n$ (makes the bound **larger**, so it is a safe worst case). |
| 5 | $0.5\times10^{1-m}\times100\%=0.5\times10^{\,2-m}\%$ | Convert fraction to percent: ×100 = ×$10^2$. |
| 6 | In an iteration we use $\vert \epsilon_a\vert $ as the stand-in for the unknown true relative error; hence $\vert \epsilon_a\vert \le0.5\times10^{2-m}\%$ ⇒ at least $m$ digits are trusted. | $\epsilon_a$ is all we can compute without the true value. **Q.E.D.** |
| 7 | Solve for $m$: $\dfrac{\vert \epsilon_a\vert }{0.5}\le10^{2-m}\Rightarrow\log_{10}\dfrac{\vert \epsilon_a\vert }{0.5}\le2-m\Rightarrow m\le2-\log_{10}\dfrac{\vert \epsilon_a\vert }{0.5}$ | Take $\log_{10}$ (increasing, so the inequality is preserved); take the **largest integer** $m$. |

```mermaid
flowchart TD
    A["x = d.ddd × 10^n  (10^n ≤ |x| < 10^(n+1))"] --> B["m-th digit has place value 10^(n−m+1)"]
    B --> C["m digits correct ⇒ |error| ≤ 0.5 × 10^(n−m+1)"]
    C --> D["Divide by |x| ≥ 10^n ⇒ relative error ≤ 0.5 × 10^(1−m)"]
    D --> E["× 100 ⇒ ≤ 0.5 × 10^(2−m) %"]
    E --> F["Use |εa| as the computable estimate"]
    F --> G["|εa| ≤ 0.5×10^(2−m)%  ⇒ at least m digits correct  ∎"]
    G --> H["Take log10 ⇒ m ≤ 2 − log10(|εa|/0.5); round DOWN"]
```

---

<a id="p9"></a>
## P9 · NR iteration for the reciprocal (division without division)  [PROOF-CANDIDATE]

**Claim.** To compute $c=\frac1a$, NR on $f(c)=a-\frac1c$ gives $c_{i+1}=c_i(2-ac_i)$.

![Division application](img/L3_s19.png)
*Lecture 3, slide 19.*

| Step | Line | Explanation |
|---|---|---|
| 1 | $f(c)=a-\dfrac1c=0\ \Rightarrow\ c=\dfrac1a$ | Choose $f$ so its root **is** $1/a$ (we want $1/a$ without having to divide). |
| 2 | $f'(c)=\dfrac1{c^2}$ | Derivative of $-c^{-1}$ is $+c^{-2}$. |
| 3 | $c_{i+1}=c_i-\dfrac{a-1/c_i}{1/c_i^{2}}$ | Insert into NR. |
| 4 | $=c_i-c_i^{2}\left(a-\dfrac1{c_i}\right)$ | Dividing by $1/c_i^2$ = multiplying by $c_i^2$. |
| 5 | $=c_i-ac_i^{2}+c_i$ | Distribute: $c_i^2\cdot\frac1{c_i}=c_i$, and the minus sign flips it to $+c_i$. |
| 6 | $=2c_i-ac_i^{2}=c_i(2-ac_i)$ | Combine and factor $c_i$. **Q.E.D.** (only ×, − : **no division**) |

```mermaid
flowchart TD
    A["Want 1/a without dividing"] --> B["f(c) = a − 1/c, root c = 1/a"]
    B --> C["f′(c) = 1/c²"]
    C --> D["NR: c(i+1) = ci − (a − 1/ci)/(1/ci²)"]
    D --> E["= ci − ci²(a − 1/ci)"]
    E --> F["= 2ci − a·ci²"]
    F --> G["c(i+1) = ci(2 − a·ci)  ∎  (multiplications only)"]
```

*Convergence note (from the formula, ✳️):* the error $1-ac_{i+1}=(1-ac_i)^2$, so it converges only if $|1-ac_0|<1$, i.e. $0<c_0<\frac2a$ — see Bank F11.

---

<a id="p10"></a>
## P10 · Why bisection always converges and halves the error  ✳️ *(argument added from the Theorem + algorithm)*

**Claim.** If $f$ is continuous and $f(x_l)f(x_u)<0$, bisection produces a nested sequence of brackets, each containing a root, with width $\dfrac{x_u-x_l}{2^n}$ after $n$ halvings.

| Step | Line | Explanation |
|---|---|---|
| 1 | $f$ continuous, $f(x_l)f(x_u)<0$ ⇒ a root exists in $[x_l,x_u]$ | The **Theorem** (a continuous function that changes sign must cross zero — Intermediate Value Theorem). |
| 2 | $x_m=\frac{x_l+x_u}2$; $f(x_l)f(x_m)<0$ or $>0$ or $=0$ | Three exhaustive cases from the algorithm. |
| 3 | Case $<0$: new interval $[x_l,x_m]$ has opposite signs at its ends ⇒ contains a root. Case $>0$: then $f(x_m)$ has the **same** sign as $f(x_l)$, hence the **opposite** sign to $f(x_u)$ ⇒ $[x_m,x_u]$ contains a root. Case $=0$: $x_m$ is a root. | In every case the retained half again satisfies the theorem's hypothesis. **So the bracket never loses the root.** |
| 4 | Each step keeps exactly half the interval: width$_n=\dfrac{x_u-x_l}{2^n}$ | $x_m$ is the midpoint ⇒ both halves have width $\frac12$ of the old. By induction width$_n=\text{width}_{n-1}/2$. |
| 5 | The root and $x_m$ lie in the same bracket ⇒ $\vert x_m-\text{root}\vert \le\dfrac{\text{width}_n}{2}$ at the end of each step | Worst case the root is at one end of the bracket and the midpoint is at the centre. |
| 6 | Width$_n\to0$ as $n\to\infty$ ⇒ the brackets shrink to a root ⇒ **convergence is guaranteed**. To reach width $\le\delta$: $\dfrac{x_u-x_l}{2^n}\le\delta\iff n\ge\log_2\dfrac{x_u-x_l}{\delta}$. **Q.E.D.** | Take $\log_2$. |

```mermaid
flowchart TD
    A["f continuous, f(xl)·f(xu) < 0"] --> B["Root exists in [xl, xu] (theorem / IVT)"]
    B --> C["Midpoint xm; test sign of f(xl)·f(xm)"]
    C --> D["Keep the half whose end-values have opposite signs"]
    D --> E["New bracket still satisfies the theorem ⇒ still contains a root"]
    E --> F["Width halves each iteration: (xu − xl)/2^n"]
    F --> G["Width → 0 ⇒ converges; n ≥ log2((xu − xl)/δ)  ∎"]
```

---

<a id="p11"></a>
## P11 · Truncation-error calculations  [PROOF-CANDIDATE: "show that the truncation error is…"]

### (a) Series truncation: $e^x$ with three terms
**Claim.** If $e^x\approx1+x+\frac{x^2}{2!}$ then truncation error $=\dfrac{x^3}{3!}+\dfrac{x^4}{4!}+\cdots$.

| Step | Line | Explanation |
|---|---|---|
| 1 | Truncation error $=$ Exact $-$ Approximate $=e^x-\left(1+x+\frac{x^2}{2!}\right)$ | Definition (same sign convention as true error). |
| 2 | $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}+\cdots$ | Maclaurin series (exact, infinite). |
| 3 | $=\left(1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots\right)-\left(1+x+\frac{x^2}{2!}\right)$ | Substitute step 2. |
| 4 | $=\dfrac{x^3}{3!}+\dfrac{x^4}{4!}+\cdots$ | The first three terms cancel; **what remains is exactly what was thrown away.** Q.E.D. |

### (b) Forward-difference truncation error for $f(x)=x^2$
**Claim.** $f'(x)\approx\frac{f(x+h)-f(x)}h$ has truncation error $-h$ (so $-0.2$ for $x=3$, $h=0.2$).

| Step | Line | Explanation |
|---|---|---|
| 1 | $\dfrac{(x+h)^2-x^2}{h}$ | Plug $f(x)=x^2$ into the approximation. |
| 2 | $=\dfrac{x^2+2xh+h^2-x^2}{h}$ | Expand $(x+h)^2$. |
| 3 | $=\dfrac{2xh+h^2}{h}=2x+h$ | Cancel $x^2$; divide by $h$. |
| 4 | Exact: $\lim_{h\to0}(2x+h)=2x$ | The limit definition (slide 29). |
| 5 | Truncation error $=2x-(2x+h)=-h$ | Exact − approximate. At $x=3,h=0.2$: $6-6.2=-0.2$ ✓. **Q.E.D.** |

```mermaid
flowchart TD
    A["Forward difference for f(x)=x²"] --> B["Expand (x+h)²"]
    B --> C["Simplify to 2x + h"]
    C --> D["Exact derivative = limit h→0 = 2x"]
    D --> E["Truncation error = exact − approx = −h  ∎"]
```

---


<a id="partD"></a>
# PART D — MATH PROBLEM BANKS (one bank per formula)

> Every bank has **5–6 problems in different styles**: 🔧 *plug-in*, 📖 *word problem*, 🧠 *conceptual*, ❓ *find-the-unknown*, ⚖️ *comparison*. Every problem has numbered steps and a labelled **FINAL ANSWER**. All numbers were checked by computer. Keep 4–6 significant figures in intermediate steps.

| Bank | Formula | Bank | Formula |
|---|---|---|---|
| [F1](#f1) | $E_t=\text{True}-\text{Approx}$ | [F8](#f8) | Secant |
| [F2](#f2) | $\epsilon_t=E_t/\text{True}$ | [F9](#f9) | False Position |
| [F3](#f3) | $E_a=\text{Present}-\text{Previous}$ | [F10](#f10) | NR $k$-th root |
| [F4](#f4) | $\lvert\epsilon_a\rvert=\left\lvert\frac{\text{Cur}-\text{Prev}}{\text{Cur}}\right\rvert\times100$ | [F11](#f11) | NR reciprocal |
| [F5](#f5) | $\lvert\epsilon_a\rvert\le0.5\times10^{2-m}\%$ | [F12](#f12) | Finite-difference truncation |
| [F6](#f6) | Bisection | [F13](#f13) | Rectangles / series / round-off |
| [F7](#f7) | Newton–Raphson | | |

---

<a id="f1"></a>
## F1 · True error $E_t=\text{True value}-\text{Approximate value}$

**F1.1 🔧 Plug-in.** $f(x)=x^2$; approximate $f'(3)$ by $\frac{f(3.2)-f(3)}{0.2}$. Find $E_t$.
1. Approx: $\frac{3.2^2-3^2}{0.2}=\frac{10.24-9}{0.2}=6.2$.
2. True: $f'(x)=2x\Rightarrow f'(3)=6$.
3. $E_t=6-6.2$.
**FINAL ANSWER: $E_t=-0.2$.**

**F1.2 📖 Word.** A bridge is truly 250 m long; a laser rangefinder reports 248.5 m. Find the true error.
1. True value $=250$, approximate $=248.5$.
2. $E_t=250-248.5=1.5$.
3. Positive ⇒ the estimate is **too low**.
**FINAL ANSWER: $E_t=+1.5$ m.**

**F1.3 🧠 Conceptual.** The slide example gave $E_t=-0.749$. Does the minus sign mean "bad"? What does it tell you?
1. $E_t=T-A<0\Rightarrow A>T$.
2. So the approximation **overestimated** ($10.263>9.5140$).
3. The sign gives **direction**; the **size relative to the true value** (not the sign) decides if it's bad.
**FINAL ANSWER: negative $E_t$ ⇒ over-estimate; sign ≠ quality.**

**F1.4 ❓ Find the unknown.** $E_t=0.35$ and the approximation is $12.40$. Find the true value.
1. $E_t=T-A\Rightarrow T=E_t+A$.
2. $T=0.35+12.40=12.75$.
**FINAL ANSWER: True value $=12.75$.**

**F1.5 ⚖️ Comparison.** Which approximation to $\pi=3.14159265$ is better: $\frac{22}{7}$ or $3.14$?
1. $\frac{22}7=3.142857$: $E_t=3.141593-3.142857=-0.001264$.
2. $3.14$: $E_t=3.141593-3.140000=+0.001593$.
3. Compare magnitudes: $0.001264<0.001593$.
**FINAL ANSWER: $\frac{22}7$ is better ($|E_t|=0.001264$ vs $0.001593$).**

**F1.6 🔧 Series.** $e^{0.5}=1.648721$ (true). Three-term Maclaurin approx? Find $E_t$.
1. $1+0.5+\frac{0.5^2}{2}=1+0.5+0.125=1.625$.
2. $E_t=1.648721-1.625=0.023721$.
**FINAL ANSWER: $E_t=0.0237$ (approx. too low, because the dropped terms are positive).**

---

<a id="f2"></a>
## F2 · Relative true error $\epsilon_t=\dfrac{E_t}{\text{True value}}$

**F2.1 🔧 Plug-in (slide).** $E_t=-0.749$, true $=9.5140$.
1. $\epsilon_t=\frac{-0.749}{9.5140}=-0.078726$.
2. ×100: $-7.8726\%$; absolute: $7.8726\%$.
**FINAL ANSWER: $\epsilon_t=-0.078726=-7.8726\%$.**

**F2.2 📖 Word.** Bridge example (true 250 m, error 1.5 m).
1. $\epsilon_t=\frac{1.5}{250}=0.006$.
2. $0.006\times100=0.6\%$.
**FINAL ANSWER: $\epsilon_t=0.6\%$.**

**F2.3 🧠 Scale invariance.** Two measurements both have $E_t=0.5$; the true values are 10 and 1000. Compare.
1. First: $\epsilon_t=0.5/10=0.05=5\%$.
2. Second: $\epsilon_t=0.5/1000=0.0005=0.05\%$.
3. Same raw error, **100× different quality**.
**FINAL ANSWER: $5\%$ (poor) vs $0.05\%$ (excellent) — relative error reveals quality.**

**F2.4 ❓ Find the unknown.** $\epsilon_t=-2\%$ and the approximation is $5.1$. Find the true value.
1. $\epsilon_t=\frac{T-A}{T}=-0.02$.
2. $T-5.1=-0.02T\Rightarrow1.02T=5.1$.
3. $T=5.1/1.02=5$.
**FINAL ANSWER: True value $=5.0$.**

**F2.5 ⚖️ Comparison.** Relative true error of $22/7$ and $3.14$ for $\pi$.
1. $22/7$: $\epsilon_t=\frac{-0.0012645}{3.14159}=-0.00040250=-0.04025\%$.
2. $3.14$: $\epsilon_t=\frac{0.0015927}{3.14159}=0.00050696=0.05070\%$.
**FINAL ANSWER: $|\epsilon_t|=0.0403\%$ vs $0.0507\%$; $22/7$ wins.**

**F2.6 🧠 Scaled function (slide 8–10).** For $f(x)=7\times10^{-6}e^{0.5x}$, $E_t=-0.749\times10^{-6}$ for $f'(2)$ with $h=0.3$. Find $\epsilon_t$.
1. True $f'(2)=3.5\times10^{-6}e^{1}=9.5140\times10^{-6}$.
2. $\epsilon_t=\frac{-0.749\times10^{-6}}{9.5140\times10^{-6}}=-0.078726$.
**FINAL ANSWER: $-7.8726\%$ — identical to the unscaled problem.**

---

<a id="f3"></a>
## F3 · Approximate error $E_a=\text{Present}-\text{Previous}$

**F3.1 🔧 Plug-in (slide 13).** $f'(2)=10.263$ ($h=0.3$) then $9.8800$ ($h=0.15$).
1. Present $=9.8800$; previous $=10.263$.
2. $E_a=9.8800-10.263=-0.383$.
**FINAL ANSWER: $E_a=-0.38300$.**

**F3.2 🔧 Derivative of $x^2$.** $f'(3)$ with $h=0.2$ gives 6.2; with $h=0.1$ gives $\frac{3.1^2-9}{0.1}=6.1$. Find $E_a$.
1. Previous $=6.2$, present $=6.1$.
2. $E_a=6.1-6.2=-0.1$.
**FINAL ANSWER: $E_a=-0.1$.**

**F3.3 📖 Word (iteration sequence).** Newton's method for $\sqrt2$ gives $1.5,\ 1.416667,\ 1.414216$. Find $E_a$ at the end of iterations 2 and 3.
1. It. 2: $1.416667-1.5=-0.083333$.
2. It. 3: $1.414216-1.416667=-0.002451$.
**FINAL ANSWER: $E_a=-0.083333$ and $-0.002451$ (shrinking ⇒ converging).**

**F3.4 🧠 Conceptual.** Why can $E_a$ be computed in real problems but $E_t$ usually cannot?
1. $E_t$ needs the exact answer, which we don't have (that's why we compute).
2. $E_a$ needs only two successive iterates, both of which we have.
**FINAL ANSWER: $E_a$ is computable from the iterates alone.**

**F3.5 ❓ Find the unknown.** $E_a=-0.02$ and the present approximation is $3.14$. Find the previous one.
1. $E_a=P-Q\Rightarrow Q=P-E_a$.
2. $Q=3.14-(-0.02)=3.16$.
**FINAL ANSWER: previous approximation $=3.16$.**

**F3.6 ⚖️ Series terms.** $e^{1.2}$ with 4 terms $=3.208$, with 5 terms $=3.2944$. Then 5 → 6 terms ($3.315136$). Compare $E_a$.
1. 4→5: $E_a=3.2944-3.208=0.0864$.
2. 5→6: $E_a=3.315136-3.2944=0.020736$.
3. Ratio $\approx0.24$: each extra term cuts the change by about 4×.
**FINAL ANSWER: $0.0864$ then $0.020736$.**

---

<a id="f4"></a>
## F4 · Relative approximate error $|\epsilon_a|=\left|\dfrac{\text{Current}-\text{Previous}}{\text{Current}}\right|\times100\%$

**F4.1 🔧 Plug-in (slide 16).** $E_a=-0.38300$, present $=9.8800$.
1. $\epsilon_a=\frac{-0.38300}{9.8800}=-0.038765$.
2. $|\epsilon_a|=0.038765\times100=3.8765\%$.
**FINAL ANSWER: $|\epsilon_a|=3.8765\%$.**

**F4.2 🔧 Derivative of $x^2$.** $6.2\to6.1$.
1. $E_a=-0.1$; present $=6.1$.
2. $|\epsilon_a|=\left|\frac{-0.1}{6.1}\right|\times100=1.639\%$.
**FINAL ANSWER: $1.639\%$.**

**F4.3 📖 Word (iterations).** NR for $\sqrt2$: $1.5\to1.416667\to1.414216$. Find $|\epsilon_a|$ at the end of iterations 2 and 3.
1. It. 2: $\left|\frac{1.416667-1.5}{1.416667}\right|\times100=\frac{0.083333}{1.416667}\times100=5.882\%$.
2. It. 3: $\left|\frac{1.414216-1.416667}{1.414216}\right|\times100=\frac{0.002451}{1.414216}\times100=0.1733\%$.
**FINAL ANSWER: $5.882\%$ and $0.1733\%$.**

**F4.4 🧠 Scale.** Two runs both have $E_a=0.001$, but present values $0.01$ and $100$. Compare.
1. Run 1: $\frac{0.001}{0.01}\times100=10\%$ — poor.
2. Run 2: $\frac{0.001}{100}\times100=0.001\%$ — excellent.
**FINAL ANSWER: $10\%$ vs $0.001\%$; the denominator (present approximation) provides the scale.**

**F4.5 ❓ Find the unknown.** $|\epsilon_a|=2\%$ and the current estimate is $50$. What could the previous estimate be?
1. $\left|\frac{50-Q}{50}\right|=0.02\Rightarrow|50-Q|=1$.
2. $Q=49$ or $Q=51$.
**FINAL ANSWER: previous estimate $=49$ or $51$.**

**F4.6 ⚖️ Stopping criterion.** For $e^{1.2}$, with $\epsilon_s=1\%$, how many Maclaurin terms are needed? ($|\epsilon_a|$ for $n=2..6$: $54.546,\ 24.658,\ 8.9776,\ 2.6226,\ 0.62550$).
1. $|\epsilon_a|\le1\%$ is first true at $n=6$ ($0.6255\%$).
2. At $n=5$: $2.6226>1$ ⇒ not yet.
**FINAL ANSWER: 6 terms.**

---

<a id="f5"></a>
## F5 · Significant digits: $|\epsilon_a|\le0.5\times10^{2-m}\%\iff m\le2-\log_{10}\frac{|\epsilon_a|}{0.5}$

**F5.1 🔧 Plug-in.** $|\epsilon_a|=0.1721\%$ (bisection example). Find $m$.
1. $0.1721\le0.5\times10^{2-m}$.
2. $0.3442\le10^{2-m}$.
3. $\log_{10}0.3442=-0.4632\le2-m$.
4. $m\le2.4632$ ⇒ largest integer is 2.
**FINAL ANSWER: $m=2$.**

**F5.2 🔧 Plug-in.** $|\epsilon_a|=0.03\%$.
1. $m\le2-\log_{10}(0.03/0.5)=2-\log_{10}(0.06)$.
2. $\log_{10}0.06=-1.2218\Rightarrow m\le3.2218$.
**FINAL ANSWER: $m=3$.**

**F5.3 📖 Word.** A manager needs the root correct to **4 significant digits**. What tolerance $\epsilon_s$ should the program use?
1. $\epsilon_s=0.5\times10^{2-m}\%$ with $m=4$.
2. $=0.5\times10^{-2}\%=0.005\%$.
**FINAL ANSWER: $\epsilon_s=0.005\%$.**

**F5.4 🧠 Conceptual.** Iterate A has $|\epsilon_a|=4.9\%$; iterate B has $5.1\%$. Compare $m$.
1. A: $m\le2-\log_{10}(9.8)=2-0.9912=1.0088\Rightarrow m=1$.
2. B: $m\le2-\log_{10}(10.2)=0.9914\Rightarrow m=0$.
3. The 5% line is the boundary between 0 and 1 correct digit.
**FINAL ANSWER: $m_A=1,\ m_B=0$.**

**F5.5 ❓ Find the unknown.** What is the largest $|\epsilon_a|$ that still guarantees $m=3$?
1. $|\epsilon_a|\le0.5\times10^{2-3}=0.5\times10^{-1}$.
**FINAL ANSWER: $0.05\%$.**

**F5.6 ⚖️ Comparison (NR example).** $|\epsilon_a|=9.46\%,\ 0.960\%,\ 0.00921\%$ at iterations 1–3. Find $m$ for each.
1. $9.46$: $m\le2-\log_{10}18.92=0.723\Rightarrow0$.
2. $0.960$: $m\le2-\log_{10}1.92=1.717\Rightarrow1$.
3. $0.00921$: $m\le2-\log_{10}0.01842=3.735\Rightarrow3$.
**FINAL ANSWER: $m=0,\,1,\,3$ — digits grow ~×2 per NR step (quadratic convergence).**

**F5.7 🔧 Counting rules (Quiz 1 Q2b style).** Minimum significant digits of: (a) 0.00450 (b) 1200 (c) 1200. (d) $3.0\times10^5$ (e) 100.0 (f) 0.0100.
1. (a) leading zeros out, "450" with trailing 0 after a decimal point counts ⇒ **3**.
2. (b) integer, trailing zeros ambiguous ⇒ minimum **2**.
3. (c) the decimal point makes the zeros count ⇒ **4**.
4. (d) all digits of the coefficient ⇒ **2**.
5. (e) 1, 0, 0 (between/after) and 0 after the point ⇒ **4**.
6. (f) leading zeros out; "100" (zeros after the 1, with decimal point) ⇒ **3**.
**FINAL ANSWER: 3, 2, 4, 2, 4, 3.**

---

<a id="f6"></a>
## F6 · Bisection: $x_m=\dfrac{x_l+x_u}2$; keep the half with $f(x_l)f(x_m)<0$

**F6.1 🔧 Plug-in.** $f(x)=x^2-10$, bracket $[3,4]$, four iterations (true root $\sqrt{10}=3.16228$).
1. Check: $f(3)=-1$, $f(4)=6$, product $<0$ ✓.
2. It.1: $x_m=3.5$, $f=2.25$; $f(x_l)f(x_m)=(-1)(2.25)<0$ ⇒ $x_u=3.5$.
3. It.2: $x_m=3.25$, $f=0.5625$; $<0$ ⇒ $x_u=3.25$; $|\epsilon_a|=\frac{|3.25-3.5|}{3.25}\times100=7.692\%$.
4. It.3: $x_m=3.125$, $f=-0.2344$; $(-1)(-0.2344)>0$ ⇒ $x_l=3.125$; $|\epsilon_a|=\frac{0.125}{3.125}\times100=4.000\%$.
5. It.4: $x_m=\frac{3.125+3.25}2=3.1875$; $|\epsilon_a|=\frac{0.0625}{3.1875}\times100=1.961\%$.
6. $m$ at It.4: $m\le2-\log_{10}3.922=1.41\Rightarrow1$.
**FINAL ANSWER: $x_m=3.5,\ 3.25,\ 3.125,\ 3.1875$; $|\epsilon_a|=—,\ 7.692,\ 4.000,\ 1.961\%$; $m=1$ at the end.**

**F6.2 📖 Word.** *"A number equals its own cosine."* Solve $\cos x=x$ on $[0,1]$ (radians), five iterations.
1. $f(x)=\cos x-x$: $f(0)=1$, $f(1)=-0.4597$ ⇒ bracket valid.
2. It.1: $x_m=0.5$, $f=0.37758>0$, same sign as $f(0)$ ⇒ $x_l=0.5$.
3. It.2: $x_m=0.75$, $f=-0.01831<0$ ⇒ $x_u=0.75$; $|\epsilon_a|=\frac{0.25}{0.75}\times100=33.33\%$.
4. It.3: $x_m=0.625$, $f=0.18596>0$ ⇒ $x_l=0.625$; $|\epsilon_a|=\frac{0.125}{0.625}\times100=20.00\%$.
5. It.4: $x_m=0.6875$, $f=0.08533>0$ ⇒ $x_l=0.6875$; $|\epsilon_a|=\frac{0.0625}{0.6875}\times100=9.091\%$.
6. It.5: $x_m=0.71875$, $|\epsilon_a|=\frac{0.03125}{0.71875}\times100=4.348\%$ ⇒ $m=1$ (since $\le5\%$).
**FINAL ANSWER: $x\approx0.71875$ after 5 iterations, $|\epsilon_a|=4.348\%$, $m=1$ (true root $0.73909$).**

**F6.3 🧠 Conceptual — is a valid bracket available?** (a) $f=x^2-4$ on $[-3,3]$; (b) $f=1/x$ on $[-2,3]$; (c) $f=x^2$ on $[-1,1]$.
1. (a) $f(-3)f(3)=5\cdot5>0$ ⇒ test **fails**, yet two roots ($\pm2$) exist (Fig. 2 situation: an even number of roots).
2. (b) $f(-2)f(3)=(-0.5)(0.333)<0$ ⇒ test **passes** but $f$ is **discontinuous** at 0: no root (the "root" found is the singularity).
3. (c) $f\ge0$ everywhere ⇒ never changes sign; root $x=0$ cannot be bracketed.
**FINAL ANSWER: (a) fails the test though roots exist; (b) passes falsely; (c) cannot be bracketed.**

**F6.4 ❓ Find the unknown (iteration count ✳️).** Starting width 3, how many bisections are needed so the bracket is $\le0.001$? What's the width after 5?
1. Width$_n=3/2^n$.
2. $3/2^n\le0.001\Rightarrow2^n\ge3000\Rightarrow n\ge\log_2 3000=11.55$.
3. Round **up** ⇒ $n=12$. Width after 5 $=3/32=0.09375$.
**FINAL ANSWER: $n=12$ iterations; width after 5 iterations $=0.09375$.**

**F6.5 ⚖️ Comparison with False Position.** $f(x)=x^3-x-1$ on $[-1,2]$ (root $1.3247$). Bisection, 4 iterations.
1. $f(-1)=-1$, $f(2)=5$ ✓.
2. It.1: $x_m=0.5$, $f=-1.375$; same sign as $f(x_l)$ ⇒ $x_l=0.5$.
3. It.2: $x_m=1.25$, $f=-0.2969$ ⇒ $x_l=1.25$; $|\epsilon_a|=\frac{0.75}{1.25}\times100=60\%$.
4. It.3: $x_m=1.625$, $f=1.666>0$ ⇒ $x_u=1.625$; $|\epsilon_a|=\frac{0.375}{1.625}\times100=23.08\%$.
5. It.4: $x_m=1.4375$; $|\epsilon_a|=\frac{0.1875}{1.4375}\times100=13.04\%$.
6. Compare with False Position (Quiz 1 Q4 table): $x_r=-0.5,\,-0.2222,\,0.0805,\,0.4215$.
**FINAL ANSWER:** after 4 iterations Bisection is at $1.4375$ (error ≈ 0.11) while False Position is at $0.42$ (error ≈ 0.9), so **Bisection wins** on this strongly curved function.

---

<a id="f7"></a>
## F7 · Newton–Raphson: $x_{i+1}=x_i-\dfrac{f(x_i)}{f'(x_i)}$

**F7.1 🔧 Plug-in.** $f(x)=x^2-2$, $x_0=1$. Three iterations with $|\epsilon_a|$ and $m$.
1. $f'(x)=2x$.
2. $x_1=1-\frac{1-2}{2}=1.5$; $|\epsilon_a|=\frac{0.5}{1.5}\times100=33.33\%$; $m=0$.
3. $x_2=1.5-\frac{0.25}{3}=1.416667$; $|\epsilon_a|=\frac{0.083333}{1.416667}\times100=5.882\%$; $m=0$.
4. $x_3=1.416667-\frac{0.006944}{2.833333}=1.414216$; $|\epsilon_a|=0.1733\%$; $m\le2-\log_{10}0.3466=2.46\Rightarrow2$.
**FINAL ANSWER: $x_3=1.414216$, $|\epsilon_a|=0.1733\%$, $m=2$.**

**F7.2 📖 Word.** A cube-shaped tank must hold exactly 10 m³. Find its side $s$: $s^3=10$, start $s_0=2$. Three iterations.
1. $f=s^3-10$, $f'=3s^2$.
2. $s_1=2-\frac{8-10}{12}=2.166667$; $|\epsilon_a|=\frac{0.166667}{2.166667}\times100=7.692\%$; $m=0$.
3. $s_2=2.166667-\frac{0.171296}{14.083333}=2.154504$; $|\epsilon_a|=0.5645\%$; $m\le1.947\Rightarrow1$.
4. $s_3=2.154435$; $|\epsilon_a|=0.003199\%$; $m\le4.19\Rightarrow4$.
**FINAL ANSWER: $s\approx2.15443$ m ($m=4$ after 3 iterations).**

**F7.3 🧠 Conceptual — when NR fails.** Apply NR to $\arctan x$ (root $x=0$) from $x_0=2$.
1. $f'(x)=\frac1{1+x^2}$ so $x_{i+1}=x_i-(1+x_i^2)\arctan x_i$.
2. $x_1=2-5(1.10715)=-3.5357$.
3. $x_2=-3.5357-(13.50)(-1.2958)=+13.95$; $x_3\approx-279$.
4. The magnitude keeps growing: **divergence** (the guess is on the flat part of the S-curve near its inflection region).
**FINAL ANSWER: NR diverges ($2\to-3.54\to13.95\to-279$). From $x_0=1$ it converges (✳️ guesses with $|x_0|\lesssim1.39$ converge).**

**F7.4 ❓ Find the unknown.** For $f(x)=x^2-c$ starting at $x_0=3$, one NR step gives $x_1=2.5$. Find $c$.
1. $x_1=3-\frac{9-c}{6}=2.5$.
2. $\frac{9-c}6=0.5\Rightarrow9-c=3$.
**FINAL ANSWER: $c=6$.**

**F7.5 ⚖️ NR vs Bisection on the same problem ($x^3=20$).**
1. NR from $x_0=3$: $|\epsilon_a|=9.46\%,\ 0.960\%,\ 0.00921\%$ after iterations 1–3 ($m=3$).
2. Bisection from $[1,4]$: $|\epsilon_a|=—,\ 23.1\%,\ 13.0\%$ after iterations 1–3 ($m=0$).
**FINAL ANSWER: NR is ~1400× more accurate (by $|\epsilon_a|$) after 3 iterations — but needs $f'$ and has no guarantee.**

**F7.6 🧠 Division by zero / linear function.** (a) $f=x^3-0.03x^2+2.4\times10^{-6}$, $x_0=0.02$. (b) $f=2x-6$, $x_0=10$.
1. (a) $f'=3x^2-0.06x=3(0.0004)-0.06(0.02)=0.0012-0.0012=0$ ⇒ **division by zero**.
2. (b) $f'=2$; $x_1=10-\frac{14}2=3$ ⇒ exact in **one** step (linear functions have no Taylor remainder).
**FINAL ANSWER: (a) fails — $f'(x_0)=0$; (b) converges to 3 in one iteration.**

---

<a id="f8"></a>
## F8 · Secant: $x_{i+1}=x_i-\dfrac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$

**F8.1 🔧 Plug-in.** $f=x^2-2$, $x_{-1}=1$, $x_0=2$. Four iterations.
1. $f(1)=-1,\ f(2)=2$.
2. $x_1=2-\frac{2(2-1)}{2-(-1)}=2-\frac23=1.33333$; $|\epsilon_a|=\frac{0.66667}{1.33333}\times100=50\%$; $m=0$.
3. $f(1.33333)=-0.22222$; now $x_i=1.33333$ and $x_{i-1}=2$. $x_2=1.33333-\frac{(-0.22222)(1.33333-2)}{-0.22222-2}=1.33333-\frac{0.148148}{-2.22222}=1.33333+0.066667=1.40000$; $|\epsilon_a|=4.762\%$; $m=1$.
4. $x_3=1.41463$, $|\epsilon_a|=1.034\%$, $m=1$.
5. $x_4=1.41421$, $|\epsilon_a|=0.0299\%$, $m=3$.
**FINAL ANSWER: $x_4=1.41421$, $|\epsilon_a|=0.0299\%$, $m=3$.**

**F8.2 📖 Word (float ball, Kaw).** Depth $x$ satisfies $x^3-0.165x^2+3.993\times10^{-4}=0$; guesses $x_{-1}=0.02$, $x_0=0.05$. Do one iteration.
1. $f(0.02)=8\times10^{-6}-6.6\times10^{-5}+3.993\times10^{-4}=3.413\times10^{-4}$.
2. $f(0.05)=1.25\times10^{-4}-4.125\times10^{-4}+3.993\times10^{-4}=1.118\times10^{-4}$.
3. $x_1=0.05-\frac{(1.118\times10^{-4})(0.05-0.02)}{1.118\times10^{-4}-3.413\times10^{-4}}=0.05+\frac{3.354\times10^{-6}}{2.295\times10^{-4}}=0.05+0.014614$.
4. $x_1=0.064614$; $|\epsilon_a|=\frac{0.014614}{0.064614}\times100=22.62\%$; $m=0$.
**FINAL ANSWER: $x_1=0.06461$ m, $|\epsilon_a|=22.62\%$, $m=0$ (next iterations: $0.06241$ with $3.525\%$, $m=1$; $0.06238$ with $0.0595\%$, $m=2$).**

**F8.3 🧠 Conceptual (mini-quiz).** For $\sin x=0$ which pair is **inappropriate** for the secant method: (A) $\frac\pi4,\frac\pi2$ (B) $\frac\pi4,\frac{3\pi}4$ (C) $-\frac\pi2,\frac\pi2$ (D) $\frac\pi3,\frac\pi2$?
1. Danger sign: $f(x_i)=f(x_{i-1})$ ⇒ zero denominator.
2. (A) $0.7071,1$ differ. (B) $\sin\frac\pi4=0.7071=\sin\frac{3\pi}4$ **equal**. (C) $-1,1$ differ. (D) $0.866,1$ differ.
**FINAL ANSWER: (B).**

**F8.4 ❓ Find the unknown.** One secant step has $x_{i-1}=2$, $x_i=3$, $f(x_i)=4$, and gives $x_{i+1}=2.2$. Find $f(x_{i-1})$.
1. $x_i-x_{i+1}=\frac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$ ⇒ $0.8=\frac{4(1)}{4-f_{i-1}}$.
2. $4-f_{i-1}=\frac4{0.8}=5$.
3. $f_{i-1}=-1$.
**FINAL ANSWER: $f(x_{i-1})=-1$.**

**F8.5 ⚖️ Secant vs Newton on $x^2-2$.**
1. NR from $x_0=2$: $1.5,\ 1.416667,\ 1.414216$ ⇒ true errors $0.0858,\ 0.00245,\ 2.1\times10^{-6}$ after 1, 2, 3 steps.
2. Secant from $(1,2)$: $1.3333,\ 1.4000,\ 1.41463,\ 1.41421$ ⇒ errors $0.0809,\ 0.0142,\ 4.2\times10^{-4}, 2\times10^{-6}$ after 1–4 steps.
3. NR reaches $\sim10^{-6}$ in 3 steps, Secant needs 4.
**FINAL ANSWER: Newton is faster per iteration, but each Secant step needs no derivative.**

**F8.6 🧠 When does the secant formula break?** Take $f=x^2-4$ with $x_{-1}=-1$, $x_0=1$.
1. $f(-1)=-3$, $f(1)=-3$.
2. Denominator $f(x_0)-f(x_{-1})=0$.
**FINAL ANSWER: Division by zero — the secant line is horizontal and never meets the axis.**

---

<a id="f9"></a>
## F9 · False Position: $x_r=\dfrac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}$

**F9.1 🔧 Plug-in.** $f=x^2-2$ on $[1,2]$, four iterations.
1. $f(1)=-1,\ f(2)=2$ ⇒ $x_r=\frac{2(-1)-1(2)}{-1-2}=\frac{-4}{-3}=1.33333$; $f=-0.2222$; $f(x_L)f(x_r)>0$ ⇒ $x_L=1.33333$.
2. $x_r=\frac{2(-0.22222)-1.33333(2)}{-0.22222-2}=\frac{-3.11111}{-2.22222}=1.4$; $|\epsilon_a|=\frac{0.06667}{1.4}\times100=4.762\%$; $m=1$.
3. $x_r=1.41176$; $|\epsilon_a|=0.833\%$; $m=1$.
4. $x_r=1.41379$; $|\epsilon_a|=0.1435\%$; $m=2$ ($m\le2.54$).
**FINAL ANSWER: $x_r=1.33333,\ 1.40000,\ 1.41176,\ 1.41379$; $m=2$ at iteration 4. Note $x_U=2$ never moves (stagnant end-point).**

**F9.2 📖 Word (float ball).** $x^3-0.165x^2+3.993\times10^{-4}=0$, $[0,0.11]$, three iterations.
1. $f(0)=3.993\times10^{-4}$, $f(0.11)=-2.662\times10^{-4}$ ⇒ valid.
2. It.1: $x_r=\frac{0.11(3.993\times10^{-4})-0}{3.993\times10^{-4}+2.662\times10^{-4}}=0.0660$; $f=-3.1944\times10^{-5}$; $f(x_L)f(x_r)<0$ ⇒ $x_U=0.0660$.
3. It.2: $x_r=0.0611$; $|\epsilon_a|=\frac{0.0049}{0.0611}\times100\approx8\%$; $m=0$; $f=1.132\times10^{-5}>0$ ⇒ $x_L=0.0611$.
4. It.3: $x_r=0.0624$; $|\epsilon_a|=\frac{0.0013}{0.0624}\times100=2.05\%$; $m\le2-\log_{10}4.1=1.387\Rightarrow1$.
**FINAL ANSWER: $x\approx0.0624$ m, $|\epsilon_a|=2.05\%$, $m=1$.**

**F9.3 🧠 Conceptual — the stagnant end-point.** For $f=x^3-20$ on $[1,4]$, what happens to $x_U$?
1. $f(1)=-19,\ f(4)=44$. $x_r=\frac{4(-19)-1(44)}{-19-44}=1.9048$; $f=-13.09<0$ ⇒ $x_L=1.9048$.
2. $x_r=2.3852$ ($f=-6.43<0$) ⇒ $x_L=2.3852$; $|\epsilon_a|=20.14\%$.
3. $x_r=2.5911$ ($f=-2.60<0$); $|\epsilon_a|=7.95\%$.
4. $f$ is **convex** here, so every $x_r$ lies left of the root: $x_L$ keeps moving, **$x_U=4$ stays forever**.
**FINAL ANSWER: $x_U$ is stuck at 4; convergence from one side only (slow for strongly curved $f$).**

**F9.4 ❓ Find the unknown.** $x_L=1$, $x_U=3$, $f(x_L)=-2$, $x_r=2$. Find $f(x_U)$.
1. $2=\frac{3(-2)-1\cdot f_U}{-2-f_U}$.
2. $2(-2-f_U)=-6-f_U\Rightarrow-4-2f_U=-6-f_U$.
3. $f_U=2$.
4. Check: $\frac{-6-2}{-2-2}=2$ ✓.
**FINAL ANSWER: $f(x_U)=2$.**

**F9.5 ⚖️ The three equivalent forms.** $f=x^2-2$, $x_L=1$, $x_U=2$.
1. (5): $\frac{2(-1)-1(2)}{-1-2}=1.3333$.
2. (6): $2-\frac{2(1-2)}{-1-2}=2-\frac{-2}{-3}=2-0.6667=1.3333$.
3. (7): $1-\frac{(-1)(2-1)}{2-(-1)}=1+\frac13=1.3333$.
**FINAL ANSWER: all three give $1.3333$ ✓ (see Proof P7).**

**F9.6 🔧 Different bracket.** $f=x^3-x-1$ on $[1,2]$ (true root $1.32472$), four iterations.
1. $f(1)=-1$, $f(2)=5$ ⇒ $x_r=\frac{2(-1)-1(5)}{-6}=1.16667$; $f=-0.5787$ ⇒ $x_L=1.16667$.
2. $x_r=1.25311$; $|\epsilon_a|=6.899\%$; $m=0$.
3. $x_r=1.29344$; $|\epsilon_a|=3.118\%$; $m=1$.
4. $x_r=1.31128$; $|\epsilon_a|=1.361\%$; $m=1$.
**FINAL ANSWER: $x_r=1.16667,\ 1.25311,\ 1.29344,\ 1.31128$ with $|\epsilon_a|=—,\ 6.899,\ 3.118,\ 1.361\%$ (here $x_U=2$ again never moves).**

> ✅ **Quiz 1 Q4 itself** is solved in [Appendix A](#appA).

---

<a id="f10"></a>
## F10 · NR for $k$-th roots: $x_{i+1}=\dfrac1k\left[(k-1)x_i+\dfrac R{x_i^{k-1}}\right]$

**F10.1 🔧 Plug-in ($k=2$).** $\sqrt2$, $x_0=1.5$.
1. $x_1=\frac12\left[1\cdot1.5+\frac{2}{1.5}\right]=\frac12[1.5+1.33333]=1.416667$.
2. $x_2=\frac12\left[1.416667+\frac2{1.416667}\right]=\frac12[1.416667+1.411765]=1.414216$.
**FINAL ANSWER: $x_2=1.414216$ ($\sqrt2=1.414214$).**

**F10.2 📖 Word ($k=3$).** A cube of volume 30 cm³: find its side, $x_0=3$.
1. $x_1=\frac13\left[2(3)+\frac{30}{9}\right]=\frac13[6+3.33333]=3.111111$.
2. $x_2=\frac13\left[2(3.111111)+\frac{30}{9.679012}\right]=\frac13[6.222222+3.099490]=3.107237$.
3. $x_3=3.107233$.
**FINAL ANSWER: side $\approx3.1072$ cm.**

**F10.3 🧠 Conceptual.** What does the formula give for $k=1$? Is it sensible?
1. $x_{i+1}=\frac11\left[0\cdot x_i+\frac{R}{x_i^{0}}\right]=R$.
2. And $\sqrt[1]R=R$ — right in one step, for any starting guess.
**FINAL ANSWER: $x_{i+1}=R$ immediately — consistent (the first root of $R$ is $R$).**

**F10.4 ❓ Find the unknown.** $k=3$, $x_0=2$, $x_1=2.5$. Find $R$.
1. $2.5=\frac13\left[2(2)+\frac R{4}\right]$.
2. $7.5=4+\frac R4\Rightarrow\frac R4=3.5$.
**FINAL ANSWER: $R=14$.**

**F10.5 ⚖️ Formula vs direct NR on $x^4-81$ ($k=4$, $R=81$, $x_0=2.5$).**
1. Formula: $\frac14\left[3(2.5)+\frac{81}{15.625}\right]=\frac14[7.5+5.184]=3.171$.
2. Direct NR: $2.5-\frac{39.0625-81}{4(15.625)}=2.5+0.671=3.171$.
3. Next: $x_2=3.01334$, $x_3=3.00009$ (true 3).
**FINAL ANSWER: both $3.171$ — identical, as Proof P3 shows.**

---

<a id="f11"></a>
## F11 · NR reciprocal: $c_{i+1}=c_i(2-a\,c_i)$

**F11.1 🔧 Plug-in.** $a=4$, $c_0=0.2$.
1. $c_1=0.2(2-0.8)=0.24$.
2. $c_2=0.24(2-0.96)=0.2496$.
3. $c_3=0.2496(2-0.9984)=0.249999$.
**FINAL ANSWER: $c_3=0.249999\approx\frac14$.**

**F11.2 📖 Word (hardware).** A chip has no divider; compute $\frac17$ from $c_0=0.1$.
1. $c_1=0.1(2-0.7)=0.13$.
2. $c_2=0.13(2-0.91)=0.1417$.
3. $c_3=0.1417(2-0.9919)=0.142848$.
**FINAL ANSWER: $c_3=0.142848$ ($\frac17=0.142857$), using only × and −.**

**F11.3 🧠 Conceptual — convergence range ✳️.** $a=4$ with $c_0=0.6$ vs $0.2$.
1. Error relation: $1-ac_{i+1}=(1-ac_i)^2$ — converges iff $|1-ac_0|<1\iff0<c_0<2/a=0.5$.
2. $c_0=0.6$: $c_1=0.6(2-2.4)=-0.24$; $c_2=-0.24(2+0.96)=-0.7104$; $c_3=-3.44$ ⇒ diverges.
**FINAL ANSWER: $c_0$ must lie in $(0,2/a)$; $0.6$ diverges.**

**F11.4 ❓ Find the unknown.** $a=5$ and one step gives $c_1=0.18$. Find $c_0$.
1. $0.18=c_0(2-5c_0)\Rightarrow5c_0^2-2c_0+0.18=0$.
2. $c_0=\frac{2\pm\sqrt{4-3.6}}{10}=\frac{2\pm0.6325}{10}$.
**FINAL ANSWER: $c_0=0.2633$ or $0.1367$.**

**F11.5 ⚖️ Use it to compute $\frac74$.**
1. $c\to0.25$ (from F11.1; $c_3=0.249999$).
2. $\frac74=7c=7(0.249999)=1.749993$.
**FINAL ANSWER: $\approx1.75$ without a division operation (division would cost 15–25 cycles; each iteration ≈ 9).**

**F11.6 🧠 Squaring of the error.** Check $1-ac_{i+1}=(1-ac_i)^2$ with F11.1.
1. $1-4(0.2)=0.2$; squared $=0.04$.
2. $1-4c_1=1-0.96=0.04$ ✓.
3. Next: $0.04^2=0.0016$ and $1-4(0.2496)=0.0016$ ✓.
**FINAL ANSWER: verified — the relative error is squared each iteration (quadratic convergence).**

---

<a id="f12"></a>
## F12 · Finite-difference truncation: $f'(x)\approx\dfrac{f(x+h)-f(x)}{h}$

**F12.1 🔧 Plug-in.** $f=x^2$, $f'(3)$ for $h=0.1$ and $0.01$.
1. $h=0.1$: $\frac{9.61-9}{0.1}=6.1$ ⇒ $E_t=-0.1$.
2. $h=0.01$: $\frac{9.0601-9}{0.01}=6.01$ ⇒ $E_t=-0.01$.
**FINAL ANSWER: $-0.1$ and $-0.01$ (error $=-h$ exactly; see Proof P11b).**

**F12.2 📖 Word.** $f(x)=7e^{0.5x}$: compare $h=0.3$ and $h=0.15$ for $f'(2)$ (exact $9.5140$).
1. $h=0.3$: $10.263$ ⇒ $E_t=-0.749$.
2. $h=0.15$: $9.8800$ ⇒ $E_t=9.5140-9.8800=-0.366$.
3. Halving $h$ roughly halves the error (first-order accuracy).
**FINAL ANSWER: $-0.749$ and $-0.366$.**

**F12.3 🧠 Conceptual (mini-quiz slide 30).** Why is $h=10^{-20}$ a bad idea for $f'(3)$ with $f=x^2$?
1. In double precision $3+10^{-20}=3$ (below machine epsilon ≈ $2.2\times10^{-16}$).
2. So $f(x+h)-f(x)=0$ and the estimate is $0$ — error 6 (100%).
**FINAL ANSWER: Not good — round-off (cancellation) swamps the tiny truncation error.**

**F12.4 ❓ Find the unknown.** For $f=x^2$, what $h$ keeps $|E_t|\le0.001$?
1. $|E_t|=h$ (Proof P11b).
**FINAL ANSWER: $h\le0.001$.**

**F12.5 ⚖️ Other function.** $f=x^3$, $f'(2)$ with $h=0.1$.
1. $\frac{2.1^3-8}{0.1}=\frac{9.261-8}{0.1}=12.61$.
2. Exact $=3(2)^2=12$ ⇒ $E_t=-0.61$ ($=-(3xh+h^2)$).
**FINAL ANSWER: $E_t=-0.61$; $\epsilon_t=-5.08\%$.**

---

<a id="f13"></a>
## F13 · Truncation (rectangles, series) and round-off

**F13.1 🔧 Two rectangles.** $\int_3^9x^2dx$.
1. Exact: $\frac{9^3-3^3}{3}=\frac{729-27}{3}=234$.
2. Width 3, left heights $3^2=9$ and $6^2=36$: $9(3)+36(3)=135$.
3. Truncation error $=234-135=99$.
**FINAL ANSWER: $99$.**

**F13.2 ⚖️ More rectangles.** Repeat with 4, 6, 12 left-endpoint rectangles.
1. $n=4$ ($w=1.5$): $(9+20.25+36+56.25)(1.5)=182.25$ ⇒ error $51.75$.
2. $n=6$ ($w=1$): $(9+16+25+36+49+64)(1)=199$ ⇒ error $35$.
3. $n=12$ ($w=0.5$): $216.25$ ⇒ error $17.75$.
**FINAL ANSWER: errors $99,\ 51.75,\ 35,\ 17.75$ for $n=2,4,6,12$ — truncation error falls as $n$ grows (≈ ∝ $1/n$).**

**F13.3 📖 Series truncation.** $e^{1.2}=3.320117$ (true). Truncation error after 3 and 6 terms?
1. 3 terms: $1+1.2+0.72=2.92$ ⇒ error $0.400117$.
2. 6 terms: $3.315136$ ⇒ error $0.004981$.
**FINAL ANSWER: $0.4001$ and $0.00498$ (dropped terms are $\frac{x^3}{3!}+\dots$).**

**F13.4 📖 Round-off — the Patriot clock.** Per tick $1/10$ s the 24-bit register is wrong by $9.537\times10^{-8}$ s. After 100 hours?
1. Ticks: $100\times3600\times10=3.6\times10^6$.
2. Total clock error: $3.6\times10^6\times9.537\times10^{-8}=0.3433$ s.
3. A Scud moving ≈ 2000 m/s moves $0.3433\times2000\approx687$ m — far over the 137 m tolerance.
**FINAL ANSWER: $0.3433$ s ⇒ ≈ 687 m tracking error.**

**F13.5 ❓ Find the unknown ✳️ (derived).** After how many hours would the error first reach the 137 m limit?
1. Time error allowed $=\frac{137}{2000}=0.0685$ s (using the 2 km/s implied above).
2. Error per hour $=9.537\times10^{-8}\times10\times3600=3.433\times10^{-3}$ s.
3. $\frac{0.0685}{0.003433}=19.95$.
**FINAL ANSWER: ≈ 20 hours of continuous operation.**

**F13.6 ⚖️ Chopping vs rounding.** Store $\frac23=0.6666\ldots$ with 6 digits.
1. Chop: $0.666666$ ⇒ error $=0.666\ldots-0.666666=6.67\times10^{-7}$.
2. Round: $0.666667$ ⇒ error $=-3.33\times10^{-7}$.
3. $\frac13$ stored as $0.333333$: error $3.33\times10^{-7}$ (slide 25), relative $=10^{-6}=10^{-4}\%$.
**FINAL ANSWER: rounding error is half the chopping error.**

---


<a id="partE"></a>
# PART E — Q&A PRACTICE SESSION (35 questions, full answers)

> Try each question on paper first, then compare. Questions 1–30 cover all topics; **Questions 31–35 are proof questions** (the exam style you said to expect).

### Section 1 — Basics and errors

**Q1. What are numerical methods, and why do we need them?**
**A.** Numerical methods are techniques that *approximate* mathematical processes (integrals, differential equations, nonlinear equations). We need them because (i) some procedures **cannot be solved analytically** (e.g. the standard-normal CDF $\Phi(x)=\frac1{\sqrt{2\pi}}\int_{-\infty}^xe^{-t^2/2}dt$ has no closed form) and (ii) some analytic methods are **intractable** (solving 1000 simultaneous equations symbolically). They are one step in the engineering pipeline: problem → model → solution of the model → use of the solution.

**Q2. Contrast an analytical and a numerical solution of $ax^2+bx+c=0$.**
**A.** Analytical: quadratic formula $x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$ — exact, but symbol-heavy. Numerical: e.g. bisection — approximate, iterate until "good enough". For a quadratic the formula is easier; for $x^3=20$ or transcendental equations the numerical route is the practical one.

**Q3. Define true error, relative true error, approximate error and relative approximate error. Which need the true value?**
**A.** $E_t=\text{True}-\text{Approx}$; $\epsilon_t=E_t/\text{True}$; $E_a=\text{Present}-\text{Previous}$; $\epsilon_a=E_a/\text{Present}$. Only $E_t$ and $\epsilon_t$ need the true value. $E_a,\epsilon_a$ are computed from successive iterates and are what every algorithm uses to stop.

**Q4. Why is a small true error not enough to call an approximation good?**
**A.** $E_t$ depends on the *scale* of the problem. Slide example: $E_t=-0.749$ for $f(x)=7e^{0.5x}$, but $-0.749\times10^{-6}$ for $7\times10^{-6}e^{0.5x}$ — "smaller", yet the relative error is the same $-7.8726\%$. We need scale invariance → relative error.

**Q5. Compute the relative true error: true value 9.5140, approximation 10.263.**
**A.** $E_t=9.5140-10.263=-0.749$; $\epsilon_t=\frac{-0.749}{9.5140}=-0.078726=-7.8726\%$; $|\epsilon_t|=7.8726\%$.

**Q6. Successive iterates are $2.0122$ then $2.0136$. Find $E_a$ and $|\epsilon_a|$.**
**A.** $E_a=2.0136-2.0122=0.0014$. $|\epsilon_a|=\frac{0.0014}{2.0136}\times100=0.06953\%$.

**Q7. Why is the denominator of $\epsilon_a$ the *present* approximation and not the previous one?**
**A.** Convention (slides 15, Kaw): $\epsilon_a=\frac{\text{Approximate error}}{\text{Present approximation}}$. The present value is our best current estimate of the true value (which we don't have), so it plays the role the true value plays in $\epsilon_t$.

### Section 2 — Significant digits

**Q8. What are significant digits? Give the four counting rules.**
**A.** Digits that are reliable and necessary to indicate the quantity (known reliably). Rules: non-zero digits always significant; zeros between non-zero digits significant; leading zeros never; trailing zeros only if the number contains a decimal point (or is deliberately declared significant).

**Q9. State the relationship between $m$ and $\epsilon_a$.**
**A.** At least $m$ significant digits are correct if $|\epsilon_a|\le0.5\times10^{2-m}\%$. Thresholds: $m=1\to5\%$, $2\to0.5\%$, $3\to0.05\%$, $4\to0.005\%$.

**Q10. Count the minimum significant digits: (a) 69.0 (b) 69,420 (c) $6.94200\times10^{911}$ (d) 69.00420 (e) 069420 (f) 0.069420.**
**A.** (a) 3 (b) 4 (c) 6 (d) 7 (e) 4 (f) 5. Reasons: (a) zero after decimal point; (b),(e) trailing zero in an integer is ambiguous → minimum; (c) all coefficient digits in scientific notation; (d) zeros between non-zeros and trailing after a decimal point; (e),(f) leading zeros don't count.

**Q11. $|\epsilon_a|=0.0695\%$. How many significant digits are at least correct?**
**A.** $0.0695\le0.5\times10^{2-m}\Rightarrow0.139\le10^{2-m}\Rightarrow-0.857\le2-m\Rightarrow m\le2.857$ ⇒ **$m=2$** (round down).

**Q12. Why does 15000 need scientific notation?**
**A.** "15000" may mean 2, 3, 4 or 5 significant digits. $1.5\times10^4$ (2), $1.50\times10^4$ (3), $1.5000\times10^4$ (5) remove the ambiguity.

### Section 3 — Sources of error

**Q13. Distinguish round-off and truncation errors with examples.**
**A.** Round-off: approximating a **number** because registers have finite bits ($\frac13\to0.333333$; $\pi,\sqrt2$). Truncation: approximating a **process** — e.g. 3 terms of the $e^x$ series (error $\frac{x^3}{3!}+\cdots$), finite $h$ in $f'(x)\approx\frac{f(x+h)-f(x)}h$, finitely many rectangles for an integral.

**Q14. For $f(x)=x^2$ find the truncation error of $f'(3)\approx\frac{f(3.2)-f(3)}{0.2}$.**
**A.** Approx $=\frac{10.24-9}{0.2}=6.2$; exact $=6$; truncation error $=6-6.2=-0.2$ (in general $-h$).

**Q15. How can truncation error be reduced in each of the three examples? What goes wrong if you push too far?**
**A.** Series: add terms. Derivative: smaller $h$. Integral: more rectangles. Pushing $h$ to $10^{-20}$ makes $x+h=x$ in floating point → $f(x+h)-f(x)=0$: **round-off** dominates. The two errors trade off.

**Q16. What caused the Patriot-missile failure?**
**A.** Round-off: $\frac1{10}$ s cannot be stored exactly in a 24-bit register (error $9.537\times10^{-8}$ s per tick). After 100 h the clock was off by $0.3433$ s ≈ 687 m of tracking error, beyond the 137 m tolerance.

### Section 4 — Bisection and False Position

**Q17. State the theorem behind bracketing methods. What does it *not* guarantee?**
**A.** If $f$ is real and **continuous** on $[x_l,x_u]$ and $f(x_l)f(x_u)<0$ there is **at least one** root in between. It does not guarantee *exactly one* (there may be 3, 5, …), and if $f(x_l)f(x_u)>0$ there may still be an even number of roots.

**Q18. Perform 2 iterations of bisection on $f=x^3-20$, $[1,4]$ and give $|\epsilon_a|$.**
**A.** It.1: $x_m=2.5$, $f=-4.375$; $f(1)f(2.5)>0$ ⇒ $x_l=2.5$. It.2: $x_m=3.25$; $|\epsilon_a|=\frac{3.25-2.5}{3.25}\times100=23.1\%$ ⇒ $m=0$.

**Q19. List the advantages and drawbacks of bisection.**
**A.** ✅ Always convergent (bracketed); error guaranteed to be halved. ❌ Slow; wasteful when a guess is near the root; fails for roots that merely touch the axis ($x^2=0$); may converge to a sign-changing singularity ($1/x$).

**Q20. Explain why $f(x)=1/x$ on $[-2,3]$ breaks bisection.**
**A.** $f(-2)f(3)<0$, but $f$ is discontinuous at 0, so the theorem doesn't apply. The brackets shrink around the singularity $x=0$, which is not a root.

**Q21. How does False Position differ from bisection? Give its formula.**
**A.** Only the next-estimate formula differs: instead of the midpoint it uses the $x$-axis intercept of the secant through $(x_L,f(x_L))$ and $(x_U,f(x_U))$: $x_r=\frac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}$. It is the bracketed version of the secant method, so convergence is guaranteed.

**Q22. (Quiz 1 Q3) Describe a function for which False Position beats bisection and one for which it loses.**
**A.** *Wins:* a smooth, nearly linear curve (e.g. concave rising curve) with the root very close to $x_l$ — the secant intercept lands almost on the root in 1–2 steps while bisection needs many halvings (Lecture 1 slide 23). *Loses:* a curve that is nearly flat (constant) for most of the interval and then shoots up steeply near $x_u$ (Lecture 4 slide 14): the secant intercept is far from the root and one end point stays fixed, so False Position creeps, while bisection still halves the interval each time.

**Q23. What is the "stagnant end-point" phenomenon?**
**A.** For a convex (or concave) $f$ the secant intercept always falls on the same side of the root, so one bracket end never moves (e.g. $x_U=4$ fixed for $x^3-20$ on $[1,4]$), giving one-sided slow convergence.

### Section 5 — Newton–Raphson and Secant

**Q24. State the Newton–Raphson formula and its geometric meaning.**
**A.** $x_{i+1}=x_i-\frac{f(x_i)}{f'(x_i)}$: draw the tangent at $(x_i,f(x_i))$; its $x$-axis intercept is the next estimate.

**Q25. Do 2 NR iterations for $x^3=20$, $x_0=3$ and give $m$.**
**A.** $f'=3x^2$. $x_1=3-\frac{7}{27}=2.74074$ ($9.46\%$, $m=0$). $x_2=2.74074-\frac{0.587495}{22.5350}=2.71467$ ($0.960\%$, $m=1$).

**Q26. Give four drawbacks of NR with an example of each.**
**A.** (1) *Inflection-point divergence*: $(x-1)^3=0.512$ from $x_0=5$ shoots to $-30$ before returning; (2) *division by zero* when $f'(x_i)=0$: $x^3-0.03x^2+2.4\times10^{-6}$ at $x=0,0.02$; (3) *oscillation near local min/max*: $x^2+2=0$ (no real root); (4) *root jumping*: oscillating $f$, guess near one root lands on another.

**Q27. Why does NR converge so much faster than bisection when it converges? What is the price?**
**A.** It uses derivative (slope) information, giving quadratic convergence — correct digits roughly double per step ($m=0,1,3$ in the slide example). The price: needs $f'$ symbolically and one good starting guess; convergence isn't guaranteed (open method).

**Q28. Derive the idea of the secant method and state its formula, pros and cons.**
**A.** Replace $f'(x_i)$ by $\frac{f(x_i)-f(x_{i-1})}{x_i-x_{i-1}}$: $x_{i+1}=x_i-\frac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$. ✅ no derivative, faster than bisection. ❌ division by zero if $f(x_i)=f(x_{i-1})$, slower than NR, not guaranteed.

**Q29. (Mini-quiz) NR is run on a piecewise-linear function; $x_0$ is on the steep first segment. How many iterations?**
**A.** 2: the first tangent lands on the second (shallower) segment; the second tangent coincides with that line and hits the root exactly (NR is exact for lines).

**Q30. Which of Bisection / False Position / Newton / Secant would you choose when (a) $f'$ is very costly; (b) you need a guarantee; (c) you have one excellent guess and simple $f'$?**
**A.** (a) Secant. (b) Bisection (or False Position). (c) Newton–Raphson.

### Section 6 — Proof questions

**Q31. (Quiz 1 Q1, 3 marks.) Prove that NR for $\sqrt[k]R$ is $x_{i+1}=\frac1k\left[(k-1)x_i+\frac R{x_i^{k-1}}\right]$.**
**A.** See [Proof P3](#p3). Skeleton: NR formula → $x=\sqrt[k]R\Rightarrow x^k-R=0$ → $f=x^k-R$, $f'=kx^{k-1}$ → substitute → common denominator → $(k-1)x_i^k+R$ over $kx_i^{k-1}$ → split fraction → $\frac{x_i^k}{x_i^{k-1}}=x_i$.

**Q32. Derive NR from the Taylor series and say what approximation was made.**
**A.** See [P2](#p2): expand $f(x_{i+1})$ around $x_i$, set to $0$, **drop terms beyond $f'$** (the approximation, ≈ O($(x_{i+1}-x_i)^2$)), solve for $x_{i+1}$.

**Q33. Derive the secant formula (a) from NR (b) from similar triangles.**
**A.** (a) [P4]: substitute $f'(x_i)\approx\frac{f(x_i)-f(x_{i-1})}{x_i-x_{i-1}}$. (b) [P5]: $\frac{AB}{AE}=\frac{DC}{DE}\Rightarrow\frac{f(x_i)}{x_i-x_{i+1}}=\frac{f(x_{i-1})}{x_{i-1}-x_{i+1}}$, cross-multiply, collect $x_{i+1}$.

**Q34. Derive the False-Position formula and show it is the secant formula with the bracket kept.**
**A.** [P6]: $\frac{0-f(x_L)}{x_r-x_L}=\frac{0-f(x_U)}{x_r-x_U}$ ⇒ $x_r=\frac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}$. [P7]: rewrite as $x_U-\frac{f(x_U)(x_L-x_U)}{f(x_L)-f(x_U)}$ — set $x_i=x_U$, $x_{i-1}=x_L$ in the secant formula.

**Q35. Prove $c_{i+1}=c_i(2-ac_i)$ computes $1/a$ and explain why it avoids division. Then explain why $|\epsilon_a|\le0.5\times10^{2-m}\%$ means $m$ digits.**
**A.** [P9]: $f(c)=a-\frac1c$, $f'=\frac1{c^2}$, NR ⇒ $c_i-c_i^2(a-\frac1{c_i})=2c_i-ac_i^2$ — only multiplication/subtraction. [P8]: $m$ correct digits ⇒ error ≤ half a unit in the $m$-th place ⇒ relative error ≤ $0.5\times10^{1-m}$ = $0.5\times10^{2-m}\%$.

---

<a id="appA"></a>
# APPENDIX A — Quiz 1 (5 Dec 2025) fully solved

![Quiz 1 page 1](img/Q1-1.png)
![Quiz 1 page 2](img/Q1-2.png)

**Q1 (3 marks, CO2/PO1) — Proof of the $k$-th-root NR formula.** → [Proof P3](#p3) with flowchart. Rubric: *1 point* for using the NR formula; *2 points* for the correct derivation.

**Q2a (1 mark).** *Significant digits* = digits that are reliable and necessary to indicate the quantity. Relationship: at least $m$ significant digits are correct if $|\epsilon_a|\le0.5\times10^{2-m}\%$. (0.5 for each part.)

**Q2b (3 marks).** (a) 3 (b) 4 (c) 6 (d) 7 (e) 4 (f) 5 — 0.5 mark each (see Q10).

**Q3 (3 marks, CO3/PO2).** Sketch $f_1$ (False Position better) and $f_2$ (Bisection better). → [T7 §7.3](#t7) and the official sketches (Q1-3 image). Marking: 1.5 + 1.5. Remember to mark $x_l$, $x_{root}$, $x_u$ on each sketch, as in the solution.

![Quiz 1 page 3](img/Q1-3.png)

**Q4 (5 marks) — Plastic ratio by False Position.** $\rho$ is the real root of $x^3=x+1$, i.e. $f(x)=x^3-x-1=0$ ($\rho=1.324717957\ldots$). $x_l=-1$, $x_u=2$; 4 iterations; fill $x_r$, $|\epsilon_a|\%$, $m$, $f(x_r)$.

*Setup:* $f(-1)=-1+1-1=-1$, $f(2)=8-2-1=5$; $f(x_l)f(x_u)=-5<0$ ✓ bracket valid.

| Iteration | $x_l$ | $x_u$ | $x_r$ | $\lvert\epsilon_a\rvert\%$ | $m$ | $f(x_r)$ |
|---|---|---|---|---|---|---|
| 1 | −1 | 2 | **−0.5** | — | — | **−0.625** |
| 2 | −0.5 | 2 | **−0.2222** | **125** | **0** | **−0.7887** |
| 3 | −0.2222 | 2 | **0.0805** | **376.0248** | **0** | **−1.08** |
| 4 | 0.0805 | 2 | **0.4215** | **80.9015** | **0** | **−1.3466** |

*Step-by-step.*
1. **It.1.** $x_r=\frac{x_uf(x_l)-x_lf(x_u)}{f(x_l)-f(x_u)}=\frac{2(-1)-(-1)(5)}{-1-5}=\frac{3}{-6}=-0.5$. $f(-0.5)=-0.125+0.5-1=-0.625$. $f(x_l)f(x_r)=(-1)(-0.625)>0$ ⇒ $x_l\leftarrow-0.5$. No $\epsilon_a$ yet (no previous estimate).
2. **It.2.** $x_r=\frac{2(-0.625)-(-0.5)(5)}{-0.625-5}=\frac{1.25}{-5.625}=-0.2222$. $|\epsilon_a|=\left|\frac{-0.2222-(-0.5)}{-0.2222}\right|\times100=125\%$. $m$: $125>5$ ⇒ $m=0$ (check: $m\le2-\log_{10}250=-0.40$ ⇒ 0). $f(-0.2222)=-0.7887$ ⇒ same sign as $f(x_l)$ ⇒ $x_l\leftarrow-0.2222$.
3. **It.3.** $x_r=\frac{2(-0.7887)-(-0.2222)(5)}{-0.7887-5}=\frac{-0.4664}{-5.7887}=0.0805$. $|\epsilon_a|=\left|\frac{0.0805+0.2222}{0.0805}\right|\times100\approx376\%$; $m=0$; $f(0.0805)=-1.08$ ⇒ $x_l\leftarrow0.0805$.
4. **It.4.** $x_r=\frac{2(-1.08)-0.0805(5)}{-1.08-5}=\frac{-2.5625}{-6.08}=0.4215$. $|\epsilon_a|=\left|\frac{0.4215-0.0805}{0.4215}\right|\times100=80.90\%$; $m=0$; $f(0.4215)=-1.3466$.

> 📝 *Rounding note:* the official table used 4-decimal intermediate values (0.0805, 376.0248, 80.9015). Carrying full precision gives $x_3=0.0806$, $|\epsilon_a|=375.8\%$, $x_4=0.4215$, $80.89\%$ — all with $m=0$. Either is fine if the method is right (rubric: 0.25 per correct cell).
>
> 💡 *Why so slow?* $f(x)=x^3-x-1$ is **steep on the right** and nearly flat on the left, so $x_u=2$ **never moves** (stagnant end-point) and $f(x_r)$ stays negative. This is exactly the "Bisection beats False Position" shape of Q3.

![Quiz 1 page 4](img/Q1-4.png)

---

<a id="appB"></a>
# APPENDIX B — One-page formula sheet

| Concept | Formula |
|---|---|
| True error | $E_t=\text{True}-\text{Approx}$ |
| Relative true error | $\epsilon_t=\dfrac{E_t}{\text{True}}$ (×100 for %) |
| Approximate error | $E_a=\text{Present}-\text{Previous}$ |
| Relative approx. error | $\lvert\epsilon_a\rvert=\left\lvert\dfrac{\text{Cur}-\text{Prev}}{\text{Cur}}\right\rvert\times100$ |
| Significant digits | $\lvert\epsilon_a\rvert\le0.5\times10^{2-m}\%$; $m\le2-\log_{10}\dfrac{\lvert\epsilon_a\rvert}{0.5}$ (round down; $m=0$ if $>5\%$) |
| Bracket test | $f(x_l)f(x_u)<0$ (and $f$ continuous) |
| Bisection | $x_m=\dfrac{x_l+x_u}2$; if $f(x_l)f(x_m)<0$: $x_u=x_m$, $>0$: $x_l=x_m$ |
| Bisection ✳️ | width after $n$ steps $=\dfrac{x_u-x_l}{2^n}$ |
| False Position | $x_r=\dfrac{x_Uf(x_L)-x_Lf(x_U)}{f(x_L)-f(x_U)}=x_U-\dfrac{f(x_U)(x_L-x_U)}{f(x_L)-f(x_U)}$ |
| Newton–Raphson | $x_{i+1}=x_i-\dfrac{f(x_i)}{f'(x_i)}$ |
| Secant | $x_{i+1}=x_i-\dfrac{f(x_i)(x_i-x_{i-1})}{f(x_i)-f(x_{i-1})}$ |
| NR $k$-th root | $x_{i+1}=\dfrac1k\Big[(k-1)x_i+\dfrac{R}{x_i^{k-1}}\Big]$ ($k=2$: $\frac12(x_i+R/x_i)$) |
| NR reciprocal | $c_{i+1}=c_i(2-ac_i)$ |
| Forward difference | $f'(x)\approx\dfrac{f(x+h)-f(x)}h$ |
| Truncation error | Exact − Approximate (same sign convention as $E_t$) |
| Taylor | $f(x+h)=f(x)+f'(x)h+f''(x)\frac{h^2}{2!}+\cdots$ |

**Quick $m$ table:** $|\epsilon_a|\le5\%\to1$; $\le0.5\%\to2$; $\le0.05\%\to3$; $\le0.005\%\to4$; $>5\%\to0$.

**Exam-day checklist**
- [ ] Bracket test $f(x_l)f(x_u)<0$ shown before bisection/false position.
- [ ] No $\epsilon_a$ at iteration 1 (write "—").
- [ ] $\epsilon_a$ always divided by the **new** estimate.
- [ ] $m$ rounded **down**; $m=0$ if $|\epsilon_a|>5\%$.
- [ ] In proofs: state the starting formula first, one algebra step per line, finish with Q.E.D.
