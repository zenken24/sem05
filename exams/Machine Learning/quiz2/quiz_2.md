# CSE 4553 Machine Learning — Study Guide (Lectures 2, 3, 4)

> **Scope:** Lecture 2 (Regression), Lecture 3 (Decision Tree), Lecture 4 (Basic Practices in ML). Lecture 1 is not in your syllabus, so it is skipped.
> **[EXAM-CRITICAL] tags:** no past papers were provided, so no topic is tagged. Send past papers later and the tags can be added.
> **How to use:** skim Part A (theory) once → do Part B (math banks) → spend most time on Part C (65 conceptual Q&A).
> Slide images are in `img/`. Captions cite the lecture and slide number (e.g. *L2 s23* = Lecture 2, slide 23).

---

## 0. Index

**Part A — Theory (short)**
1. [Regression basics & Linear Regression](#1-regression--linear-regression)
2. [Solving linear regression: OLS, Normal Equation, Gradient Descent](#2-three-ways-to-find-the-best-line)
3. [Gradient descent types (Batch, SGD, Mini-batch), learning rate, simultaneous update](#3-gradient-descent-types)
4. [Univariate vs Multivariate, Polynomial regression](#4-univariate-vs-multivariate--polynomial)
5. [Loss functions: MSE vs MAE](#5-loss-functions-mse-vs-mae)
6. [Logistic Regression: sigmoid, decision boundary, log-loss, maximum likelihood](#6-logistic-regression)
7. [Bias–Variance, Underfitting/Overfitting](#7-bias-and-variance-underfitting-and-overfitting)
8. [Regularization: L1, L2, Elastic Net](#8-regularization)
9. [Autoregression (AR) model](#9-autoregression-ar)
10. [Decision Trees: structure, expressiveness](#10-decision-trees)
11. [Entropy, Information Gain, ID3 (+ CART/Gini, Regression tree)](#11-entropy-information-gain-id3)
12. [Feature Engineering](#12-feature-engineering)
13. [Choosing an algorithm](#13-choosing-a-learning-algorithm)
14. [Train / Validation / Test, Cross-validation](#14-train--validation--test-and-cross-validation)
15. [Evaluation metrics: regression & classification, ROC/AUC](#15-evaluation-metrics)
16. [Hyperparameter tuning](#16-hyperparameters)
17. [Ethics & Responsible ML](#17-ethics--responsible-ml)

**Part B — [Formula Problem Banks](#part-b--formula-problem-banks)** (B1–B16)

**Part C — [Conceptual & Scenario Q&A (65 questions)](#part-c--conceptual--scenario-qa)**

### The big picture

![Big-picture map of Lectures 2–4](img/big_picture.png)

*Read it like this:* Lecture 4 is the **workflow** that wraps any model (top row). Lectures 2 and 3 give you three **models** to plug in: linear regression (predicts numbers), logistic regression (predicts classes using probability), and decision tree (predicts using if-then rules). Bias/variance and regularization are the glue: they explain *why* a model fails on new data and *how* to fix it.

---

# PART A — Theory

## 1. Regression & Linear Regression

**Imagine this:** You have house sizes and prices. You put a ruler on the scatter plot so it passes "through the middle" of the dots. Now for any new size you read the price off the ruler. That ruler is linear regression.

**Bookish:** Regression is a *parametric* supervised technique that predicts a continuous dependent variable from independent variables. Linear regression models the output as a linear combination of features plus noise: g(x) = wx + b + ε (L2 s4–5).

| Term | Bookish | Easy | Example |
|---|---|---|---|
| Hypothesis h(x) | The function mapping inputs to predicted output, h(x)=θ₀+θ₁x | Your ruler's equation | price = 50 + 0.1·size |
| Parameters (θ₀, θ₁ / w, b) | Values learned from data that define h | Where the ruler sits (height) and how tilted it is | θ₀=50 (intercept), θ₁=0.1 (slope) |
| Training example (xⁿ, yⁿ) | One labelled input–output pair | One dot | (1400 sqft, $245k) |
| Noise ε | Random error not explained by x | Why dots don't sit exactly on the line | Two same-size houses, different prices |
| Parametric | Model has a fixed number of parameters, regardless of data size | Shape is decided in advance; only the knobs are learned | A line always has 2 knobs, whether you have 10 or 10 million points |

![Least-squares line on temperature vs chirps data](img/L2_s7.jpg)
*L2 s7 — the line is chosen to minimize the squared vertical distances (SSE).*

## 2. Three ways to find the best line

**Imagine this:** "Best ruler" = the one with the smallest total squared vertical gap to the dots. You can find it by (a) algebra in one shot, or (b) by walking downhill on the error surface step by step.

**Bookish:** Ordinary Least Squares (OLS) chooses parameters minimizing E(a,b)=Σ(yⁿ − a − bxⁿ)² (L2 s7).

| Method | Bookish | Easy | Formula |
|---|---|---|---|
| **Numerical (calculus) OLS** | Set ∂E/∂a = ∂E/∂b = 0, solve the two linear equations (L2 s8) | Take derivative, set to zero | b = (⟨xy⟩ − ⟨x⟩⟨y⟩)/(⟨x²⟩ − ⟨x⟩²), a = ⟨y⟩ − b⟨x⟩ (⟨·⟩ = average) |
| **Linear algebra (Normal Equation)** | Solve Xβ ≈ y in least-squares sense: XᵀXβ = Xᵀy (L2 s9–11) | Same answer, written with matrices | β = (XᵀX)⁻¹Xᵀy |
| **Gradient descent** | Iteratively move parameters opposite to the gradient of the cost (L2 s12–20) | Walk downhill in small steps | θⱼ := θⱼ − α·∂J/∂θⱼ |

![Normal equation derivation](img/L2_s11.jpg)
*L2 s11 — X has a column of 1s (for β₀). XᵀX is 2×2 and Xᵀy is 2×1.*

**GD vs Normal Equation (L2 s32):**

| Gradient Descent | Normal Equation |
|---|---|
| Many iterations | One step |
| Must choose α | No α |
| Works well with many features, ~O(n) per step | Slow when features are many: inverting XᵀX is O(n³) |
| Works for any differentiable cost | Only for squared error; fails if XᵀX not invertible (pseudo-inverse helps) |

![GD vs Normal equation](img/L2_s32.jpg)
*L2 s32*

## 3. Gradient descent types

**Imagine this:** You're blindfolded on a hill and want the lowest point. You feel the slope under your feet and step downhill. α (learning rate) is your step length.

**Bookish:** Gradient descent minimizes J(θ) by repeating θⱼ := θⱼ − α·(1/m)Σ(h(x⁽ⁱ⁾) − y⁽ⁱ⁾)xⱼ⁽ⁱ⁾, for all j **simultaneously**, until convergence (L2 s16, s20).

What the two gradients mean (L2 s14–15):
- ∂J/∂θ₀ = (1/m)Σ(h − y) → the **average error**. Positive = predicting too high → lower θ₀.
- ∂J/∂θ₁ = (1/m)Σ(h − y)·x → error **weighted by x**. Big-x points pull the slope more.

| Type | Bookish | Easy | Example |
|---|---|---|---|
| **Batch GD (BGD)** | Each update uses the gradient averaged over **all m** examples | Look at the whole class's mistakes, then make one correction | 3 samples → sum 3 errors → 1 update per epoch (L2 s25) |
| **Stochastic GD (SGD)** | Each update uses **one** randomly chosen example; data shuffled first. Also called LMS / Widrow-Hoff rule | Correct after every single mistake | 3 samples → 3 updates per epoch (L2 s23) |
| **Mini-batch GD** | Each update uses a small batch of b examples (1 < b < m) | Correct after each small group | m=1000, b=32 → ~32 updates/epoch |

- **Epoch** = one full pass over the training data. **Iteration** = one parameter update. For SGD: iterations per epoch = m.
- SGD path is **noisy** but each step is cheap; we only care about reaching the minimum fast, not the path (L2 s22).

![Batch vs SGD pseudo-code](img/L2_s22.jpg)
*L2 s22*

![SGD worked example](img/L2_s23.jpg)
*L2 s23 — SGD numeric example (w = (1,0,0), α = 0.1). Redone step-by-step in Bank B3.*

![BGD worked example](img/L2_s25.jpg)
*L2 s25 — Batch GD on the same data: one update per epoch.*

![SGD vs BGD loss curves](img/L2_s27.jpg)
*L2 s27 — In epoch 1, SGD loss is already lower, because it updated 3 times. BGD drops smoothly and ends lower here.*

**Learning rate α (L2 s30):** too small = very slow; too large = overshoots and can diverge.

![Learning rate](img/L2_s30.jpg)
*L2 s30*

**Simultaneous update (L2 s28):** compute *all* new values using the *old* θ, then assign. Updating θ₀ first and then using the new θ₀ to compute θ₁ is **wrong**.

## 4. Univariate vs Multivariate & Polynomial

| Type | Bookish | Easy | Example |
|---|---|---|---|
| Univariate | One input feature: h = θ₀ + θ₁x | One knob for one input | price from size only |
| Multivariate | n features: h = θᵀx = θ₀x₀ + θ₁x₁ + … + θₙxₙ with x₀=1 (bias feature) (L2 s18) | Many inputs, one weight each | price from area, rooms, age |
| Polynomial | Add powers of x as new features: θ₀+θ₁x+θ₂x²+θ₃x³ (L2 s31) | Bendy ruler | curve through rising-then-flat data |

Multivariate gradient has the **same form** for every j: ∂J/∂θⱼ = (1/m)Σ(h−y)xⱼ (for j=0, xⱼ=1) (L2 s19, s21).
Polynomial is **still linear regression**, because it is linear in the parameters θ (only the features are bent). More degree = better training fit but **overfitting risk**; cross-validation helps choose degree.

![Polynomial regression](img/L2_s31.jpg)
*L2 s31*

## 5. Loss functions: MSE vs MAE

**Imagine this:** MSE is a strict teacher who punishes big mistakes extra hard (error 10 → penalty 100). MAE is a fair teacher: penalty grows evenly (error 10 → penalty 10).

| Loss | Formula | Behaviour | Use when |
|---|---|---|---|
| MSE | (1/n)Σ(ŷ − y)² | Smooth, differentiable everywhere, convex for linear models; **very sensitive to outliers** | Big errors are really costly; you want a smooth optimization |
| MAE | (1/n)Σ\|ŷ − y\| | Grows linearly; **robust to outliers**; not differentiable at 0 (no closed form) | Data has outliers you don't want to dominate |

![MSE vs MAE](img/L2_s29.jpg)
*L2 s29 — "The loss defines how optimization performs."*

## 6. Logistic Regression

**Imagine this:** Linear regression gives a score that can be −500 or +900. For "spam or not?" you need a probability between 0 and 1. Logistic regression takes the same linear score and squashes it through an S-shaped curve.

**Bookish:** Logistic regression is a **classification** algorithm (despite its name) that models P(y=1|x;θ) = h(x) = g(θᵀx) = 1/(1+e^(−θᵀx)), and predicts 1 if h(x) ≥ 0.5 (L2 s35–39).

Why not linear regression for classes (L2 s36)? Its output is not bounded in [0,1], and one far-away point tilts the line and moves the 0.5 threshold, so points get misclassified.

![Why linear regression fails for classification](img/L2_s36.jpg)
*L2 s36 — adding one extreme point (circled) shifts the line and the threshold.*

| Piece | Bookish | Easy |
|---|---|---|
| Sigmoid g(z) | 1/(1+e^(−z)), range (0,1), g(0)=0.5; g′(z)=g(z)(1−g(z)) | Squashes any number into a probability |
| Decision boundary | Set of x where θᵀx = 0 (h = 0.5) | The line separating the two classes |
| Log-loss (cross-entropy) | Cost = −log h if y=1; −log(1−h) if y=0. J = −(1/m)Σ[y log h + (1−y)log(1−h)] | Huge penalty for being confident and wrong |
| Max likelihood | Choose θ maximizing L(θ)=Π h^y(1−h)^(1−y); equivalently maximize the log-likelihood (L2 s42–43) | Pick θ that makes the observed labels most probable |

Types: **Binary** (y ∈ {0,1}, e.g. benign/malignant) and **Multi-class** (y ∈ {0,1,2,…}, e.g. one-vs-rest) (L2 s35).

![Sigmoid](img/L2_s38.jpg)
*L2 s38*

**Why not use MSE with the sigmoid?** MSE + sigmoid gives a **non-convex** cost with local minima. Log-loss is convex for logistic regression (L2 s40).

![Convex vs non-convex](img/L2_s40.jpg)
*L2 s40*

![Log-loss curves](img/L2_s41.jpg)
*L2 s41 — if y=1 and h→0, cost→∞; if y=0 and h→1, cost→∞.*

## 7. Bias and Variance, Underfitting and Overfitting

**Imagine this:** A student who memorizes only "the answer is always C" has **high bias**: wrong on practice and on the exam. A student who memorizes every practice question word-for-word has **high variance**: perfect on practice, lost when the exam question is rephrased.

| Term | Bookish (L2 s46) | Easy | Symptom |
|---|---|---|---|
| Bias | Difference between model's average prediction and the true value | Model too simple / wrong assumptions | High train error **and** high test error → **underfitting** |
| Variance | Variability of prediction for a given point across different training sets | Model too sensitive to the training data | Low train error, **much** higher test error → **overfitting** |
| Trade-off | Lowering one usually raises the other; best point minimizes total (test) error (L2 s47) | Pick "just right" complexity | U-shaped test-error curve |

![Bias variance fits](img/L2_s46.jpg)
*L2 s46 — underfit (straight line), good fit, overfit (wiggly degree-4 curve).*

![Bias-variance trade-off curve](img/L2_s47.jpg)
*L2 s47*

![Underfitting vs overfitting table](img/L4_s13.jpg)
*L4 s13 — remedies. Underfit: more complex model, more features, train longer. Overfit: regularize, get more data.*

## 8. Regularization

**Imagine this:** You put a "tax" on large weights. The model can still use a feature, but must pay for it, so it keeps only the weights that really reduce error. This stops wild, wiggly fits.

**Bookish:** Regularization adds a penalty on parameter size to the cost function to reduce variance/overfitting. λ ≥ 0 controls its strength (L2 s48).

| Type | Cost | Easy | Effect / example |
|---|---|---|---|
| **L1 (Lasso)** | (1/2m)Σ(y−h)² + λΣ\|wᵢ\| | Tax on absolute size | Pushes some weights to **exactly 0** → automatic feature selection (e.g. drops 80 of 100 useless gene features) |
| **L2 (Ridge)** | (1/2m)Σ(y−h)² + λΣwᵢ² | Tax on squared size | Shrinks all weights smoothly, rarely to 0; good when features are correlated |
| **Elastic Net** | + λ₁Σ\|wᵢ\| + λ₂Σwᵢ² | Both taxes | Sparse like L1 + stable like L2 |

- λ = 0 → plain regression. λ too large → all weights ≈ 0 → **underfit** (high bias).
- The bias θ₀ is normally **not** penalized.

![Regularization](img/L2_s48.jpg)
*L2 s48*

## 9. Autoregression (AR)

**Imagine this:** To guess tomorrow's temperature, look at today's and yesterday's. The series is regressed on **its own past**.

**Bookish:** AR(p): Xₜ = c + φ₁Xₜ₋₁ + φ₂Xₜ₋₂ + … + φₚXₜ₋ₚ + εₜ. AR(1): Xₜ = c + φXₜ₋₁ + εₜ (L2 s49).

| Type | Easy | Example |
|---|---|---|
| AR(1) | Uses only the last value | Today's stock price from yesterday's |
| AR(p) | Uses the last p values | Weekly sales from the past 4 weeks (p=4) |

Uses: finance, weather forecasting. |φ| < 1 in AR(1) means the series settles to a mean instead of exploding.

## 10. Decision Trees

**Imagine this:** The game "20 Questions": "Is it bigger than 180 cm? No → Is weight > 80? Yes → Male." Each question splits the group until each group has one answer.

**Bookish:** A non-parametric supervised method for classification and regression that learns if-then-else rules from features. Internal node = test on an attribute, edge = outcome of the test, leaf = class label/value. Built recursively (L3 s3–4).

| Part | Easy | Example |
|---|---|---|
| Root node | First question | Weather? |
| Internal node | Later question | Humidity? |
| Branch/edge | An answer | Sunny |
| Leaf | Final decision | Play = Yes |
| Pure node | All samples same class (entropy 0) | All "Yes" |

![Decision tree example](img/L3_s4.jpg)
*L3 s4 — the same data can give different trees (categorical vs threshold splits).*

**Expressiveness (L3 s6):** trees can represent any Boolean function (AND, OR, XOR). The **same function can be drawn as many different trees** depending on attribute order, so we need a clever way (information gain) to pick the best one. XOR needs a full tree, because no single attribute helps alone.

![Expressiveness](img/L3_s6.jpg)
*L3 s6*

**Non-parametric** = number of rules/nodes grows with data; nothing fixed in advance. Deeper tree = more complex rules = more overfitting risk.

## 11. Entropy, Information Gain, ID3

**Imagine this:** A bag with half red, half blue balls: you cannot guess the color, so entropy is **high (1)**. A bag of only red: you always know, so entropy is **0**. A good question (split) turns mixed bags into purer bags. The drop in mixed-ness is the **information gain**.

**Bookish:**
- **Entropy** E(S) = −Σᵢ pᵢ log₂ pᵢ: impurity/unpredictability of a set. 0 for a pure set; maximum log₂(k) for k equally likely classes (1 for two classes) (L3 s8–10).
- **Information Gain** Gain(S,A) = E(S) − Σᵥ (|Sᵥ|/|S|)·E(Sᵥ): expected reduction in entropy after splitting on A (L3 s11).

![Entropy impurity pictures](img/L3_s8.jpg)
*L3 s8 — mixed = high entropy, pure = low entropy.*

![Entropy vs p](img/L3_s10.jpg)
*L3 s10 — two-class entropy peaks at p=0.5.*

![Split comparison](img/L3_s12.jpg)
*L3 s12 — splitting on Height leaves mixed children (no gain); splitting on Weight makes S₁ pure (gain).*

**ID3 algorithm (L3 s22):** (1) compute entropy/gain for each attribute; (2) split on the attribute with **max gain** (= min weighted child entropy); (3) make that a node; (4) recurse on each subset using the remaining attributes; stop when a node is pure or no attributes remain.

Worked slide example (edible mushrooms, L3 s14–20): E(S)=0.985; Gain(Color)=0.128, Gain(Size)=0.521, Gain(Shape)=0.128 → **Size is the root**. Large → all No (leaf). Small subset {1,5,6,7}: Color and Shape tie (0.311) → either can be chosen.
> ⚠️ Slide 18 prints Shape gain as "1.28". That is a typo: slide 17 computes it as **0.128** (a gain can never exceed the parent entropy, 0.985).

![Size split](img/L3_s16.jpg)
*L3 s16*

![Final tree](img/L3_s20.jpg)
*L3 s20 — final tree: Size → (Large: NO), (Small: Color → Green: YES, Yellow: Shape → Round NO / Irregular YES).*

| Algorithm (L3 s21) | Bookish | Easy |
|---|---|---|
| **ID3** | Iterative Dichotomiser 3; greedy top-down, splits by information gain, categorical features | "Pick the question that removes the most confusion" |
| **CART** | Classification And Regression Trees; binary splits, uses **Gini impurity** = 1 − Σpᵢ² for classification | Same idea, different impurity measure, always yes/no splits |
| **Regression tree** | Leaves hold numbers (average of samples); split chosen to reduce variance/MSE | Tree that predicts a price instead of a class |

(Gini is the handwritten note on L3 s24.)

## 12. Feature Engineering

**Imagine this:** Raw data is like uncooked groceries. Feature engineering is chopping and seasoning them so the model (the cook) can use them.

**Bookish:** Transforming raw data into a dataset of informative features (L4 s3). Informative features → model predicts training data well → low bias.

| Technique | Bookish | Easy | Example |
|---|---|---|---|
| **One-hot encoding** | Categorical feature → binary vector, one slot per category (L4 s4) | One switch per category | red=[1,0,0], yellow=[0,1,0], green=[0,0,1] |
| **Binning (bucketing)** | Continuous feature → categorical bins by value range (L4 s5). Types: equal-width, equal-frequency, k-means | Group numbers into ranges | age 0–5, 6–10, 11–15 … |
| **Normalization (min-max)** | x̄ = (x − min)/(max − min) → range [0,1] (or [−1,1]) (L4 s6) | Squeeze into 0..1 | age 35, min 27, max 48 → 0.381 |
| **Standardization (z-score)** | x̂ = (x − μ)/σ → mean 0, sd 1 (L4 s7) | "How many SDs from average?" | score 85, μ=75, σ=5 → z=2 |
| **Missing values** | (1) drop rows (if data is big), (2) algorithm that handles missing values, (3) imputation (L4 s8) | Fill or skip the blanks | — |
| **Imputation** | Replace missing value by feature mean x̂ = (1/N)Σx, or by an out-of-range value (e.g. −1 or 2 for a [0,1] feature) (L4 s9) | Fill blank with average or a "flag" value | missing age → mean age |

Why "one-hot" and not red=1, yellow=2, green=3? Integers create a **fake order and distance** (green "bigger" than red). One-hot is used when **order does not matter**.

![Normalization](img/L4_s6.jpg)
*L4 s6*

## 13. Choosing a learning algorithm

Factors (L4 s10): **explainability** (linear/logistic/kNN are explainable; deep nets are not), **in-memory vs out-of-memory** (huge data → incremental learning), **number of features and examples**, **categorical vs numerical features**, **nonlinearity of the data**, **training speed**, **prediction speed**.

## 14. Train / Validation / Test and Cross-validation

**Imagine this:** Training set = the textbook you study. Validation set = mock exams you use to decide *how* to study. Test set = the real final exam, opened exactly once.

| Set (L4 s11) | Purpose | Typical size |
|---|---|---|
| Training | Fit the parameters | ~80% |
| Validation (hold-out / dev) | Compare models, tune hyperparameters | ~20% of the rest |
| Test | Final unbiased estimate on **unseen** data | separate |

![Train/validation/test](img/L4_s11.jpg)
*L4 s11*

**Cross-validation (L4 s12):** a method to select a model that doesn't rely too much on one particular split.

| Type | Bookish | Easy | Example |
|---|---|---|---|
| **k-fold** | Split into k folds; train on k−1, validate on the remaining one; repeat k times; CV error = average of the k errors | Every chunk gets one turn as the mock exam | k = 5 or 10 |
| **Leave-p-out** | Train on n−p, validate on p, over all combinations | Leave p points out each time | p=2 |
| **Leave-one-out (LOOCV)** | Leave-p-out with p=1: n rounds | Each point is the test once | n=100 → 100 trainings |

![k-fold CV](img/L4_s12.jpg)
*L4 s12*

## 15. Evaluation metrics

### Regression (L2 s45, L4 s2)
| Metric | Formula | Meaning |
|---|---|---|
| MAE | (1/n)Σ\|y − ŷ\| | Average miss, same unit as y, robust to outliers |
| MSE | (1/n)Σ(y − ŷ)² | Squared unit; punishes big misses |
| RMSE | √MSE | Back in the unit of y; still outlier-sensitive |
| R² | 1 − SS_res/SS_tot | Fraction of variance explained; 1 = perfect, 0 = no better than predicting the mean, < 0 = worse than the mean |

Accuracy is **not** used for regression (L2 s45).

### Classification (L4 s14–16)

![Confusion matrix and metrics](img/L4_s14.jpg)
*L4 s14 — FP = Type I error (false alarm). FN = Type II error (miss).*

| Metric | Formula | Question it answers | Example where it matters most |
|---|---|---|---|
| Accuracy | (TP+TN)/(all) | Overall how often right? | Balanced classes only |
| Precision | TP/(TP+FP) | When I say "positive", how often am I right? | Spam filter (a FP loses a real email) |
| Recall / Sensitivity / TPR | TP/(TP+FN) | Of all real positives, how many did I catch? | Cancer screening (an FN misses a patient) |
| Specificity | TN/(TN+FP) | Of all real negatives, how many did I clear? | Drug test of innocent athletes |
| FPR | FP/(TN+FP) = 1 − specificity | How often do I raise a false alarm? | x-axis of ROC |
| F1 | 2TP/(2TP+FP+FN) = harmonic mean of P and R | Balance of P and R | **Imbalanced** classes |

**ROC** = curve of TPR vs FPR as the decision threshold changes. **AUC** = area under it: 1.0 perfect, 0.5 random guessing (diagonal), < 0.5 worse than random (flip the predictions!). AUC does not depend on any single threshold.

![ROC AUC](img/L4_s15.jpg)
*L4 s15 — moving the threshold trades TPR against FPR because the class distributions overlap.*

![AUC values](img/L4_s16.jpg)
*L4 s16 — AUC 0.4 (worse than random), 0.5 (random), 0.6, 0.85.*

## 16. Hyperparameters

**Bookish:** Parameters set by the user, **external** to the model, that control learning and are not changed by training (L4 s17).
**Easy:** Parameters (θ, w) are what the model *learns*. Hyperparameters are the *settings you choose before learning*.
Examples: k in kNN, learning rate α, train-test split ratio, batch size, number of epochs, branches/depth of a tree, number of clusters, λ in regularization. Tune them on the **validation set / CV**, never on the test set.

## 17. Ethics & Responsible ML

| Concept (L4 s18–19) | Bookish | Example |
|---|---|---|
| **Bias** (ethical) | Systematic skew in data/algorithm that favours or harms groups | Hiring model trained mostly on male CVs rates equal women lower |
| **Fairness** | Model treats groups equitably without unjust discrimination | Loan approval rate same for equally creditworthy men and women |
| **Transparency & XAI** | Openness about how a model works + methods explaining individual decisions | Medical AI highlights X-ray regions behind "pneumonia" |
| **Accountability** | Clear human/organizational responsibility for the system's impact | Hospital oversight board reviews AI misdiagnoses |
| **Privacy** | Protect training/user data from exposure or reconstruction | Chatbot strips names and uses differential privacy |

⚠️ Don't mix up **statistical bias** (underfitting, Sec. 7) with **ethical bias** (unfair treatment of groups). A model can have low statistical bias and still be ethically biased, if the training data itself is skewed.

---
# PART B — Formula Problem Banks

Notation: ⟨v⟩ = average of v. log in entropy = log₂. In log-loss, ln (natural log) is used; the base only rescales the loss, so which model wins does not change.

## B1. OLS closed form — b = (⟨xy⟩ − ⟨x⟩⟨y⟩)/(⟨x²⟩ − ⟨x⟩²), a = ⟨y⟩ − b⟨x⟩

**B1.1 (Plug-in)** Fit y = a + bx to x = [1,2,3,4], y = [2,4,5,8].
1. ⟨x⟩ = 10/4 = 2.5, ⟨y⟩ = 19/4 = 4.75
2. ⟨xy⟩ = (2+8+15+32)/4 = 57/4 = 14.25
3. ⟨x²⟩ = (1+4+9+16)/4 = 7.5
4. b = (14.25 − 2.5·4.75)/(7.5 − 2.5²) = (14.25 − 11.875)/1.25 = 2.375/1.25 = 1.9
5. a = 4.75 − 1.9·2.5 = 0
**Final answer: y = 0 + 1.9x**

**B1.2 (Word problem)** Hours studied x = [2,4,6], exam score y = [60,70,85]. Predict the score for 5 hours.
1. ⟨x⟩ = 4, ⟨y⟩ = 215/3 = 71.667
2. ⟨xy⟩ = (120+280+510)/3 = 303.333; ⟨x²⟩ = (4+16+36)/3 = 18.667
3. b = (303.333 − 4·71.667)/(18.667 − 16) = 16.667/2.667 = 6.25
4. a = 71.667 − 6.25·4 = 46.667
5. ŷ(5) = 46.667 + 6.25·5 = 77.92
**Final answer: about 77.9 marks (each extra hour ≈ +6.25 marks)**

**B1.3 (Find the unknown)** Data (0,1), (1,3), (2,k). The OLS slope is 2. Find k and the intercept.
1. ⟨x⟩ = 1, ⟨x²⟩ = 5/3 → denominator = 5/3 − 1 = 2/3
2. ⟨y⟩ = (4+k)/3, ⟨xy⟩ = (0+3+2k)/3
3. Numerator = (3+2k)/3 − (4+k)/3 = (k−1)/3
4. b = [(k−1)/3]/(2/3) = (k−1)/2 = 2 → k = 5
5. a = ⟨y⟩ − b⟨x⟩ = 9/3 − 2 = 1
**Final answer: k = 5, line y = 1 + 2x (all points lie exactly on it)**

**B1.4 (Comparison)** Data (1,2), (2,3), (3,5). Which line has lower SSE: L₁: y = 1 + x, or L₂: y = 1/3 + 1.5x?
1. L₁ predictions 2, 3, 4 → errors 0, 0, 1 → SSE = 1
2. L₂ predictions 1.833, 3.333, 4.833 → errors 0.167, −0.333, 0.167 → SSE = 0.0278+0.1111+0.0278 = 0.1667
3. Check with OLS: ⟨x⟩=2, ⟨y⟩=10/3, ⟨xy⟩=23/3, ⟨x²⟩=14/3 → b = (23/3−20/3)/(14/3−4) = 1.5, a = 10/3 − 3 = 1/3
**Final answer: L₂ (SSE 0.167). It is the OLS line, so no line can beat it on SSE, even though L₁ passes exactly through two points.**

**B1.5 (Conceptual)** If you add 10 to every y, what happens to a and b? If you double every x?
1. +10 to y: ⟨xy⟩ − ⟨x⟩⟨y⟩ is unchanged (covariance doesn't care about shifts) → b same; a = ⟨y⟩+10 − b⟨x⟩ → a + 10
2. Double x: numerator doubles, denominator ×4 → b halves; a = ⟨y⟩ − (b/2)(2⟨x⟩) → a unchanged
**Final answer: shift y → only intercept +10; double x → slope halves, intercept same**

## B2. Normal Equation — β = (XᵀX)⁻¹Xᵀy

**B2.1 (Plug-in)** x = [1,2,3], y = [1,3,5].
1. X = [[1,1],[1,2],[1,3]]
2. XᵀX = [[N, Σx],[Σx, Σx²]] = [[3,6],[6,14]]
3. Xᵀy = [Σy, Σxy] = [9, 1+6+15] = [9, 22]
4. det = 3·14 − 6·6 = 6; (XᵀX)⁻¹ = (1/6)[[14,−6],[−6,3]]
5. β₀ = (14·9 − 6·22)/6 = (126−132)/6 = −1; β₁ = (−6·9 + 3·22)/6 = 12/6 = 2
**Final answer: y = −1 + 2x**

**B2.2 (Dimensions)** 500 examples, 3 features + bias. Sizes of X, XᵀX, Xᵀy, β?
1. X: 500 × 4 (bias column of 1s) 2. XᵀX: 4×4 3. Xᵀy: 4×1 4. β: 4×1
**Final answer: 500×4, 4×4, 4×1, 4×1. The size of the inverted matrix depends on features, not examples.**

**B2.3 (Conceptual / non-invertible)** Features: height in cm and the same height in inches. Why does the normal equation fail?
1. Inch column = 0.3937 × cm column → columns of X are linearly dependent
2. Then XᵀX is singular (det = 0) → no inverse
3. Fix: drop the duplicate feature, use a pseudo-inverse, or add L2 regularization (XᵀX + λI is invertible)
**Final answer: perfectly correlated features make XᵀX non-invertible**

**B2.4 (Comparison)** 1,000,000 features. Normal equation or GD?
1. Normal equation inverts a 10⁶ × 10⁶ matrix: O(n³) ≈ 10¹⁸ operations
2. GD costs about O(n) per step per example
**Final answer: gradient descent (L2 s32)**

## B3. Cost function — J(θ) = (1/2m)Σ(h(x⁽ⁱ⁾) − y⁽ⁱ⁾)²

**B3.1 (Plug-in)** θ₀=1, θ₁=2; data (1,3), (2,4), (3,8).
1. h = 3, 5, 7 2. errors h−y = 0, 1, −1 3. Σ squares = 2 4. J = 2/(2·3)
**Final answer: J = 0.333**

**B3.2 (Comparison)** Same data, θ = (0,2). Better or worse?
1. h = 2, 4, 6 → errors −1, 0, −2 → Σ = 5 → J = 5/6 = 0.833
**Final answer: worse (0.833 > 0.333), so θ=(1,2) fits better**

**B3.3 (Find the unknown)** θ₀ = 0; data (1,3), (2,6). Which θ₁ gives J = 0?
1. Need h = y for every point: θ₁·1 = 3 and θ₁·2 = 6
**Final answer: θ₁ = 3**

**B3.4 (Conceptual)** All errors double. What happens to J? Why the ½?
1. Each squared error ×4 → J ×4
2. ½ cancels the 2 from differentiating the square, so the gradient is a clean (1/m)Σ(h−y)x (L2 s18). It does not move the minimum.
**Final answer: J becomes 4×; the ½ is only for derivative convenience**

## B4. Gradient descent update — θⱼ := θⱼ − α·(1/m)Σ(h − y)xⱼ (Batch) / θⱼ := θⱼ − α(h − y)xⱼ (SGD)

**B4.1 (Batch, univariate)** Data (1,2), (2,4); θ = (0,0); α = 0.1. One BGD step.
1. h = 0, 0 → errors (h−y) = −2, −4
2. ∂J/∂θ₀ = (−2 −4)/2 = −3
3. ∂J/∂θ₁ = (−2·1 + −4·2)/2 = −5
4. θ₀ = 0 − 0.1(−3) = 0.3; θ₁ = 0 − 0.1(−5) = 0.5
**Final answer: θ = (0.3, 0.5)**

**B4.2 (SGD, slide L2 s23)** Samples (x₁,x₂,y): (2,1,5), (3,2,8), (1,1,3). w = (1,0,0), α = 0.1. First two SGD updates.
1. Sample 1: ŷ = 1 + 0·2 + 0·1 = 1; error = 1−5 = −4
2. Δw = −α·err·(1, x₁, x₂) = −0.1·(−4)·(1,2,1) = (0.4, 0.8, 0.4) → w = (1.4, 0.8, 0.4)
3. Sample 2: ŷ = 1.4 + 0.8·3 + 0.4·2 = 4.6; error = −3.4
4. Δw = 0.34·(1,3,2) = (0.34, 1.02, 0.68) → w = (1.74, 1.82, 1.08)
**Final answer: after 2 updates w = (1.74, 1.82, 1.08), matching the slide**

**B4.3 (Batch, same data, slide L2 s25)** One BGD epoch.
1. With w = (1,0,0), every prediction = 1 → errors −4, −7, −2
2. Σerr·1 = −13; Σerr·x₁ = −8−21−2 = −31; Σerr·x₂ = −4−14−2 = −20
3. Averages: −4.333, −10.333, −6.667
4. w = (1,0,0) − 0.1·(−4.333, −10.333, −6.667) = (1.433, 1.033, 0.667)
**Final answer: (1.433, 1.033, 0.667). Only 1 update per epoch, against SGD's 3.**

**B4.4 (Find the unknown α)** θ₁ moved from 2.0 to 1.6 and the gradient was 4. Find α.
1. 1.6 = 2.0 − α·4 → α·4 = 0.4
**Final answer: α = 0.1**

**B4.5 (Conceptual: simultaneous update)** Data (1,2); θ = (0,0); α = 0.1; SGD step. Compare the correct and the wrong order.
1. Correct: error = 0 − 2 = −2 (using old θ) → θ₀ = 0.2, θ₁ = 0 − 0.1(−2)(1) = 0.2
2. Wrong: update θ₀ = 0.2 first, then recompute h = 0.2 → error = −1.8 → θ₁ = 0.18
**Final answer: correct (0.2, 0.2); wrong (0.2, 0.18). The wrong version mixes old and new parameters (L2 s28).**

**B4.6 (Comparison: learning rate)** J(θ) = θ², gradient 2θ, start θ = 1. One step with α = 0.1, 0.5, 1.1.
1. α=0.1: θ = 1 − 0.2 = 0.8 (slow but steady)
2. α=0.5: θ = 1 − 1 = 0 (lands on the minimum)
3. α=1.1: θ = 1 − 2.2 = −1.2; next −1.2 − 1.1(−2.4) = 1.44 → |θ| grows each step
**Final answer: 0.1 converges slowly, 0.5 converges at once, 1.1 overshoots and diverges**

## B5. Sigmoid & decision boundary — h = g(θᵀx) = 1/(1 + e^(−θᵀx)); predict 1 if h ≥ 0.5

**B5.1 (Plug-in)** g(0), g(2), g(−2).
1. g(0) = 1/(1+1) = 0.5 2. g(2) = 1/(1+e⁻²) = 1/1.1353 = 0.881 3. g(−2) = 1 − 0.881 = 0.119
**Final answer: 0.5, 0.881, 0.119 (note g(−z) = 1 − g(z))**

**B5.2 (Word problem)** Tumor model θ₀ = −6, θ₁ = 0.5 (x = size in mm). Classify 10 mm and 14 mm.
1. x=10: z = −6 + 5 = −1 → h = 0.269 < 0.5 → benign
2. x=14: z = −6 + 7 = 1 → h = 0.731 ≥ 0.5 → malignant
**Final answer: 10 mm → benign (26.9%), 14 mm → malignant (73.1%)**

**B5.3 (Find the unknown)** For B5.2, at what size does the prediction flip?
1. h = 0.5 ⇔ z = 0 2. −6 + 0.5x = 0 → x = 12
**Final answer: 12 mm is the decision boundary**

**B5.4 (Two features)** θ = (−3, 1, 1). Boundary? Class of (1,1) and (2,2)?
1. Boundary: −3 + x₁ + x₂ = 0 → x₁ + x₂ = 3 (a straight line)
2. (1,1): z = −1 → h = 0.269 → class 0
3. (2,2): z = 1 → h = 0.731 → class 1
**Final answer: line x₁+x₂=3; (1,1)→0, (2,2)→1**

**B5.5 (Derivative)** g′(z) = g(1−g). Compute at z = 0 and z = 2. Where is learning fastest?
1. z=0: 0.5·0.5 = 0.25 2. z=2: 0.881·0.119 = 0.105
**Final answer: 0.25 (the maximum) vs 0.105. The sigmoid is steepest at z=0 and flattens (saturates) for large |z|.**

## B6. Log-loss / likelihood — J = −(1/m)Σ[y ln h + (1−y) ln(1−h)]

**B6.1 (Plug-in)** y=1 with h=0.9; y=1 with h=0.1.
1. −ln 0.9 = 0.105 2. −ln 0.1 = 2.303
**Final answer: 0.105 (confident and right) vs 2.303 (confident and wrong)**

**B6.2 (Dataset)** y = [1, 0, 1], h = [0.8, 0.3, 0.6]. Compute the likelihood L, the log-likelihood, and J.
1. Per-example probability of the true label: 0.8, (1−0.3)=0.7, 0.6
2. L = 0.8·0.7·0.6 = 0.336
3. ln L = −1.0906
4. J = −ln L / m = 1.0906/3 = 0.3635
**Final answer: L = 0.336, ℓ = −1.091, J = 0.364. Maximizing L = minimizing J.**

**B6.3 (Comparison)** Model A gives h = 0.6 to a y=1 example. Model B gives h = 0.99 to a y=0 example. Which is penalized more?
1. A: −ln 0.6 = 0.511
2. B: −ln(1 − 0.99) = −ln 0.01 = 4.605
**Final answer: B, about 9× more. Log-loss punishes confident mistakes hardest.**

**B6.4 (Conceptual: vs MSE)** For B's mistake, compare the squared error with the log-loss.
1. Squared error = (0.99 − 0)² = 0.98 (capped at 1)
2. Log-loss = 4.605 (→ ∞ as h → 1)
**Final answer: MSE barely reacts to confident wrong answers and is non-convex with the sigmoid. Log-loss is convex and has a strong gradient, so it is the right choice (L2 s40–41).**

## B7. Regularized cost — L1: +λΣ|w|, L2: +λΣw², Elastic: +λ₁Σ|w| + λ₂Σw²

**B7.1 (Plug-in)** Error term = 2.0, w = (2, −1, 3), λ = 0.5. Lasso and Ridge cost?
1. Σ|w| = 6 → Lasso = 2 + 0.5·6 = 5.0
2. Σw² = 4+1+9 = 14 → Ridge = 2 + 0.5·14 = 9.0
**Final answer: Lasso 5.0, Ridge 9.0**

**B7.2 (Elastic Net)** Same, λ₁ = 0.2, λ₂ = 0.1.
1. 2 + 0.2·6 + 0.1·14 = 2 + 1.2 + 1.4
**Final answer: 4.6**

**B7.3 (Comparison)** Model A: error 1.0, w = (4, −3). Model B: error 1.5, w = (1, 1). Use Ridge with λ = 0 and λ = 0.1.
1. λ=0: A = 1.0, B = 1.5 → A wins
2. λ=0.1: A = 1 + 0.1·25 = 3.5; B = 1.5 + 0.1·2 = 1.7 → B wins
**Final answer: without regularization the big-weight model A wins; with λ=0.1 the simpler model B wins**

**B7.4 (Find the unknown λ)** Same models. At what λ do they tie?
1. 1 + 25λ = 1.5 + 2λ → 23λ = 0.5
**Final answer: λ ≈ 0.0217. Above it, prefer B.**

## B8. Autoregression — Xₜ = c + φ₁Xₜ₋₁ + … + φₚXₜ₋ₚ

**B8.1 (AR(1) plug-in)** c=2, φ=0.5, Xₜ₋₁=10.
1. Xₜ = 2 + 0.5·10 **Final answer: 7**

**B8.2 (AR(2), two steps)** c=1, φ₁=0.6, φ₂=0.3, X₁=8, X₂=10. Forecast X₃ and X₄.
1. X₃ = 1 + 0.6·10 + 0.3·8 = 1 + 6 + 2.4 = 9.4
2. X₄ = 1 + 0.6·9.4 + 0.3·10 = 1 + 5.64 + 3 = 9.64
**Final answer: X₃ = 9.4, X₄ = 9.64 (X₄ uses the forecast X₃)**

**B8.3 (Find the unknown)** AR(1) with c = 0: series goes 20 → 16 (no noise). φ?
1. 16 = φ·20 **Final answer: φ = 0.8**

**B8.4 (Conceptual)** AR(1), c=2, φ=0.5. Where does the series settle? What if φ = 1.2?
1. Steady state μ = c + φμ → μ = c/(1−φ) = 2/0.5 = 4
2. φ = 1.2: each step multiplies by 1.2 → explodes, no stable mean
**Final answer: settles at 4; with |φ|>1 it diverges**

## B9. Entropy — E = −Σ pᵢ log₂ pᵢ

**B9.1 (Slide L3 s9)** 2 red, 2 green, 4 blue.
1. p = 1/4, 1/4, 1/2 2. E = −[¼(−2) + ¼(−2) + ½(−1)] = 0.5 + 0.5 + 0.5
**Final answer: 1.5 bits**

**B9.2 (Plug-in)** 9 Yes, 5 No.
1. p = 9/14 = 0.643, 5/14 = 0.357
2. −0.643·log₂0.643 = 0.410; −0.357·log₂0.357 = 0.530
**Final answer: 0.940**

**B9.3 (Comparison)** Node A [8+, 2−] vs node B [6+, 4−]. Which is purer?
1. A: −0.8log₂0.8 − 0.2log₂0.2 = 0.258 + 0.464 = 0.722
2. B: −0.6log₂0.6 − 0.4log₂0.4 = 0.442 + 0.529 = 0.971
**Final answer: A is purer (lower entropy)**

**B9.4 (Conceptual / max)** Max entropy for 2 classes? For 4 classes? A pure node?
1. 2 equal classes: log₂2 = 1 2. 4 equal classes: log₂4 = 2 3. Pure: −1·log₂1 = 0
**Final answer: 1, 2, 0. "Entropy ≤ 1" is true only for two classes.**

**B9.5 (Find the unknown)** A 2-class node of 10 samples has entropy exactly 1. Composition?
1. Entropy 1 for two classes only when p = 0.5
**Final answer: 5 and 5**

## B10. Information Gain — Gain(S,A) = E(S) − Σ(|Sᵥ|/|S|)E(Sᵥ)

![Color split](img/L3_s15.jpg)
*L3 s15*

**B10.1 (Slide: Color)** Mushrooms: 3+, 4− overall. Yellow [1+, 3−], Green [2+, 1−].
1. E(S) = −(3/7)log₂(3/7) − (4/7)log₂(4/7) = 0.985
2. E(Yellow) = 0.811; E(Green) = 0.918
3. Weighted = (4/7)0.811 + (3/7)0.918 = 0.464 + 0.393 = 0.857
4. Gain = 0.985 − 0.857
**Final answer: 0.128**

**B10.2 (Slide: Size)** Small [3+, 1−], Large [0+, 3−].
1. E(Small) = 0.811; E(Large) = 0
2. Gain = 0.985 − (4/7)(0.811) − (3/7)(0) = 0.985 − 0.464
**Final answer: 0.521 → Size becomes the root (highest)**

**B10.3 (Comparison: choose the root)** Use the 10-day "Play?" table of L3 s4 (5 Yes, 5 No). Gains for Weather, Wind, Humidity?
1. E(S) = 1
2. Weather: Sunny {1,3,8} = [1+,2−] E=0.918; Cloudy {2,4,9} = [3+] E=0; Rainy {5,6,7,10} = [1+,3−] E=0.811
   Weighted = 0.3·0.918 + 0 + 0.4·0.811 = 0.600 → Gain = 0.400
3. Wind: Weak {1,2,7,9} = [3+,1−] 0.811; Strong {3,4,5,6,8,10} = [2+,4−] 0.918
   Weighted = 0.4·0.811 + 0.6·0.918 = 0.876 → Gain = 0.125
4. Humidity: High {1,2,4,5,7,8,10} = [3+,4−] 0.985; Normal {3,6,9} = [2+,1−] 0.918
   Weighted = 0.7·0.985 + 0.3·0.918 = 0.965 → Gain = 0.035
**Final answer: Weather (0.400) is the root, and Cloudy becomes a pure "Yes" leaf**

![Second-level split](img/L3_s19.jpg)
*L3 s19*

**B10.4 (Second level, slide L3 s19)** Subset Small = rows {1,5,6,7} = [3+,1−]. Gain of Color inside it?
1. E(S₁) = 0.811
2. Yellow {1,7} = [1+,1−] → E = 1; Green {5,6} = [2+] → E = 0
3. Gain = 0.811 − (2/4)(1) − (2/4)(0)
**Final answer: 0.311 (Shape gives the same, so either can be chosen)**

**B10.5 (Conceptual trap: ID attribute)** In B10.3, compute the gain of the "Day" column (1–10). Should it be the root?
1. Each Day value has 1 sample → every child is pure → weighted child entropy = 0
2. Gain = 1 − 0 = 1 (the maximum possible)
**Final answer: gain = 1, but it is useless. It memorizes rows and cannot classify day 11. Plain information gain favours attributes with many distinct values, so ID-like columns must be dropped.**

## B11. Min-max normalization — x̄ = (x − min)/(max − min)

**B11.1 (Slide L4 s6)** Age 35, min 27, max 48.
1. (35−27)/(48−27) = 8/21 **Final answer: 0.381**

**B11.2 (Plug-in)** Salary 62,000, min 47,000, max 78,000.
1. 15,000/31,000 **Final answer: 0.484**

**B11.3 (Find the unknown)** Normalized value 0.25, min 10, max 50. Original x?
1. 0.25 = (x−10)/40 → x − 10 = 10 **Final answer: x = 20**

**B11.4 (Comparison: outlier)** Values [10, 12, 14, 1000]. Normalize 14.
1. (14−10)/(1000−10) = 4/990 = 0.004
**Final answer: 0.004. One outlier crushes all normal values near 0, so prefer standardization (or remove the outlier).**

**B11.5 (Range [−1,1])** x' = 2(x−min)/(max−min) − 1 for age 35 (min 27, max 48).
1. 2·0.381 − 1 **Final answer: −0.238**

## B12. Standardization — z = (x − μ)/σ

**B12.1 (Plug-in)** Data [2,4,4,4,5,5,7,9]. z of 9 and of 2.
1. μ = 40/8 = 5 2. σ² = (9+1+1+1+0+0+4+16)/8 = 4 → σ = 2
3. z(9) = 4/2 = 2; z(2) = −3/2 = −1.5
**Final answer: 2 and −1.5**

**B12.2 (Find the unknown)** μ = 70, σ = 8, z = −1.5. Raw score?
1. x = μ + zσ = 70 − 12 **Final answer: 58**

**B12.3 (Comparison)** A scores 85 in a class with μ=75, σ=5. B scores 90 with μ=80, σ=10. Who did relatively better?
1. z_A = 10/5 = 2 2. z_B = 10/10 = 1
**Final answer: A (2 SDs above the mean against 1)**

**B12.4 (Conceptual)** After standardizing, what are the new mean and SD? What is z of a value equal to the mean?
**Final answer: mean 0, SD 1; z = 0. (It is NOT bounded to [0,1]; z can be any real number.)**

## B13. Mean imputation — x̂ = (1/N)Σx (over known values)

**B13.1 (Plug-in)** [3, ?, 5, 8, 4]. **Steps:** mean of known = 20/4 = 5. **Final answer: fill 5**

**B13.2 (Word)** Ages [25, ?, 35, ?, 30]. **Steps:** 90/3 = 30. **Final answer: both blanks = 30**

**B13.3 (Conceptual: side effect)** For B13.1, compare the variance of the known values with the variance after imputing.
1. Known values 3,5,8,4: mean 5, var = (4+0+9+1)/4 = 3.5
2. After imputing: 3,5,5,8,4: var = (4+0+0+9+1)/5 = 2.8
**Final answer: the mean stays 5 but the variance shrinks (3.5 → 2.8). Mean imputation makes data look less spread out than it really is.**

**B13.4 (Comparison)** Feature range [0,1]. When would you impute −1 instead of the mean?
**Final answer: when "missing" itself may carry information (e.g. a customer skipped the income field). An out-of-range value lets the model treat "missing" as its own signal (L4 s9).**

## B14. Regression metrics — MAE, MSE, RMSE, R² = 1 − SS_res/SS_tot

**B14.1 (Plug-in)** y = [3,5,2,7], ŷ = [2.5,5,4,8].
1. errors y−ŷ = 0.5, 0, −2, −1
2. MAE = (0.5+0+2+1)/4 = 0.875
3. MSE = (0.25+0+4+1)/4 = 1.3125
4. RMSE = √1.3125 = 1.146
5. ⟨y⟩ = 4.25; SS_tot = 1.5625+0.5625+5.0625+7.5625 = 14.75; SS_res = 5.25
6. R² = 1 − 5.25/14.75 = 0.644
**Final answer: MAE 0.875, MSE 1.313, RMSE 1.146, R² 0.644**

**B14.2 (Comparison: outliers)** Model A errors [1,1,1,1]; Model B errors [0,0,0,4].
1. MAE: A = 1, B = 1
2. MSE: A = 1, B = 16/4 = 4 → RMSE: A = 1, B = 2
**Final answer: MAE calls them equal; MSE/RMSE say B is worse because of its one big miss**

**B14.3 (Find the unknown)** n = 4, RMSE = 3. SSE?
1. MSE = 9 2. SSE = 9·4 **Final answer: 36**

**B14.4 (Conceptual: negative R²)** y = [1,2,3]; a model always predicts 10.
1. SS_res = 81+64+49 = 194 2. SS_tot = 1+0+1 = 2 3. R² = 1 − 97
**Final answer: R² = −96. Negative R² means worse than simply predicting the mean.**

## B15. Classification metrics — confusion matrix

**B15.1 (Plug-in)** TP=40, FP=10, FN=20, TN=130.
1. Accuracy = 170/200 = 0.85
2. Precision = 40/50 = 0.80
3. Recall = 40/60 = 0.667
4. Specificity = 130/140 = 0.929; FPR = 10/140 = 0.071
5. F1 = 80/(80+10+20) = 0.727
**Final answer: Acc 0.85, P 0.80, R 0.667, Spec 0.929, FPR 0.071, F1 0.727**

**B15.2 (Word: imbalanced trap)** 1000 patients, 10 have the disease. The model says "healthy" for everyone.
1. TP=0, FN=10, FP=0, TN=990
2. Accuracy = 990/1000 = 0.99
3. Recall = 0/10 = 0; F1 = 0
**Final answer: 99% accuracy but it catches zero sick patients. Use recall/F1/AUC on imbalanced data.**

**B15.3 (Find the unknown)** TP = 30, precision 0.75, recall 0.6. Find FP and FN.
1. 30/(30+FP) = 0.75 → FP = 10
2. 30/(30+FN) = 0.6 → FN = 20
**Final answer: FP = 10, FN = 20**

**B15.4 (Comparison: cancer screening)** A: TP 90, FN 10, FP 90, TN 810. B: TP 60, FN 40, FP 10, TN 890.
1. A: Acc 0.90, P 0.50, R 0.90, F1 = 180/280 = 0.643
2. B: Acc 0.95, P 0.857, R 0.60, F1 = 120/170 = 0.706
**Final answer: B wins on accuracy and F1, but for cancer screening choose A. Missing 40 cancers (FN) is far worse than 90 extra follow-up tests (FP).**

**B15.5 (Conceptual: threshold)** The threshold drops from 0.5 to 0.3. What happens to TP, FP, recall, precision?
**Final answer: more points are called positive → TP↑ and FP↑ → recall (TPR)↑, FPR↑, precision usually ↓. This is one move along the ROC curve.**

**B15.6 (AUC reading)** AUC = 0.5, 0.85, and 0.3. Meaning?
**Final answer: 0.5 = random guessing; 0.85 = ranks a random positive above a random negative 85% of the time; 0.3 = worse than random, so flipping the predictions gives AUC 0.7.**

## B16. Cross-validation error — CV = (ε₁ + … + εₖ)/k

**B16.1 (Plug-in)** 5-fold errors 0.12, 0.10, 0.15, 0.11, 0.12. **Steps:** sum 0.60 / 5. **Final answer: 0.12**

**B16.2 (Word)** 1000 examples, 10-fold. Size of each training and validation part? How many models are trained?
**Final answer: train 900, validate 100, 10 models**

**B16.3 (LOOCV)** n = 100. How many trainings, each on how many points?
**Final answer: 100 trainings × 99 points (expensive, but nearly all data is used each time)**

**B16.4 (Comparison)** Model A CV error 0.12, Model B 0.09; A's training error 0.02, B's 0.08. Which to pick, and what next?
1. Pick by CV error (unseen data) → B
2. A's big gap (0.02 vs 0.12) → overfitting
3. Retrain B on all training data, then evaluate **once** on the test set
**Final answer: B**

---
# PART C — Conceptual & Scenario Q&A

Answers are 3–4 lines, the way your quiz expects. **🕳 Gap** marks the misconception the question is built to catch. Cover the answer, say yours out loud, then check.

### C1. Regression & linear regression

**Q1.** A friend says "regression means predicting the future." Your model predicts a house's price *today* from its size. Is that regression? What *exactly* makes a problem regression?
**A.** Yes. Regression means the **target is continuous** (a real number), not that it is about the future. Predicting price, temperature or height is regression. Predicting a label (spam/not spam) is classification, even if it is about the future.
🕳 Gap: confusing "regression" with "forecasting".

**Q2.** Why is linear regression called *parametric* while a decision tree is *non-parametric*?
**A.** Linear regression has a fixed number of parameters (n+1 weights) set by the model form, however much data you add. A decision tree's size (number of nodes and rules) grows with the data, and its shape is not fixed in advance.

**Q3.** OLS minimizes the *vertical* distances from the points to the line, not the perpendicular ones. Why vertical?
**A.** We predict y from x, so the error we care about is in y: y − ŷ at a given x. x is treated as known, with no error. Perpendicular distance would mix errors in x and y, which is a different problem.

**Q4.** Your model is h(x) = θ₀ + θ₁x + θ₂x² + θ₃x³. Your friend says, "That's not linear regression, it's a curve!" Who is right?
**A.** It is still **linear regression**: it is linear in the **parameters** θ. x², x³ are just extra features. "Linear" refers to how θ enters the model, not to the shape of the curve. That's why the same normal equation and GD still work.
🕳 Gap: "linear" = straight line.

**Q5.** In the update for θ₀ you use (h − y), but for θ₁ you use (h − y)·x. In plain words, why does θ₁ care about x?
**A.** θ₀ shifts the whole line up or down, so only the **average error** matters. θ₁ tilts the line, and a tilt changes predictions most where x is large. So errors at large x get more weight: under-predicting at large x → increase the slope (L2 s15).

**Q6.** All your predictions are on average 5 units too high, but the trend is right. Which parameter does GD mainly change, and in which direction?
**A.** The intercept θ₀ **decreases**. ∂J/∂θ₀ = average(h − y) = +5 > 0, so θ₀ := θ₀ − α(+5) goes down. The slope gradient is small if the error is the same for all x.

**Q7.** You fit linear regression on 3 points and get training MSE = 0. Your teammate is thrilled. Should you be?
**A.** Not necessarily. With very few points (or as many parameters as points) a model can pass through every point while memorizing noise. Zero training error says nothing about unseen data. Check the validation/CV error.

### C2. Normal equation vs Gradient Descent

**Q8.** You have 50 features and 10,000 rows. Normal equation or GD? What if you have 200,000 features?
**A.** 50 features: normal equation. Inverting a 51×51 matrix is cheap, needs no α and gives the exact answer in one step. 200,000 features: GD. Inverting a 200k×200k matrix is O(n³) and too slow or memory-heavy (L2 s32).
🕳 Gap: the cost of the normal equation depends on the number of **features**, not rows.

**Q9.** Your dataset has "temperature in °C" and "temperature in °F" as two features. What breaks in the normal equation, and why?
**A.** °F = 1.8·°C + 32, so the columns are linearly dependent. XᵀX becomes singular, with no inverse. Remove one column, use the pseudo-inverse, or add L2 regularization.

**Q10.** Why can't we use the normal equation to minimize MAE?
**A.** The normal equation comes from setting the derivative of the **squared** error to zero, which gives linear equations. |y − f(x)| is not differentiable at 0, and its "derivative = 0" equations have no such closed form. You need iterative or other optimization (L2 s32).

### C3. Gradient descent variants & learning rate

**Q11.** Your loss goes 10 → 25 → 70 → 300 over iterations. What is the most likely cause, and the fix?
**A.** The learning rate α is **too large**. Each step overshoots the minimum and lands higher on the other side, so it diverges. Reduce α, for example by ×10.

**Q12.** Your loss goes 10 → 9.99 → 9.98 → 9.97… after 1000 iterations. Diagnosis?
**A.** α is **too small**, so it converges painfully slowly. Increase α gradually while checking that the loss still decreases. Another possibility: the features are unscaled, which makes the surface a long narrow valley.

**Q13.** In SGD, the loss curve zig-zags up and down instead of dropping smoothly. Your friend thinks the code is broken. Is it?
**A.** Probably not. SGD updates using **one** example at a time, so each step follows that example's gradient, which can point in a slightly wrong direction for the whole set. The path is noisy, but it trends toward the minimum, and we care about reaching it fast, not about the path (L2 s22).

**Q14.** Why must you shuffle the data before running SGD?
**A.** If the data is sorted (all class-0 first, or sorted by price), consecutive updates all pull in the same biased direction and the model swings with the ordering. Shuffling makes each example a fair random sample of the gradient.

**Q15.** In one epoch on 1,000 examples, how many parameter updates do BGD, SGD and mini-batch (b = 100) make?
**A.** BGD: 1. SGD: 1,000. Mini-batch: 10. This is why on the slides SGD's loss after epoch 1 (5.04) is much lower than BGD's (23.0) (L2 s27).
🕳 Gap: mixing up "epoch" and "iteration".

**Q16.** If BGD makes fewer updates, why would anyone use it over SGD?
**A.** Each BGD step uses the **exact** gradient of the full cost, so it moves smoothly and stably toward the minimum (on the slides it ends lower: 0.0021 vs 0.2364). SGD is cheaper per step and better for huge or streaming data. Mini-batch is the practical middle ground.

**Q17.** A student updates θ₀ first and then uses the new θ₀ to compute θ₁'s gradient. Results look "almost the same." Why is it still wrong?
**A.** The gradient must be computed at **one point** (the old θ). Mixing new θ₀ and old θ₁ computes θ₁'s gradient at a different point, so you are no longer doing gradient descent on J. Use temp variables and assign together (L2 s28).

**Q18.** Can gradient descent for linear regression with MSE get stuck in a local minimum?
**A.** No. The MSE cost for linear regression is **convex** (bowl-shaped), so the only minimum is the global one. The local-minimum risk appears when MSE is combined with a non-linear model like the sigmoid (L2 s40).

### C4. Loss functions

**Q19.** Predicting delivery times: most errors are 2–3 minutes, but a few deliveries were 3 hours late due to strikes. MSE or MAE for training? Why?
**A.** **MAE.** MSE squares errors, so a 180-minute error contributes 32,400 and drags the whole line toward those rare outliers. MAE grows linearly and is robust to outliers.

**Q20.** Predicting the dose of a medicine: a big error is dangerous, a small one is harmless. MSE or MAE?
**A.** **MSE.** It punishes large errors much more (error 10 → 100), so the model works hardest to avoid big misses. The choice of loss defines what "good" means for the optimizer (L2 s29).

### C5. Logistic regression

**Q21.** Logistic regression has "regression" in its name. Is it regression or classification? Then why the name?
**A.** It is **classification**. It outputs P(y=1|x) and thresholds it to a class. The name comes from regressing the **log-odds**, log(p/(1−p)) = θᵀx, which is a linear function. So it does regression internally, but its job is classifying.

**Q22.** Why not just use linear regression with a 0.5 threshold for spam detection?
**A.** (1) Outputs aren't probabilities: they can be −3 or 7. (2) One extreme point (a very spammy email) tilts the line and **shifts the 0.5 threshold**, misclassifying ordinary emails (L2 s36). The sigmoid bounds outputs to (0,1) and limits the influence of extreme points.

**Q23.** A logistic model outputs 0.73 for an email. What does 0.73 mean, exactly?
**A.** The model estimates P(spam | email features) = 0.73. With threshold 0.5 it is classified spam. It is **not** "73% of the words are spammy" or "73% accurate". It is a probability for this one email.

**Q24.** Logistic regression uses a non-linear sigmoid. Is its decision boundary curved?
**A.** No, it is **linear**. h ≥ 0.5 ⇔ θᵀx ≥ 0, which is a straight line (a hyperplane). The sigmoid only maps distance from the line into a probability. For a curved boundary, add polynomial features (x₁², x₁x₂).
🕳 Gap: "sigmoid is non-linear so the boundary is curved."

**Q25.** Why don't we train logistic regression with MSE?
**A.** Putting the sigmoid inside MSE makes J(θ) **non-convex** (many local minima), so GD may get stuck. Log-loss (cross-entropy) is convex for logistic regression and comes from maximum likelihood (L2 s40–42).

**Q26.** True label y = 1. Model A predicts 0.45, Model B predicts 0.01. Both are "wrong" at threshold 0.5. Does log-loss treat them the same?
**A.** No. A: −ln 0.45 ≈ 0.80. B: −ln 0.01 ≈ 4.6. Log-loss punishes **confident** wrong predictions far more, and the cost → ∞ as h → 0 when y = 1 (L2 s41). Accuracy would count both as one mistake.

**Q27.** What does "maximum likelihood" mean in one sentence, and how is it linked to minimizing log-loss?
**A.** Choose θ so that the labels we actually observed are as **probable as possible** under the model: L = Π h^y(1−h)^(1−y). Taking the log turns the product into a sum. Maximizing log-likelihood = minimizing its negative = minimizing log-loss.

**Q28.** Your model's sigmoid input z is around ±15 for most points. Why might learning become very slow? (hint: g′)
**A.** g′(z) = g(z)(1−g(z)) ≈ 0 when |z| is large, because the sigmoid is flat (saturated) there. Gradients flowing through the sigmoid become tiny. Scaling features and keeping weights small (regularization) helps keep z in the useful range.

### C6. Bias–variance, under/overfitting

**Q29.** Training error 2%, validation error 25%. Name the problem, its bias/variance state, and two fixes.
**A.** **Overfitting**: low bias, **high variance**. The model memorized the training data. Fixes: regularize (increase λ), get more data, simplify the model (lower polynomial degree, shallower tree), and use CV to choose complexity (L4 s13).

**Q30.** Training error 30%, validation error 31%. Diagnosis and fixes? Would more data help?
**A.** **Underfitting**: high bias, low variance. The model is too simple. Fixes: more or better features, a more complex model, lower λ, train longer. More data will **not** help much: a straight line stays a straight line however many points you add.
🕳 Gap: "more data always helps."

**Q31.** Why is a small gap between training and test error not automatically good?
**A.** Both errors can be small together (good fit) or **large** together (underfit). The gap shows variance. The level of the training error shows bias. Look at both.

**Q32.** You increase polynomial degree from 1 to 15. Sketch in words what happens to training error and test error.
**A.** Training error keeps falling, since more flexibility always fits the training data better. Test error falls at first (bias drops), reaches a minimum at the "just right" degree, then rises (variance grows). That is the U-shaped curve (L2 s47).

**Q33.** "Bias" in the bias–variance trade-off and "bias" in ML ethics: same thing?
**A.** No. **Statistical bias** = systematic error from an overly simple model (underfitting). **Ethical bias** = systematic unfair treatment of groups, often from skewed data (L4 s18). A flexible, low-statistical-bias model trained on biased hiring data can be very ethically biased.

### C7. Regularization

**Q34.** You have 500 features and suspect only ~20 matter. Lasso or Ridge? Why?
**A.** **Lasso (L1).** The |w| penalty pushes unhelpful weights to **exactly zero**, so it performs feature selection and leaves a sparse, explainable model. Ridge only shrinks weights toward zero, so all 500 stay in.

**Q35.** Features "house area" and "number of rooms" are highly correlated. Lasso keeps one and zeroes the other at random-ish. What would Ridge or Elastic Net do?
**A.** Ridge (L2) spreads weight **across** correlated features and shrinks them together, which is more stable. Elastic Net combines both: some sparsity from L1 plus L2's stability with correlated groups.

**Q36.** You set λ = 10⁶ in Ridge. What will the model look like, and is that overfitting or underfitting?
**A.** The penalty dominates, so all weights (except the unpenalized bias) go to ≈ 0 and the model predicts ≈ a constant. That is **underfitting**, with high bias. λ is a hyperparameter you tune with validation/CV.

**Q37.** Why doesn't regularization usually penalize θ₀ (the bias/intercept)?
**A.** θ₀ only shifts predictions up or down. It doesn't make the curve wiggly or more complex. Penalizing it would pull predictions toward 0 for no reason (for example house prices toward $0), which adds bias without reducing variance.

### C8. Autoregression

**Q38.** How is an AR model different from ordinary linear regression? Is it still supervised?
**A.** In AR, the "features" are the **series' own past values** (Xₜ₋₁, …, Xₜ₋ₚ), not other variables. It is still a linear regression trained in a supervised way: past values are inputs, the next value is the label.

**Q39.** Your AR(1) has φ = 0.95 versus another with φ = 0.2. Which "remembers" the past longer?
**A.** φ = 0.95. Each step keeps 95% of the previous value, so a shock fades slowly. With φ = 0.2 a shock is mostly gone after one step. With |φ| ≥ 1 the series doesn't settle at all.

### C9. Decision trees, entropy, information gain

**Q40.** A node has entropy 0. Should the tree keep splitting it? Why?
**A.** No. Entropy 0 means the node is **pure**: all samples have the same class, so it becomes a leaf. Any further split gains nothing.

**Q41.** The slides say "entropy 1 is good for learning, entropy 0 is useless." Isn't low entropy the goal? Resolve this.
**A.** Both are true, at different places. The **target in the raw dataset** needs variety: if all labels are "Yes" there is nothing to learn. **Inside the tree**, we want splits that drive child nodes toward entropy 0 (pure leaves). High entropy before → low entropy after = high information gain.
🕳 Gap: a classic confusing line on L3 s10.

**Q42.** Attribute A splits into children with entropies 0.2 (2 samples) and 0.9 (98 samples). Attribute B gives 0.5 and 0.5 (50 each). Which has higher gain, without a calculator?
**A.** Weighted child entropy: A ≈ 0.02·0.2 + 0.98·0.9 ≈ 0.886; B = 0.5. B leaves much less impurity, so **B has higher gain**. The tiny pure-ish child of A barely matters because entropy is **weighted by child size**.
🕳 Gap: forgetting the |Sᵥ|/|S| weights.

**Q43.** A "Customer ID" column gives information gain = 1.0 (the maximum). Why must you not split on it?
**A.** Each ID is unique, so every child holds one sample and is trivially pure. That is pure memorization. It can't classify a new ID and generalizes 0%. Information gain is biased toward many-valued attributes, so drop ID-like columns.

**Q44.** Two different trees classify the training data perfectly. ID3 might build the smaller one. Why prefer the smaller tree?
**A.** A smaller tree uses fewer, more general rules, so it has lower variance and is less likely to fit noise (Occam's razor). The same Boolean function can be drawn by many trees (L3 s6), and greedy max-gain splitting tends to find short ones.

**Q45.** Why is ID3 called "greedy," and what can that cost?
**A.** At each node it picks the attribute with the best gain **right now** and never revisits the choice. It is fast, but it can miss a better overall tree. For example, XOR: neither A nor B alone gives any gain at the root, though together they solve it perfectly.

**Q46.** Your decision tree is 25 levels deep, 100% training accuracy, 68% test accuracy. What's happening and what do you change?
**A.** Overfitting (high variance): deep trees create very specific rules for noise. Limit max depth or min samples per leaf, prune the tree, or get more data. Tree depth/branches is a **hyperparameter** (L4 s17).

**Q47.** Can a decision tree do regression? How would a leaf "predict" a house price?
**A.** Yes (regression tree, L3 s21). Each leaf stores a number, usually the **average target** of the training samples in that leaf. Splits are chosen to reduce variance/MSE instead of entropy.

**Q48.** ID3 uses entropy. CART commonly uses Gini impurity. For a 50/50 node and a pure node, what are their values, and do they rank splits similarly?
**A.** 50/50: entropy 1, Gini 1 − (0.25+0.25) = 0.5. Pure node: both 0. Both are 0 at purity and maximal at an even mix, so they usually pick the same or similar splits. Gini is a bit cheaper to compute (no log).

### C10. Feature engineering

**Q49.** You encode city as Dhaka = 1, Chittagong = 2, Sylhet = 3 and feed it to linear regression. What's wrong?
**A.** The integers invent an **order and a distance**: Sylhet becomes "3× Dhaka" and Chittagong "halfway". A linear model will use that fake structure. Use **one-hot encoding**, since cities have no natural order (L4 s4).

**Q50.** When would you deliberately **bin** a perfectly good numeric feature like age?
**A.** When the effect isn't linear but jumps by range (children, adults and seniors behave differently), when values are noisy, or when you want robustness to outliers. Binning lets a linear model learn a separate effect per range (L4 s5).

**Q51.** Features: income (10,000–2,000,000) and age (18–80). Gradient descent zig-zags and converges slowly. Why, and what fixes it?
**A.** Very different scales make the cost surface a long, narrow valley, so one learning rate is too big for one direction and too small for the other. **Normalize or standardize** the features so they are on comparable scales, then GD converges faster.

**Q52.** Normalization or standardization when your data has a few extreme outliers?
**A.** **Standardization** (z-score). Min-max uses max and min, so one outlier squashes all normal values into a tiny range (Bank B11.4). z-score is less distorted, though outliers still affect μ and σ.

**Q53.** You compute μ and σ for standardization on the **whole** dataset before splitting into train and test. What's the subtle mistake?
**A.** **Data leakage.** Test-set information has leaked into training through μ and σ, so the test score is optimistic. Compute μ, σ (or min, max) on the training set only, then apply them to validation and test.

### C11. Train/validation/test & cross-validation

**Q54.** You tried 30 hyperparameter settings and picked the best by **test** accuracy (92%). Why is 92% not a trustworthy estimate?
**A.** You used the test set to make choices, so it has become a validation set. The 92% is optimistically biased toward that specific test data. Tune on validation/CV, and touch the test set **once** at the end (L4 s11).

**Q55.** You have only 200 labelled examples. Why is k-fold CV better than a single 80/20 split here?
**A.** One 40-example validation set gives a noisy estimate that depends on which 40 were chosen. k-fold lets **every** example be validated once and averages k errors, which gives a more reliable estimate and uses the scarce data better (L4 s12).

**Q56.** Why not always use leave-one-out CV, since it uses the most training data?
**A.** It needs n separate trainings (n = 100,000 → 100,000 fits), which is computationally expensive. k = 5 or 10 usually gives a good enough estimate at a fraction of the cost.

### C12. Evaluation metrics

**Q57.** A fraud detector has 99.8% accuracy on data where 0.2% of transactions are fraud. Your manager is impressed. What do you check first, and why?
**A.** Check **recall** (and precision/F1) for the fraud class. A model that says "never fraud" also gets 99.8% accuracy with recall 0. On imbalanced data, accuracy hides the minority class.

**Q58.** Spam filter vs cancer screening: in which one do you prioritize precision, and in which recall? Explain via FP and FN.
**A.** **Spam → precision.** A false positive sends a real email (job offer) to spam, which is costly. **Cancer → recall.** A false negative sends a sick patient home, which is dangerous, while a false positive only means an extra test. Match the metric to the costlier error.

**Q59.** Model A: precision 0.95, recall 0.10. Model B: precision 0.60, recall 0.60. Arithmetic means are 0.525 and 0.60. Compute F1 and explain why F1 uses the harmonic mean.
**A.** F1(A) = 2·0.95·0.10/(1.05) ≈ 0.18. F1(B) = 0.60. The harmonic mean is dragged down by the **smaller** value, so a model can't hide a terrible recall behind a great precision. F1 is high only when both are good.

**Q60.** Model X has AUC 0.92 and Model Y has AUC 0.75. Your colleague says, "X will have higher accuracy at threshold 0.5." Is that guaranteed? What does AUC really measure?
**A.** Not guaranteed. AUC summarizes performance across **all** thresholds: how well the model ranks positives above negatives (TPR vs FPR). At one particular threshold, Y could still score higher accuracy. AUC 0.5 = random and 1.0 = perfect separation (L4 s15–16).

**Q61.** Lowering the decision threshold from 0.5 to 0.2: which way do TPR and FPR move on the ROC curve, and why can't you raise TPR for free?
**A.** Both **increase**, so you move up and to the right on the ROC curve. The positive and negative score distributions overlap (L4 s15). Pulling the threshold left catches more real positives but also more negatives inside the overlap region.

**Q62.** Your regression model's R² on the test set is −0.3. What does this tell you?
**A.** The model is **worse than just predicting the mean** of y for everyone. Something is badly wrong: severe overfitting, a bug, data leakage in reverse, or a distribution shift between training and test.

### C13. Hyperparameters, model choice, ethics

**Q63.** Classify each as parameter or hyperparameter: θ₁ in linear regression, α, λ, the max tree depth, the split threshold "weight > 80" in a learned tree, k in k-fold.
**A.** Parameters (learned from data): θ₁, and the tree's split threshold "weight > 80". Hyperparameters (set by you before training): α, λ, max depth, k. Test: does the training algorithm change it? If yes, it is a parameter.
🕳 Gap: tree split thresholds are learned, but depth is chosen.

**Q64.** A bank must explain every loan rejection to customers and regulators. A deep neural net is 2% more accurate than logistic regression. Which do you deploy?
**A.** Probably **logistic regression** (or a shallow tree). Explainability is an explicit selection criterion (L4 s10), and transparency/accountability are legal and ethical requirements (L4 s19). Each weight shows how a feature pushed the decision.

**Q65.** A face-recognition system works great overall but fails far more often for darker-skinned women. Which responsible-ML concepts are violated, and what's a likely root cause?
**A.** **Fairness** (unequal error rates across groups) and **ethical bias**. The likely cause is unrepresentative training data, with too few examples of that group. Fixes: rebalance or collect data, evaluate metrics **per group**, and assign clear accountability for audits.

---

### Last-minute cheat lines
- Linear in **θ** = linear regression, whatever the shape of x.
- Logistic: sigmoid output, **linear** boundary, log-loss (convex), max likelihood.
- α big → diverge; α small → slow. BGD = 1 update/epoch, SGD = m updates/epoch.
- Train ≪ Val error → variance → regularize/more data. Both high → bias → more complex model/features.
- L1 → zeros (selection). L2 → small (shrink). λ too big → underfit.
- Entropy: 0 pure, 1 = 50/50 (2 classes). Gain = parent − **weighted** children.
- Imbalanced data → don't trust accuracy. Spam → precision. Disease → recall. Balance → F1. All thresholds → AUC.
- Fit scalers on **train only**. Test set touched **once**.
