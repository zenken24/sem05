# 📘 Machine Learning (CSE 4553) — Complete Study Guide
**Covers:** Lecture 1 (Introduction to ML) · Lecture 2 (Regression analysis) · your handwritten class notes (27 Oct – 11 Nov)
**Built for:** scenario-based + short-answer quizzes

---

## 0. How to use this guide

| Marker | Meaning |
|---|---|
| 🧠 **Imagine this** | Plain-English picture first — read this before anything else |
| 📖 **Bookish** | Formal / textbook definition (what to write if asked "define…") |
| 🙂 **Easy** | Same idea in one casual sentence |
| 🌍 **Example** | A concrete real-life case |
| ⚠️ **Trap** | A mistake that scenario questions love to test |
| `[TEACHER-FLAGGED]` | Your own notes flagged this: "very important", "study more", "HW", "researches", "study these later on" |

---

## 1. INDEX

### 1.1 Table of contents

**PART I — Introduction to Machine Learning (Lecture 1 + notes)**
- T1 Conventional programming vs ML
- T2 Human intelligence vs AI vs ML
- T3 What is Machine Learning? (Samuel, Mitchell, E-T-P) `[TEACHER-FLAGGED]`
- T4 Types of learning — overview
- T5 Supervised learning (pipeline, split, leakage, loss) `[TEACHER-FLAGGED]`
- T6 Unsupervised learning
- T7 Semi-supervised learning
- T8 Reinforcement learning
- T9 Self-supervised learning
- T10 The 3 ingredients of every ML algorithm + steps of building an ML app

**PART II — Regression analysis (Lecture 2 + notes)**
- T11 What is regression?
- T12 Linear regression model and error / cost functions
- T13 Solving it #1 — Numerical (closed-form means) method
- T14 Solving it #2 — Linear algebra / Normal equation `[TEACHER-FLAGGED]`
- T15 Solving it #3 — Gradient descent, one feature `[TEACHER-FLAGGED]`
- T16 Gradient descent, many features
- T17 Batch vs Stochastic vs Mini-batch, epochs, iterations
- T18 Gradient descent vs Normal equation
- T19 Polynomial regression and overfitting
- T20 Pros and cons of linear regression
- T21 Evaluation metrics: MAE, MSE, RMSE
- T22 Logistic regression — hypothesis (sigmoid)
- T23 Logistic regression — cost function and maximum likelihood
- T24 Pros and cons of logistic regression
- T25 Bias–variance and the trade-off `[TEACHER-FLAGGED]`
- T26 Regularization: L1, L2, Elastic Net
- T27 Autoregression (AR)

**PART III — Math problem banks** (14 formulas, 82 worked problems)
**PART IV — Q&A practice session** (36 questions, scenario-heavy)

### 1.2 The Big Picture (read this first)

```mermaid
flowchart TD
    AI["🧩 Artificial Intelligence<br/>decision-making · knowledge use · learning"]
    AI --> ML["🤖 Machine Learning<br/>improve performance P on task T using experience E"]

    ML --> ING["3 ingredients of any ML algorithm<br/>① Representation ② Evaluation ③ Optimization"]
    ML --> TYPES["Types of learning"]

    TYPES --> SUP["Supervised<br/>labeled data"]
    TYPES --> UNS["Unsupervised<br/>no labels"]
    TYPES --> SEMI["Semi-supervised<br/>few labels + many unlabeled"]
    TYPES --> RL["Reinforcement<br/>reward / penalty"]
    TYPES --> SELF["Self-supervised<br/>pretext → downstream"]

    UNS --> CLU["Clustering<br/>partitioning · hierarchical"]
    UNS --> ASSOC["Association rules"]
    UNS --> DIM["Dimensionality reduction"]

    RL --> RLE["Agent · Environment · State · Action · Reward · Policy"]

    SUP --> PIPE["Pipeline: collect → split → train → validate → test<br/>watch: data leakage, k-fold"]
    SUP --> CLS["Classification<br/>discrete output"]
    SUP --> REG["Regression<br/>continuous output"]

    CLS --> LOG["Logistic regression<br/>sigmoid + log-loss + max-likelihood"]
    REG --> LIN["Linear regression<br/>ŷ = w0 + w1·x"]
    REG --> AR["Autoregression<br/>past values predict future"]

    LIN --> COST["Cost: SSE / MSE / MAE → minimize"]
    COST --> WAYS["Three ways to find the weights"]
    WAYS --> NUM["Numerical<br/>closed-form means"]
    WAYS --> NE["Normal equation<br/>(XᵀX)⁻¹Xᵀy"]
    WAYS --> GD["Gradient descent<br/>iterative learning"]
    GD --> GDV["Batch · Stochastic · Mini-batch<br/>learning rate α · epochs · convergence"]

    LIN --> FIT["Fit quality"]
    LOG --> FIT
    FIT --> BV["Bias ↔ Variance<br/>underfit ↔ overfit"]
    BV --> REGU["Regularization<br/>L1 Lasso · L2 Ridge · Elastic Net"]
    LIN --> MET["Metrics: MAE · MSE · RMSE"]
```

**Same picture as plain text (in case your viewer does not draw Mermaid):**

```
AI
└── MACHINE LEARNING  (E, T, P  |  Representation + Evaluation + Optimization)
    ├── SUPERVISED ── labeled data ── pipeline: split → train → validate → test (leakage!)
    │   ├── CLASSIFICATION (discrete)  → LOGISTIC REGRESSION: sigmoid, log-loss, max-likelihood
    │   └── REGRESSION (continuous)
    │       ├── LINEAR REGRESSION  ŷ = w0 + w1x    cost = MSE / SSE
    │       │     ├─ Numerical (means)      → direct, no learning
    │       │     ├─ Normal equation        → direct, no learning
    │       │     └─ Gradient descent       → iterative learning (α, epochs, convergence)
    │       │           ├─ Batch  ├─ Stochastic  └─ Mini-batch
    │       └── AUTOREGRESSION  X_t = c + φ·X_(t-1) + ε
    │     (fit quality) → BIAS-VARIANCE → REGULARIZATION (L1 / L2 / Elastic Net)
    ├── UNSUPERVISED ── no labels ── clustering | association | dimensionality reduction
    ├── SEMI-SUPERVISED ── few labels + many unlabeled
    ├── REINFORCEMENT ── agent, environment, state, action, reward, policy
    └── SELF-SUPERVISED ── pretext task → downstream task
```

### 1.3 One-page "what connects to what"

| If you see… | …it connects to |
|---|---|
| A **continuous** number to predict | Regression → Linear regression → MSE |
| A **yes/no or class** to predict | Classification → Logistic regression → sigmoid + log-loss |
| Weights that you want **directly** | Numerical / Normal equation (no learning loop) |
| Data too big, or you want **learning** | Gradient descent (α, epochs) |
| Train error low, test error high | Variance / overfitting → regularization, more data, simpler model |
| Both errors high | Bias / underfitting → richer model |
| No labels at all | Unsupervised (clustering, association, dimensionality reduction) |
| Reward after a *sequence* of actions | Reinforcement learning |

---

# PART I — INTRODUCTION TO MACHINE LEARNING

---

## T1 · Conventional programming vs Machine Learning

🧠 **Imagine this:** You want a machine to tell if a movie review is happy or angry.
*Conventional way:* you write the rules yourself ("if you see *great* add +1, if you see *awful* add −1").
*ML way:* you show it 10,000 reviews **with the right answers** and let it figure out the rules.

📖 **Bookish:** In conventional programming a human designs a program (logic) that maps **input → output**. In machine learning the algorithm receives **data + the outputs that data produces** and *discovers the logic* (the model). That model is then applied to new input to produce predicted output.

🙂 **Easy:** Conventional = *you* write the rules. ML = the *computer* finds the rules from examples.

🌍 **Example (Lecture 1 + your notes): sentiment analysis**
- *Conventional:* break the sentence into word tokens → string-match against happy/sad word lists → keep a tally → decide positive/negative. This is **rule-based, no learning, many drawbacks** (sarcasm, new words, spelling).
- *ML:* feed sentences + their labels → the algorithm learns the relation → predicts for new sentences.

| | Conventional | Machine Learning |
|---|---|---|
| You give the machine | Input + **Logic** | Input + **Output** (past data) |
| You get back | Output | **Logic** (the model) |
| Learning? | No | Yes |

```
Conventional :  Input  ──► [ Logic you wrote ] ──► Output
Machine Learn:  Data + Output ──► [ ML algorithm ] ──► Logic (model)
                                  new input ──► [ model ] ──► predicted output
```

⚠️ **Trap:** "Rule-based sentiment analysis" is **not** machine learning even though it deals with text, because nothing is learned from data.

**Types / subtypes here:**
- **Rule-based (procedural) approach** — 📖 knowledge encoded as hand-written rules; 🙂 you write "if-then"; 🌍 word-list sentiment counter. *(Your notes: "cannot learn the inherent relationship between inputs and outputs".)*
- **Learning-based approach** — 📖 relationship inferred from examples; 🙂 the machine finds the pattern; 🌍 a classifier trained on labeled reviews.

---

## T2 · Human intelligence vs AI vs ML

🧠 **Imagine this:** A person sees a dog (input), remembers what dogs are (memory), decides "it's friendly" (inference), and says "hi doggy" (output). AI builds the same chain with machines — and ML is the part that lets the machine *improve the middle step from experience*.

📖 **Bookish:** *Human intelligence* = sensing & perception → knowledge & memory → decision & inference → learning → output & interpretation. *Artificial Intelligence* mirrors this: **input** (NLP, speech recognition, visual recognition → data sources), **processing** (knowledge representation, decision & inference, learning), **output** (robotics, navigation systems, speech generation). AI requires **memory, i.e., knowledge**, and has three capabilities: **decision-making, knowledge utilization, learning**.

🙂 **Easy:** AI = a machine that senses, remembers, decides, learns and acts. ML = its *learning* part.

🌍 **Example:** A self-driving car senses the road (cameras = visual recognition), stores maps (knowledge), decides to brake (inference), and steers (output).

🖼️ *No slide figure for this topic — it comes only from your handwritten notes (pages "Human intelligence vs Machine learning").*

### T2.1 How AI keeps knowledge (human memory structures)
Your notes say humans keep knowledge as **facts**, which needs memory. Five structures:

| Structure | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Graphical structure** | Knowledge as nodes and links | A web of connected ideas | Mind-map; knowledge graph |
| **Chronological memory** | Knowledge ordered by time | A timeline | "What happened first, then next" |
| **Episodic memory** | Memory organised as events/episodes | Remembering a specific day | "My first day at IUT" |
| **Frame-based memory** | Knowledge in slot-filled templates | A form with blanks | "Restaurant" frame: menu, waiter, bill |
| **Tree-like structure** | Hierarchical memory | Parent→child categories | Animal → mammal → dog |

**Knowledge representation tools in AI processing (your notes):** knowledge & memory → *ontologies, graphs, databases*. Decision & inference → *prescriptive analytics, optimization, decision making*. Learning → *machine learning (supervised, unsupervised)*.

### T2.2 Inference
📖 **Bookish:** Inference is a conclusion reached on the basis of evidence and reasoning. 🙂 **Easy:** Using what you know to work out something new. 🌍 **Example:** Wet roads + dark clouds → "it rained."

### T2.3 Human learning ↔ Machine learning mapping `[TEACHER-FLAGGED]` *(your notes: "study these later on")*

| Human way of learning | Machine learning counterpart | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| Learning **by example** | **Supervised** learning | Teacher shows question + answer | Flashcards with answers |
| Learning **by observation** | **Unsupervised** learning | Notice groups yourself | Sorting socks by look |
| Learning through **procedure** | **Rule-based** learning | Follow a recipe | Tax form steps |
| Learning by **reinforcement** (rewards/penalties) | **Reinforcement** learning | Try, get praised/punished | Training a dog |
| (Plus) a few labels, mostly not | **Semi-supervised** | A few solved examples in a big book | Photo app with some tagged faces |

**Multimodality** (your notes): humans use several senses at once (sight + sound + touch); multimodal AI combines several data types the same way.

**What does the machine actually learn?** `[TEACHER-FLAGGED]` — *the **parameters / weights*** (your notes, repeated on two pages).

---

## T3 · What is Machine Learning? `[TEACHER-FLAGGED]`

🧠 **Imagine this:** A child learns to ride a bike by falling (experience) and gets better (performance) at balancing (task). Nobody wrote "if tilt 5° left, lean 3° right." ML is that, for computers.

### T3.1 Three definitions you must know

| Who | 📖 Bookish definition |
|---|---|
| **Arthur Samuel (1959)** | A field of study that gives computers the **ability to learn without being explicitly programmed**. |
| **Tom Mitchell (1998)** — *well-posed learning problem* | A computer program is said to **learn from experience E** with respect to some **task T** and **performance measure P**, if its performance on T, as measured by P, **improves with experience E**. |
| **Your notes (marked "very important")** | ML is **programming computers to optimize a performance criterion using example data or past experience**. |

🙂 **Easy:** ML = a program that gets better at a job the more examples it sees.

🌍 **Example 1 (credit-card fraud, Lecture 1 slide 5 & notes):**
- **T (Task):** label a transaction *fraud* / *not fraud*
- **P (Performance):** accuracy of the fraud classifier, with a **higher penalty when fraud is labeled as not-fraud**
- **E (Experience):** historical card transactions labeled fraud / not

🌍 **Example 2 (traffic, Lecture 1 slide 5):** T = predict traffic at a busy intersection · E = data about past traffic · P = how well future traffic is predicted.

⚠️ **Trap:** E is the *data you learn from*, T is the *goal*, P is the *score*. Scenario questions mix these up. Quick test: **E = what you feed in, T = what you want done, P = how you grade it.**

### T3.2 Vocabulary from your notes

| Term | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Machine** | Anything with processing ability — embedded system, application, any device with computational capability | Any computing device | A phone, a smartwatch |
| **Features** | Key ingredients that capture the patterns in data (not all are equally important) | The columns you describe each example with | Area, rooms, age of a house |
| **Parameters / weights** | Numbers the model adjusts during learning; one weight per feature | Knobs the algorithm turns | `w0, w1, w2` in rent = w0 + w1·x1 + w2·x2 |
| **Model** | The learned mapping from inputs to outputs | The "brain" that results from training | A fitted line |
| **Tabular dataset** | Features laid out in rows × columns | A spreadsheet | House-price table |

**Model kinds (notes):** a model can be **predictive** (predicts future/unknown values) or **descriptive** (summarises the data). **Pattern recognition** can be **linear or non-linear** (notes).

🌍 **Gait-recognition example (notes, 3 Nov):** a person wears sensors; sensor values are *data*; analysing them decides "normal walking or not" → human-action recognition.

---

## T4 · Types of learning — overview

🧠 **Imagine this:** Four classrooms. In one the teacher gives answers (**supervised**). In another students sort things on their own (**unsupervised**). In another the teacher answers only a few questions (**semi**). In the last a game awards points (**reinforcement**).

📖 **Bookish (Lecture 1 slide 6):**
- **Supervised (inductive):** training data includes desired outputs.
- **Unsupervised:** training data does **not** include desired outputs.
- **Semi-supervised:** training data includes **a few** desired outputs.
- **Reinforcement:** rewards from a **sequence of actions**.
- *(Notes add)* **Self-supervised**, and **rule-based / procedural** learning (not true learning).

| Type | 🙂 Easy | 🌍 Example |
|---|---|---|
| Supervised | Learn from labeled examples | Spam / not-spam |
| Unsupervised | Find groups without labels | Customer segments |
| Semi-supervised | Few labels + many unlabeled | Photo tagging |
| Reinforcement | Learn by reward | Game-playing robot |
| Self-supervised | Invent your own labels from the data | Mask a word, predict it |

Each is detailed next (T5–T9).

---

## T5 · Supervised learning `[TEACHER-FLAGGED]`

🧠 **Imagine this:** A student gets a workbook where every problem already has the correct answer written on the back. They practise, check, and improve. Then they sit an exam with *new* problems.

📖 **Bookish:** A type of ML in which a model is trained on **labeled data**. For every input (features) there is a corresponding correct output (label). The model learns to **map inputs to outputs by minimising the error between its predictions and the actual labels**. Once trained it predicts on **new, unseen data**.

🙂 **Easy:** Learn from examples that come with answers.

🌍 **Example:** Emails labeled spam/not-spam → classifier flags new emails.

🖼️ ![Supervised learning pipeline and classification vs regression](images/L1_s7.png)
*Caption — Lecture 1, slide 7: labeled observations are split (②) into training and test sets; the machine learner is trained (③); the prediction model is tested on the test set (④) to give stats. Bottom: classification gives a discrete y, regression a continuous y.*

### T5.1 The four-step workflow (your notes)
1. **Collect the data** — gather data with known inputs and outputs.
2. **Split the dataset** — training set and test set.
3. **Train the model** — use training data to build the prediction model.
4. **Test the model** — use test data to make predictions and compute performance statistics.

**Why split?** `[TEACHER-FLAGGED]`

| Set                                            | Job                                                                              |
| ---------------------------------------------- | -------------------------------------------------------------------------------- |
| **Training set**                               | Learn patterns/relationships between inputs and outputs                          |
| **Validation set** (part of the training data) | Tune / compare models during development                                         |
| **Test set**                                   | Judge performance on *unseen* data and generalisation; **prevents data leakage** |

🙂 **Analogy:** Training = practice problems. Validation = mock test. Test = the real exam. You never peek at the real exam paper.

**Typical split in your notes:** Dataset → **70 % training**, **30 % test**; the training part is further divided into **training and validation** parts, and can be rotated in **folds** (k-fold cross-validation — *"Folds — study more"*).

- **Folds (k-fold cross-validation)** — 📖 split the training data into k parts; train on k−1 parts, validate on the remaining part, rotate k times, average the result. 🙂 Everyone gets a turn being the "mock exam". 🌍 5 folds → 5 mini-experiments. *Your notes: "Performance varies in folds → not good learning"* — if validation scores swing wildly between folds, the model is not learning robustly. Compare **validation accuracy** with **test accuracy**.

- **Data leakage** `[TEACHER-FLAGGED]` *("researches" in your notes)* — 📖 information from outside the training set (e.g., from the test set) influences model building, so evaluation looks better than reality. Your notes: *"biased towards the data."* 🙂 The model saw the answers. 🌍 You scale or tune using the **whole** dataset *before* splitting, or choose hyper-parameters by peeking at test results. ⚠️ **Trap:** a suspiciously high test score is a clue for leakage.

### T5.2 Notation & the dataset (Lecture 1 slide 8, notes)
```
D = { (x^(i), y^(i)) }  for i = 1..n
x^(i)  = input (features) of the i-th example          y^(i) = target label of the i-th example
x_j^(i) = value of feature j in example i              (superscript = sample number, subscript = feature)
```
Example (notes): rent `y = w0·x0 + w1·x1 + w2·x2` with weights w0, w1, w2 attached to features. **More or less weight depends on the application**; deciding good vs bad features is part of the job.

### T5.3 Hypothesis, loss, cost (words from the slides)

| Term              | 📖 Bookish                                  | 🙂 Easy                     | 🌍 Example                 |
| ----------------- | ------------------------------------------- | --------------------------- | -------------------------- |
| **Training**      | Fitting the model to labeled data           | Practising                  | Fit a line to 100 houses   |
| **Testing**       | Evaluating the trained model on unseen data | The exam                    | Predict 30 held-out houses |
| **Hypothesis h**  | The prediction function the model estimates | The guess-making formula    | `h(x)=w0+w1x`              |
| **Loss function** | Error on **one** example                    | Penalty for one wrong guess | `(y−ŷ)²` for one house     |
| **Cost function** | Average/total loss over the dataset         | Overall penalty score       | MSE over all houses        |

🖼️ ![Loss function slide](images/L1_s9.png)
*Caption — Lecture 1, slide 9: training = find the model f that minimises the **expected loss** `min_f E_(x,y)~D [ l(f(x), y) ]`. Right side: zero/one loss and squared loss.*

### T5.4 Loss types (subtypes)

| Loss | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Zero-one loss** `l(y,ŷ)=0 if y=ŷ else 1` | 0 for a correct classification, 1 for an incorrect one | Right = 0, wrong = 1 | Spam filter wrong on 1 of 5 mails → total 1 |
| **Squared loss** `l(y,ŷ)=(y−ŷ)²` | Square of the gap between actual and predicted value; common in **regression** | Big mistakes hurt more | Predict 7, truth 10 → 9 |
| **Cross-entropy** | Loss for probability outputs (see logistic cost T23) | Punishes confident wrong answers | log-loss −ln(h) |

⚠️ **Trap / note about your notes:** your notes list *zero/one, squared, cross-entropy* under a heading that reads "Unsupervised Learning". The slides place zero/one and squared loss under **supervised** learning, so this looks like a heading slip. Confirm with your instructor if unsure. *Also "HW: when should we use which loss function (MSE vs MAE)?" — see Q&A Q36 for a short answer.*

### T5.5 Types of supervised problems

| Type | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Classification** | Output is one of a **finite** number of categories/classes (discrete y) | Pick a box | Spam / not spam |
| ↳ **Binary classification** | Exactly two classes, y ∈ {0,1} | Yes/No | Benign (0) vs malignant (1) tumor |
| ↳ **Multi-class classification** | More than two classes, y ∈ {0,1,2,3,…} | Pick one of many | Digit 0–9 |
| **Regression** | Predict a **continuous, real-valued** number; models the input→output relationship | A number comes out | Stock-price forecasting, house price |

Algorithms named on the slide: **Linear Regression, Decision Trees, Random Forest, k-NN, SVM, Neural Network**.

⚠️ **Trap (notes):** if the output is *not* a continuous value it is classification, not regression — that is why **logistic regression is a classification algorithm** despite its name.

---

## T6 · Unsupervised learning

🧠 **Imagine this:** Dump a bag of mixed buttons on a table. Nobody tells you the categories, but you naturally sort them into piles by colour and size.

📖 **Bookish:** ML where algorithms analyse and find patterns in **unlabeled data** without predefined target data. It groups similar data points or finds **hidden structures** without human intervention. Data: `D = {x^(i)}` (no y).

🙂 **Easy:** Find the hidden pattern when no one gives answers.

🌍 **Example (notes):** **customer segmentation** by purchasing behaviour and demographics. Data points that fit no cluster are **outliers**.

🖼️ ![Unsupervised learning](images/L1_s10.png)
*Caption — Lecture 1, slide 10: unsupervised goal is hidden patterns in unlabeled data. Clustering outputs a **discrete ID**; dimensionality reduction outputs a **continuous** reduced representation x′.*

Flow in notes: **Raw data (no training label) → interpretation → algorithm → processing → output.**

### T6.1 Types (from your notes)

| Type | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Clustering** | Make groups/clusters of data based on a **distance/similarity measure** (many algorithms exist) | Piles of similar things | Customer groups |
| ↳ **Partitioning clustering** | Split data directly into k non-overlapping groups | Cut into k slices | Group customers into 3 segments |
| ↳ **Hierarchical clustering** | Build a tree of nested clusters | Family tree of groups | Species taxonomy |
| **Association** | Find relationships between different entities (frequent co-occurrence) | "People who bought this also bought…" | Bread + butter |
| **Dimensionality reduction** | Reduce the number of features while keeping structure | Squash many columns into few | 100 sensor features → 5 |

⚠️ **Trap:** Clustering vs classification — clustering has **no labels** and invents the groups; classification has labels and assigns to known groups.

---

## T7 · Semi-supervised learning

🧠 **Imagine this:** A teacher marks only 10 out of 1,000 homework papers, and you must learn from those 10 plus the 990 unmarked ones.

📖 **Bookish:** Trains a model using a **small amount of labeled data combined with a large amount of unlabeled data**. Useful when labeling is expensive (notes: "large datasets").

🙂 **Easy:** A few answers + lots of unanswered examples.

🌍 **Example (slide):** raw photos; an **expert labeler** tags a few as *face* / *not face*; the learning algorithm uses both labeled and unlabeled images to build a **classifier**.

🖼️ ![Semi-supervised learning](images/L1_s11.png)
*Caption — Lecture 1, slide 11: raw data → expert labels a small portion → learning algorithm uses labeled + unlabeled data → classifier.*

---

## T8 · Reinforcement learning (RL)

🧠 **Imagine this:** Teaching a puppy to sit. No instruction manual — it tries things, gets a treat (reward) or a "no" (penalty), and slowly learns what to do.

📖 **Bookish:** An **agent** learns to make decisions by **interacting with an environment**, receiving **rewards or penalties** for its actions; the **goal is to maximise the (cumulative) reward**. It needs a learning environment and finds an **optimal policy**.

🙂 **Easy:** Learn by trial and reward.

🌍 **Example:** A robot learning a maze; a chess program; (notes) "policies and rewards."

🖼️ ![RL loop](images/L1_s12.png)
*Caption — Lecture 1, slide 12: the agent sends an **action** a_t to the environment; the environment returns the next **state** s_(t+1) and **reward** r_(t+1).*

🖼️ ![RL elements](images/L1_s13.png)
*Caption — Lecture 1, slide 13: basic elements of an RL problem.*

### T8.1 The elements (each with its own definition)

| Element             | 📖 Bookish                                                                   | 🙂 Easy                | 🌍 Example (chess robot) |
| ------------------- | ---------------------------------------------------------------------------- | ---------------------- | ------------------------ |
| **Agent**           | The decision maker; has sensors to observe the environment                   | The player             | The robot/program        |
| **Environment**     | What the agent interacts with; at time t it is in a state s_t ∈ S            | The world/board        | The chess board          |
| **State s**         | The current situation of the environment                                     | Where things stand now | Piece positions          |
| **Action a**        | A move from the set A of possible actions; state changes: s_(t+1)=δ(s_t,a_t) | What the player does   | A legal chess move       |
| **Reward r**        | Feedback r_t = r(s_t,a_t) ∈ ℝ, often at the end; helps learn the policy      | Score/treat/penalty    | +1 win, −1 loss          |
| **Policy π: S → A** | A control strategy for choosing actions that achieve the goal                | The game plan          | "If X, then play Y"      |

⚠️ **Trap:** reward arrives **after a sequence of actions**, so credit assignment is hard — unlike supervised learning where each example has its own label. Your notes also list a **state-space diagram** and the steps *data collection → prepare input → analyse input (deviation, means) → train → test*.

**Rule-based / procedural learning** (your notes, contrasted with RL): 📖 follows pre-defined procedures; 🙂 recipe-following; 🌍 tax calculator. It **cannot learn** the inherent relationship between inputs and outputs.

---

## T9 · Self-supervised learning *(from your notes only)*

🧠 **Imagine this:** You cover a word in a sentence and try to guess it. The "answer" was already in the data — no teacher needed.

📖 **Bookish:** The model creates its own supervisory signal from unlabeled data through a **pretext task**, and the learned representation is then used for a **downstream task**.

🙂 **Easy:** Make up your own quiz from the data, learn from it, then use that learning for the real job.

🌍 **Example (notes):** **Pretext task** = mask words and predict them; **downstream task** = classification / prediction.

| Part | 📖 Bookish | 🙂 Easy |
|---|---|---|
| **Pretext task** | Artificial task whose labels come from the data itself | The practice quiz |
| **Downstream task** | The real task the learned representation is later applied to | The real exam |

---

## T10 · The 3 ingredients of every ML algorithm & the build steps `[TEACHER-FLAGGED: optimisation criteria]`

🧠 **Imagine this:** To bake bread you need a **recipe shape** (what you bake), a **taste test** (is it good?), and a **way to improve** (adjust the oven). ML is the same.

📖 **Bookish (your notes):** Every ML algorithm should have:
1. **Representation of the model** — how you represent the input–output relationship (**linear, non-linear, tree, graph**).
2. **Evaluation criteria** — how you judge how good the model is.
3. **Optimization criteria** — how you improve it: **maximise performance / minimise errors**.

🙂 **Easy:** *What shape? How good? How to improve?*

🌍 **Example (linear regression):** Representation = `y = w0 + w1x`; Evaluation = MSE; Optimization = gradient descent (or the normal equation).

**Steps of developing an ML application (Lecture 1 slide 14):**

🖼️ ![Steps developing an ML application](images/L1_s14.png)
*Caption — Lecture 1, slide 14: Data collection → Prepare the input data → Analyze the input data → Training → Testing.*

| Step | 🙂 Easy | 🌍 Example (house prices) |
|---|---|---|
| Data collection | Gather examples | Scrape 1,000 listings |
| Prepare the input data | Clean, format | Fix missing sizes |
| Analyze the input data | Look at it (means, deviation, plots) | See price vs size |
| Training | Fit the model | Run gradient descent |
| Testing | Check on unseen data | Compare to 200 held-out listings |

---

# PART II — REGRESSION ANALYSIS

---

## T11 · What is regression?

🧠 **Imagine this:** Taller parents usually have taller children. If you plot parents' height vs children's height you can draw a line through the dots, then use the line to guess a child's height from a parent's height. That line-guessing is regression. *(Your notes: this is Francis Galton's example; Lecture 2 slide 3 says regression was invented by Charles Darwin's cousin, Francis Galton.)*

📖 **Bookish:** Regression is a **parametric technique** used to predict a **continuous (dependent) variable** given a set of **independent variables**. Hypothesis: `y(x) = w0 + w1·x`, with **parameters w0, w1**. Mathematically, regression uses a **linear function to approximate** the dependent variable. It predicts a **real-valued output**.

🙂 **Easy:** Draw the best line through the dots and read off a number.

🌍 **Example (slide 4):** predict **house price (Y, in $1000s)** from **square feet (X)**.

🖼️ ![What is regression](images/L2_s4.png)
*Caption — Lecture 2, slide 4: regression predicts a real-valued output; the table gives house price (Y) against square feet (X).*

### Key vocabulary (notes + slide 5)

| Term | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Dependent variable (y)** | The value being predicted | The answer | Price |
| **Independent variable (x)** | The input used to predict | The clue | Square feet |
| **Parametric** | Model has a fixed number of parameters (weights) learned from data | A fixed number of knobs | w0 and w1 |
| **Weights / parameters** | Coefficients attached to features; *"determined to reduce the error"* | How much each feature matters | w1 = 0.11 $k per sq ft |
| **Training example** | A pair (xⁿ, yⁿ) | One solved row | (1400 sqft, 245) |
| **Training set** | The list of N training examples {xⁿ,yⁿ}, n=1..N | The solved table | The 10 houses |
| **Noise ε** | Random error added to the output: `g(x)=wx+b+ε` | Things the line can't explain | Two same-size houses, different prices |
| **Correlation** | How two variables move together — *positively* (both rise) or *negatively* (one falls as the other rises) | Do they move together? | Size↑ price↑ |

Notes: *"If controlling weight values does not reduce the error, then the weights are not significant."* *"Need to understand the data relationship first (analyse, visualise), then decide which algorithm to select."*

### Two types of regression (notes)

| Type | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Linear regression** | Predicts a continuous value using a linear function | Line through the dots | Price from size |
| **Logistic regression** | **Classification** algorithm (not really regression) giving a probability for a class | Probability of yes | Obese or not from weight |

**Three things to consider (notes):** ① **Representation** of the model (decision tree, probabilistic model, …), ② **Evaluation** — how much error we have reduced, ③ **Cost / optimization function.**

---

## T12 · Linear regression model and error/cost functions

🧠 **Imagine this:** You throw a stretchy ruler (the line) over scattered dots. The "error" of each dot is the vertical distance to the ruler. You wiggle the ruler until the total (squared) distance is as small as possible.

📖 **Bookish (slide 5):** For training examples `{xⁿ, yⁿ}ⁿ₌₁ᴺ`, build `g_{w,b}(x) = w·x + b`, a linear combination of the features. N = number of instances, x has d features (j = 1..d), yⁿ ∈ ℝ, **w** is the d-dimensional weight vector, **b** is a real number (the **bias**), and with noise `g(x) = wx + b + ε`.

🙂 **Easy:** `prediction = weight × input + bias`.

🌍 **Example:** price = 98.25 + 0.11 × sqft (numbers from Problem F3-2 below).

🖼️ ![Linear regression definitions](images/L2_s5.png)
*Caption — Lecture 2, slide 5: notation for linear regression (N, xⁿ, yⁿ, w, b, noise ε).*

### Error (cost) functions
📖 **Empirical error on the training set (slide 6):**
```
E(g|X) = (1/N) Σ_{n=1..N} [ yⁿ − g(xⁿ) ]²  =  (1/N) Σ [ yⁿ − (w·xⁿ + b) ]²
```
Called **sum-squared error / ordinary least squares (OLS)**; it minimises the **average vertical distance** from the points to the fitted line.

🖼️ ![Fit and vertical errors](images/L2_s6.png)
*Caption — Lecture 2, slide 6: the empirical error E(g|X) = (1/N)Σ[yⁿ − g(xⁿ)]²; OLS minimises the average vertical projection of the points onto the fitted line.*

🖼️ ![OLS fit with vertical errors](images/L2_s7.png)
*Caption — Lecture 2, slide 7: a fitted line (chirps per second vs temperature); the vertical segments from each point to the line are the errors being squared and summed.*

| Cost name (notes) | 📖 Bookish | 🙂 Easy |
|---|---|---|
| **SSE** — Sum Squared Error | Σ (y − ŷ)² | Add up squared misses |
| **SSD** — Sum Squared Distance | Same idea as SSE | Same |
| **MSE** — Mean Squared Error | (1/N) Σ (y − ŷ)² | Average squared miss |
| **MAE** — Mean Absolute Error | (1/N) Σ \|y − ŷ\| | Average miss size |
| **OLS** — Ordinary Least Squares | Choose parameters that minimise SSE/MSE | Best line = smallest squared misses |

Your notes: *"Optimal line = the line for which the error is less (fitted line)."* *"Optimization criteria — maximise or minimise."* *"Original y − predicted ŷ."* Also: **augmented feature** `x0 = 1` is added so the bias becomes just another weight — *"study more"* `[TEACHER-FLAGGED]`.

⚠️ **Trap:** errors are **squared** so positive and negative misses don't cancel, and big misses count more.

---

## T13 · Solving linear regression #1 — Numerical method (closed-form means)

🧠 **Imagine this:** Instead of wiggling the ruler, you do a bit of algebra on the averages of your data and *read off* the best line directly.

📖 **Bookish (slide 8):** Fit `y(x) = a + b·x`. Minimise `E(a,b) = Σ (yⁿ − a − b·xⁿ)²`. Set the partial derivatives to zero: `∂E/∂a = −2Σ(yⁿ−a−bxⁿ)`, `∂E/∂b = −2Σ(yⁿ−a−bxⁿ)xⁿ`. Using the mean notation `⟨f⟩ = (1/N) Σ f`:
```
⟨y⟩ − a − b⟨x⟩ = 0
⟨xy⟩ − a⟨x⟩ − b⟨x²⟩ = 0
Solution:   b = ( ⟨xy⟩ − ⟨x⟩⟨y⟩ ) / ( ⟨x²⟩ − ⟨x⟩² )          a = ⟨y⟩ − b·⟨x⟩
```
🙂 **Easy:** slope = how x and y move together ÷ how x spreads; intercept = whatever makes the line pass through the average point.

🌍 **Example:** x = [1,2,3,4,5], y = [2,4,5,4,5] → b = 0.6, a = 2.2 (worked in Problem F3-1).

🖼️ ![Numerical method](images/L2_s8.png)
*Caption — Lecture 2, slide 8: derivation of a and b by setting the derivatives of E(a,b) to zero.*

Your notes: *"a value directly comes from data … hence **no learning / training** for linear regression using the numerical method."* *"Partially derive w.r.t. a, b and equate to zero; dividing by N gives the average value / expectation."*

---

## T14 · Solving #2 — Linear algebra / Normal equation `[TEACHER-FLAGGED]`

🧠 **Imagine this:** Write all your "line equations" (one per data point) as one big matrix equation, then use one matrix formula to get the best weights in a single shot.

📖 **Bookish (slides 9–11):** Errors `εᵢ = yᵢ − (β0 + β1xᵢ)`; least squares minimises `Σεᵢ²`. In matrix form `Xβ = y` where X is **n×2** (a column of 1s and the x column) and β is **2×1**. Multiply both sides by Xᵀ → `XᵀXβ = Xᵀy`, so
```
β = (XᵀX)⁻¹ Xᵀ y
XᵀX = [ N    Σxᵢ ]     Xᵀy = [ Σyᵢ   ]        sizes: [2×n][n×2] = [2×2],  [2×n][n×1] = [2×1]
      [ Σxᵢ  Σxᵢ²]           [ Σxᵢyᵢ ]
```
🙂 **Easy:** Plug sums into one formula and out come the weights — no loop.

🌍 **Example:** x=[1,2,3], y=[2,3,5] → β = [0.333, 1.5] (Problem F4-1).

🖼️ ![Linear algebra setup](images/L2_s9.png)
*Caption — Lecture 2, slide 9: errors εᵢ and the matrix form β0 + Xβ = y.*

🖼️ ![Normal equation](images/L2_s11.png)
*Caption — Lecture 2, slide 11: XᵀX is 2×2, Xᵀy is 2×1; β = (XᵀX)⁻¹Xᵀy.*

Your notes: *"There is **no learning** in linear algebra to solve linear regression."* *"Least-square regression brings it closer to the actual output."*

⚠️ **Trap:** if **XᵀX is not invertible** (e.g., two identical feature columns, or more features than examples) the formula fails — slide 22 says a **pseudo-inverse** can help to some extent.

---

## T15 · Solving #3 — Gradient descent, one feature (univariate) `[TEACHER-FLAGGED]`

🧠 **Imagine this:** You're on a foggy hill and want the lowest valley. You feel the slope under your feet and take a small step downhill, again and again, until the ground is flat. Each step size is controlled by the **learning rate α**. *(Your notes: "Gradient descent — fundamental to neural network learning.")*

📖 **Bookish (slides 12–14):**
- Hypothesis `h_θ(x) = θ0 + θ1·x` (with `x0 = 1`, so `h = Σ θᵢxᵢ`); parameters `Θ = [θ0, θ1]`.
- Cost `J(θ0,θ1) = (1/2m) Σᵢ [h_θ(xᵢ) − yᵢ]²` (**MSE**, goal: `min J`).
- Update rule (repeat until convergence), **simultaneously** for j = 0,1:
```
θj := θj − α · ∂J/∂θj
θ0 := θ0 − α · (1/m) Σ ( h(x⁽ⁱ⁾) − y⁽ⁱ⁾ )
θ1 := θ1 − α · (1/m) Σ ( h(x⁽ⁱ⁾) − y⁽ⁱ⁾ ) · x⁽ⁱ⁾
```
🙂 **Easy:** nudge each weight opposite to the slope of the error, by a small amount α, over and over.

🌍 **Example:** x=[1,2,3], y=[2,4,6], start θ=[0,0], α=0.1 → after one step θ=[0.4, 0.933], cost drops 9.33 → 1.88 (Problem F5-3).

🖼️ ![Univariate GD](images/L2_s13.png)
*Caption — Lecture 2, slide 13: hypothesis, cost J, and derivation of ∂J/∂Θⱼ = (1/m)(h(xᵢ)−y)xᵢ.*

🖼️ ![Repeat until convergence](images/L2_s14.png)
*Caption — Lecture 2, slide 14: the "repeat until convergence" update for θ0 and θ1.*

### Pieces explained

| Piece | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Learning rate α** | Hyper-parameter controlling step size; set by the programmer | Step length | α = 0.1 |
| **Gradient ∂J/∂θ** | Slope of the cost w.r.t. a parameter | Which way is uphill | −9.33 |
| **Minus sign** | Moves **against** the gradient (downhill) *(notes)* | Go the opposite way of uphill | θ1 rises when slope is negative |
| **Convergence** | The point where error stops meaningfully decreasing (error-vs-iteration curve flattens); it never has to be exactly 0 *(notes)* | "Good enough" flat spot | J changes < 0.001 |
| **Bias term θ0x0** | Constant term (x0=1) | The starting level | Base price |
| **Why 1/(2m)?** | The 2 cancels the 2 from differentiating the square — it only simplifies calculation; it doesn't change where the minimum is *(your notes said "not convinced" — this is the reason)* | Tidy maths | — |

🖼️ ![Simultaneous update](images/L2_s19.png)
*Caption — Lecture 2, slide 19: **correct** = compute temp0 and temp1 from the same old θ, then assign both. **Incorrect** = update θ0 first, then use the new θ0 to compute θ1.*

🖼️ ![Learning rate](images/L2_s20.png)
*Caption — Lecture 2, slide 20: small α → slow descent; too large α → overshoots the minimum.*

**Learning-rate trade-off (notes):** low α → converges slowly; high α → converges faster but may not cover every part of the curve (can overshoot) → **speed vs accuracy trade-off.** The learning rate is what makes GD a *learning* method.

⚠️ **Trap 1:** non-simultaneous update is a classic "spot the mistake" scenario. ⚠️ **Trap 2:** slide 13 writes `Σ_{i=0..m}` in `h = Σ θᵢxᵢ`; that sum runs over the **features** (0..n), not the examples. ⚠️ **Trap 3:** if cost goes **up** across iterations, α is too large.

---

## T16 · Gradient descent, many features (multivariate)

🧠 **Imagine this:** Same foggy hill, but now with many directions (area, rooms, age…) — you step in each direction at once.

📖 **Bookish (slides 15–17):** n features, m examples; `x⁽ⁱ⁾` = features of the i-th example; `xⱼ⁽ⁱ⁾` = value of feature j in example i. With `x0 = 1`:
```
h_θ(x) = θ0 + θ1x1 + … + θn xn = θᵀx            Parameters: θ = [θ0 … θn]
J(θ) = (1/2m) Σ ( h_θ(x⁽ⁱ⁾) − y⁽ⁱ⁾ )²
∂J/∂θj = (1/m) Σ ( h_θ(x⁽ⁱ⁾) − y⁽ⁱ⁾ ) · xⱼ⁽ⁱ⁾
Repeat { θj := θj − α (1/m) Σ ( h_θ(x⁽ⁱ⁾) − y⁽ⁱ⁾ ) xⱼ⁽ⁱ⁾ }   for j = 0,1,…,n   (all j simultaneously)
```
🙂 **Easy:** one update line per weight; every weight uses the same error, times its own feature.

🌍 **Example (slide 15 table):** predict **selling price** from *area of site, size of living place, number of rooms, age* → n = 4 features, so 5 parameters θ0..θ4.

🖼️ ![Multivariate table](images/L2_s16.png)
*Caption — Lecture 2, slide 16: hypothesis h = θᵀx with x0 = 1; parameters θ; cost J(θ).*

🖼️ ![Multivariate gradient](images/L2_s17.png)
*Caption — Lecture 2, slide 17: partial derivative and the repeat-update for j = 0..n.*

Notes: the weight update must be **parallel for all parameters** (w0, w1, w2 …); each iteration **MSE gets reduced**, and the cost surface stays **convex** (bowl-shaped), so GD can reach the global minimum.

---

## T17 · Batch vs Stochastic vs Mini-batch gradient descent

🧠 **Imagine this:** A teacher marks homework. *Batch:* reads **every** paper, then writes one comment. *Stochastic:* writes a comment after **each** paper (noisy but quick). *Mini-batch:* marks a **small pile**, then comments.

📖 **Bookish (slide 18):**

| Variant | 📖 Bookish | 🙂 Easy | 🌍 Example (m = 1000) |
|---|---|---|---|
| **Batch (vanilla) GD** | Every update uses **all m** examples: `θj := θj − α·(1/m)Σᵢ₌₁ᵐ(ŷ−y)xⱼ` | One careful step per full pass | 1 update per epoch |
| **Stochastic GD (SGD)** | **Shuffle** the data, then loop `for i in range(m)` updating with **only one example** `(ŷ⁽ⁱ⁾−y⁽ⁱ⁾)xⱼ⁽ⁱ⁾`; path to the minimum is **noisier**, but we don't care about the path, only the minimum and short training time | Update after every sample | 1000 updates per epoch |
| **Mini-batch GD** | Uses **n data points** (batch size) per update instead of 1 | Small group per update | batch 100 → 10 updates per epoch |

🖼️ ![SGD vs batch](images/L2_s18.png)
*Caption — Lecture 2, slide 18: cost function, batch GD (sum over all m) vs stochastic GD (one example at a time).*

**Vocabulary (notes):**

| Term | 📖 Bookish | Formula |
|---|---|---|
| **Epoch** | One full pass through all samples — all batches completed | — |
| **Batch** | A portion of the dataset (batches divide the samples) | — |
| **Iteration** | One weight update | `iterations = epochs × batches per epoch` (batches per epoch = m ÷ batch size) |
| **Stochastic** | Randomness: change weights sample by sample | — |

SGD update from notes: `w_new = w_old − α·∇J⁽ⁱ⁾(w)`, with `∇J⁽ⁱ⁾(w) = (ŷ⁽ⁱ⁾ − y⁽ⁱ⁾)·x⁽ⁱ⁾`.

⚠️ **Trap:** in SGD you must **shuffle before looping**, and the per-step path is noisy — that is *expected*, not a bug.
**HW from notes:** "epoch vs loss" curves under different loss functions (MSE vs MAE) give different curve shapes — see Q36.

---

## T18 · Gradient descent vs Normal equation

🧠 **Imagine this:** Normal equation = ask a calculator for the answer in one go. GD = walk to the answer step by step. The calculator is great for small problems; walking scales better to huge ones.

🖼️ ![GD vs NE](images/L2_s22.png)
*Caption — Lecture 2, slide 22: comparison table.*

| | **Gradient descent** | **Normal equation** |
|---|---|---|
| Formula | `θj := θj − α ∂J/∂θj` | `θ = (XᵀX)⁻¹Xᵀy` |
| Steps | Many iterations | **One step** |
| Choose α? | **Yes** | **No** |
| Many features | Works fine | **Slow** if features are large |
| Complexity | O(n) per step (slide) | **O(n³)** for (XᵀX)⁻¹ |
| Other errors (e.g. \|y−f(x)\|) | Works with any differentiable cost | Closed form only for squared error |
| Non-invertible XᵀX | Not an issue | Problem; pseudo-inverse helps somewhat |

🙂 **Easy:** few features → normal equation; huge features/data → gradient descent.

---

## T19 · Polynomial regression and overfitting

🧠 **Imagine this:** A straight ruler can't follow a curvy road; a bendy ruler can — but if it's *too* bendy it also follows every bump and wobble (noise).

📖 **Bookish (slide 21):** Adding features (e.g., x², x³) lets the model fit better: `θ0+θ1x+θ2x²` or `θ0+θ1x+θ2x²+θ3x³` (**polynomial regression**). But **overfitting is a problem**, and **cross-validation is one way to avoid overfitting**.

🙂 **Easy:** more features = more flexible curve, but too flexible memorises noise.

🌍 **Example:** a degree-9 polynomial through 10 house prices hits every point but predicts new houses terribly.

🖼️ ![Polynomial regression](images/L2_s21.png)
*Caption — Lecture 2, slide 21: straight line (black), quadratic (green), cubic (red) fits to the same data.*

---

## T20 · Pros and cons of linear regression

📖 **Slide 23:**

| ✅ Advantages | ❌ Disadvantages |
|---|---|
| Simple to explain; highly interpretable | Presumes a **linear** relationship between features and response |
| Training and prediction are fast | Generally not competitive with the best supervised methods due to **high bias** |
| No tuning required (excluding regularization) | **Cannot automatically learn feature interactions** |
| Features don't need scaling *(slide's claim)* | |
| Works with few observations; well understood | |

⚠️ **Trap (beyond slides):** "no scaling needed" is true for the **normal equation**, but **gradient descent usually converges faster with scaled features.** Quote the slide in an exam, but know this nuance.

---

## T21 · Evaluation metrics for regression: MAE, MSE, RMSE

🧠 **Imagine this:** Three ways to grade how far off your guesses were: the average miss (MAE), the average of squared misses that punishes big misses (MSE), and that squared average brought back to normal units (RMSE).

📖 **Bookish (slide 35):** Classification metrics such as **accuracy are not useful for regression** — we need metrics for comparing **continuous values**.
```
MAE  = (1/n) Σ |yᵢ − ŷᵢ|
MSE  = (1/n) Σ (yᵢ − ŷᵢ)²
RMSE = √[ (1/n) Σ (yᵢ − ŷᵢ)² ]
```

| Metric | 🙂 Easy | 🌍 Example |
|---|---|---|
| **MAE** | Average size of the miss | "Off by $20k on average" |
| **MSE** | Average squared miss — heavily penalises large errors | Two $10k misses ≪ one $20k miss |
| **RMSE** | √MSE — same **units** as y | "Typically off by about $22k" |

🖼️ ![Regression metrics](images/L2_s35.png)
*Caption — Lecture 2, slide 35: the three common metrics.*

---

## T22 · Logistic regression — hypothesis (sigmoid)

🧠 **Imagine this:** A dimmer switch rather than an on/off switch. You feed in evidence (weight, tumor size…), the dimmer outputs a number between 0 and 1 — "how likely is *yes*?" — and you decide *yes* if it's above 0.5.

📖 **Bookish:** Logistic regression is **a classification algorithm, not a regression**, despite its name. Linear regression is often not useful for classification because `h_θ(x)` can be a large positive or negative number, while the probability must be in `0 ≤ h_θ(x) ≤ 1`. So we pass the linear score through the **sigmoid (logistic) function**:
```
h_θ(x) = g(θᵀx) = 1 / (1 + e^(−θᵀx))        g(z) = 1 / (1 + e^(−z)) = e^z / (1+e^z)
Decision rule (threshold 0.5):  if h_θ(x) ≥ 0.5 predict y = 1;   if h_θ(x) < 0.5 predict y = 0
```
🙂 **Easy:** linear score → squash into 0–1 → threshold at 0.5.

🌍 **Example:** probability that a person is **obese** from weight (slide 26); **benign (0) vs malignant (1) tumor** (slide 25).

🖼️ ![Why not linear for classification](images/L2_s26.png)
*Caption — Lecture 2, slide 26: a straight line goes to ±∞ but a probability must stay between 0 and 1.*

🖼️ ![Sigmoid S-curve](images/L2_s28.png)
*Caption — Lecture 2, slide 28: hypothesis rule (≥0.5 → y=1) and the S-shaped sigmoid; σ(0) = 0.5.*

### Geometric intuition (Lecture 2 slide 27)
🧠 **Imagine this:** Draw a straight wall (a line/plane) between two crowds. Everyone on one side is a "+1", everyone on the other a "−1". A point is correctly placed if it is on the side that matches its label.

📖 **Bookish:** For linearly separable data the separating plane is `wᵀx + b = 0`. The slide labels positive class y = +1 and negative class y = −1 and checks each point with the product **y·wᵀx**:
| Case (slide 27) | Label y | Sign of wᵀx | y·wᵀx | Meaning |
|---|---|---|---|---|
| Case 1 | +1 | > 0 | **> 0** | Correctly classified |
| Case 2 | −1 | < 0 | **> 0** | Correctly classified |
| Case 3 | −1 | > 0 | **< 0** | **Mis**classified |

🙂 **Easy:** if label and side agree, the product is positive; if they disagree, it is negative. *(The slide's last line about a sum over i is partly illegible in the scan, so I have left it out.)*

🖼️ ![Geometric intuition](images/L2_s27.png)
*Caption — Lecture 2, slide 27: handwritten geometric and mathematical intuition for a linear separator and the y·wᵀx test.*

**Properties:** output always in (0,1); g(0)=0.5; z→+∞ ⇒ g→1; z→−∞ ⇒ g→0; **g(−z) = 1 − g(z)**. The **decision boundary** is where θᵀx = 0 (since g(0)=0.5).

### Derivative of the sigmoid (slide 29)
🖼️ ![Sigmoid derivative](images/L2_s29.png)
*Caption — Lecture 2, slide 29: g′(z) = g(z)(1 − g(z)).*
`g′(z) = g(z)·(1 − g(z))` — easy to compute from the output itself; max value 0.25 at z=0.

### Types of classification here

| Type | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Binary** | y ∈ {0,1}; 0 = negative class, 1 = positive class | Two outcomes | Benign vs malignant |
| **Multi-class** | y ∈ {0,1,2,3,…}; a threshold is defined to classify | Many outcomes | Digits |

---

## T23 · Logistic regression — cost function and maximum likelihood

🧠 **Imagine this:** A weather forecaster says "99 % sure it will rain" and it stays dry. They should be punished **a lot**. If they said "55 %" they get a small slap. Log-loss does exactly this.

📖 **Why not squared error? (slide 30)** The linear-regression cost is **convex** (one bowl, one minimum). Plugging the **non-linear sigmoid** into it gives a **non-convex** cost with **local minima**, so gradient descent can get stuck.

🖼️ ![Convex vs non-convex](images/L2_s30.png)
*Caption — Lecture 2, slide 30: convex cost (single global minimum) vs non-convex (local minima).*

📖 **Logistic cost (slide 31):**
```
Cost(h(x), y) = −log( h(x) )        if y = 1
              = −log( 1 − h(x) )    if y = 0
J(θ) = (1/m) Σ Cost(h(x⁽ⁱ⁾), y⁽ⁱ⁾) = −(1/m) Σ [ y⁽ⁱ⁾ log h(x⁽ⁱ⁾) + (1 − y⁽ⁱ⁾) log(1 − h(x⁽ⁱ⁾)) ]
```
🖼️ ![Logistic cost](images/L2_s31.png)
*Caption — Lecture 2, slide 31: if y=1 and h→1 then cost→0, but h→0 makes cost→∞; mirror for y=0.*

🙂 **Easy:** right and confident → cost ≈ 0; wrong and confident → cost huge.

### Maximum likelihood (slides 32–33)
📖 **Likelihood:** how likely the observed data is under the model. Instead of minimising an average loss, **logistic regression maximises the likelihood of the training set.**
```
P(y=1 | x;θ) = h_θ(x)         P(y=0 | x;θ) = 1 − h_θ(x)
p(y | x;θ) = h_θ(x)^y · (1 − h_θ(x))^(1−y)
L(θ)  = Π_{i=1..m} h_θ(x⁽ⁱ⁾)^{y⁽ⁱ⁾} (1 − h_θ(x⁽ⁱ⁾))^{1−y⁽ⁱ⁾}
ℓ(θ)  = log L(θ) = Σ [ y⁽ⁱ⁾ log h(x⁽ⁱ⁾) + (1−y⁽ⁱ⁾) log(1 − h(x⁽ⁱ⁾)) ]       and   J(θ) = −ℓ(θ)/m
```
🖼️ ![Likelihood](images/L2_s33.png)
*Caption — Lecture 2, slide 33: likelihood L(θ) and log-likelihood ℓ(θ).*

🙂 **Easy:** maximising the log-likelihood is the **same** as minimising the log-loss J(θ). We take logs to turn a long product into a sum (a product of many small numbers underflows).

---------------------------end of quiz1---------------------------
---

## T24 · Pros and cons of logistic regression

📖 **Slide 34:**

| ✅ Advantages | ❌ Disadvantages |
|---|---|
| Highly interpretable | Presumes a linear relationship between the features and the **log-odds** of the response |
| Training and prediction are fast | Generally not competitive with the best supervised methods |
| No tuning required (excluding regularization) | Can't automatically learn feature interactions |
| Features don't need scaling *(slide's claim)* | |
| Works with few observations | |
| Outputs **well-calibrated predicted probabilities** | |

---

## T25 · Bias–variance and the trade-off `[TEACHER-FLAGGED: "study bias maybe?"]`

🧠 **Imagine this:** Archery. **High bias** = all arrows land far from the bull's-eye in the same wrong spot (too simple a bow). **High variance** = arrows scatter wildly, shaped by every gust of wind (too sensitive). You want arrows tight *and* centred.

📖 **Bookish (slides 36–37):**
- **Bias:** the difference between the model's prediction and the correct value. **High bias** → large error on **both training and testing** data; the model is too simple/linear → **underfitting** (the data is fitted by a straight line).
- **Variance:** variability of the model's prediction for a given data point (spread). **High variance** → very complex fit to training data; **very low training error but high test error** → **overfitting**.
- **Trade-off:** too simple (linear equation) → high bias, low variance. Too complex (high-degree equation) → high variance, low bias. The sweet spot in between gives low error on training **and** testing data. *"An algorithm can't be more complex and less complex at the same time."*

| Case | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **Underfitting (high bias)** | Hypothesis too simple; poor fit on train and test | Too lazy a model | Straight line through a curved pattern |
| **Good fit** | Low train error and low test error | Just right | Quadratic through a gentle curve |
| **Overfitting (high variance)** | Fits noise; great train, bad test | Memorised the exam | Degree-4+ squiggle through every dot |

🖼️ ![Bias variance fits](images/L2_s36.png)
*Caption — Lecture 2, slide 36: left = underfit (high bias), middle = good fit, right = high-degree overfit (high variance).*

🖼️ ![Bias variance trade-off](images/L2_s37.png)
*Caption — Lecture 2, slide 37: as model complexity grows, bias² falls and variance rises; test error is lowest at the sweet spot.*

⚠️ **Trap — diagnosis table:**

| Train error | Test error | Diagnosis | Typical fix |
|---|---|---|---|
| High | High | High bias / underfit | More features, richer model |
| Low | High | High variance / overfit | Regularization, simpler model, more data, cross-validation |
| Low | Low (close) | Good | — |

---

## T26 · Regularization: L1, L2, Elastic Net

🧠 **Imagine this:** A taxi meter for weights — the bigger your weights, the more you pay. The model now has to earn its large weights, so it avoids the wild, spiky fits that cause overfitting.

📖 **Bookish (slide 38):** Regularization **adds a penalty on the size of the weights to the cost function** (λ controls the strength):
```
L1 / Lasso :  Cost = (1/2m) Σ (yᵢ − h(xᵢ))² + λ Σ |wᵢ|
L2 / Ridge :  Cost = (1/2m) Σ (yᵢ − h(xᵢ))² + λ Σ wᵢ²
Elastic Net:  Cost = (1/2m) Σ (yᵢ − h(xᵢ))² + λ1 Σ |wᵢ| + λ2 Σ wᵢ²
```
(sums over weights i = 1..n; the bias w0 is not penalised in the slide's formulas).

🖼️ ![Regularization](images/L2_s38.png)
*Caption — Lecture 2, slide 38: the three regularised cost functions.*

| Type | 📖 Bookish | 🙂 Easy | 🌍 Example |
|---|---|---|---|
| **L1 (Lasso)** | Penalty = λ × sum of **absolute** weights | Charge per unit of weight | w=[3,−2], λ=0.5 → penalty 2.5 |
| **L2 (Ridge)** | Penalty = λ × sum of **squared** weights | Charge grows fast for big weights | same w → penalty 6.5 |
| **Elastic Net** | Both penalties, with λ1 and λ2 | Mix of the two | λ1=0.5, λ2=0.1 → 3.8 |

**Effect of λ:** λ = 0 → ordinary least squares (may overfit); **very large λ** → weights shrink toward 0 → **underfit (high bias)**.
**(beyond slides)** L1 tends to push some weights to **exactly zero** (acts like feature selection); L2 shrinks all weights smoothly and punishes one huge weight more than several small ones.

---

## T27 · Autoregression (AR) model

🧠 **Imagine this:** Predicting tomorrow's temperature from today's and yesterday's — the data *explains itself* using its own past.

📖 **Bookish (slide 39):** AR models explain data by looking at its **own past values**; used to understand and predict **time-series** data.
```
AR(1):  X_t = c + φ · X_(t−1) + ε_t
AR(p):  X_t = c + φ1·X_(t−1) + φ2·X_(t−2) + … + φp·X_(t−p) + ε_t
```
`c` = constant, `φ` = coefficients, `ε_t` = noise/error, `p` = order (how many past values are used).

🙂 **Easy:** predict the next value from the last p values.

🌍 **Example:** finance (stock series), weather forecasts.

🖼️ ![Autoregression](images/L2_s39.png)
*Caption — Lecture 2, slide 39: equations of AR(1) and AR(p).*

| Type | 📖 Bookish | 🙂 Easy |
|---|---|---|
| **AR(1)** | Next value depends on the previous **one** value | Yesterday predicts today |
| **AR(p)** | Next value depends on the previous **p** values | Last p days predict today |

⚠️ **Trap:** AR uses the **same series' past** as inputs; ordinary linear regression uses **other** variables as inputs.

---

# PART III — MATH PROBLEM BANKS

Every formula in the slides has its own bank. Problem styles are tagged: **[plug-in]**, **[word]**, **[conceptual]**, **[find-the-unknown]**, **[comparison]**. Every answer was recomputed in code before writing.

**Formula list:** F1 Loss · F2 SSE/MSE cost · F3 Numerical (means) solution · F4 Normal equation · F5 Gradient descent (1 feature) · F6 Gradient descent (many features) · F7 Epochs / iterations / SGD · F8 MAE-MSE-RMSE · F9 Sigmoid · F10 Sigmoid derivative · F11 Log-loss cost · F12 Likelihood · F13 Regularization · F14 Autoregression

---

## F1 · Loss functions (zero-one and squared)
```
Squared loss:  l(y, ŷ) = (y − ŷ)²          Zero-one loss:  l(y, ŷ) = 0 if y = ŷ, else 1
```

**F1-1 [plug-in]** Actual y = 10, predicted ŷ = 7. Squared loss?
1. Gap = y − ŷ = 10 − 7 = 3
2. Square it: 3² = 9
**Final answer: 9**

**F1-2 [plug-in]** y = 3.5, ŷ = 5. Squared loss?
1. Gap = 3.5 − 5 = −1.5
2. Square: (−1.5)² = 2.25
**Final answer: 2.25** (sign disappears after squaring)

**F1-3 [word]** A model predicts a house at 250 (thousand $); it actually sold for 245. Find the loss.
1. y = 245, ŷ = 250 → gap = −5
2. Loss = (−5)² = 25
**Final answer: 25 (in thousand-dollars²)**

**F1-4 [find-the-unknown]** The squared loss is 16 and the model predicted ŷ = 9. What could the true y be?
1. (y − 9)² = 16
2. y − 9 = +4 or −4
3. y = 13 or y = 5
**Final answer: y = 13 or y = 5** (a square root has two signs — the loss alone does not tell you whether you over- or under-predicted)

**F1-5 [word, zero-one]** A spam filter: truth = [1, 1, 0, 0, 1], predictions = [1, 0, 0, 1, 1]. Total and average zero-one loss?
1. Compare position by position: 1=1 → 0; 1≠0 → 1; 0=0 → 0; 0≠1 → 1; 1=1 → 0
2. Total = 0 + 1 + 0 + 1 + 0 = 2
3. Average = 2 / 5 = 0.4 (error rate); accuracy = 1 − 0.4 = 0.6
**Final answer: total 2, average 0.4, accuracy 60 %**

**F1-6 [comparison]** Model A makes errors [2, 2, 2, 2]; Model B makes errors [0, 0, 0, 8]. Compare total absolute error and total squared loss.
1. Absolute: A = 8, B = 8 → tie
2. Squared: A = 4+4+4+4 = 16; B = 0+0+0+64 = 64
3. B's one large mistake is punished 4× more
**Final answer: equal absolute error (8 = 8) but squared loss A = 16 vs B = 64** — squared loss punishes big errors much more.

---

## F2 · Cost on a line:  E = (1/N) Σ [ yⁿ − (w·xⁿ + b) ]²
Data for F2-1, F2-2, F2-6: x = [1, 2, 3], y = [2, 4, 5].

**F2-1 [plug-in]** w = 1.5, b = 0.5. Find E.
1. Predictions g(x) = 1.5x + 0.5 → [2.0, 3.5, 5.0]
2. Errors y − g = [0, 0.5, 0]
3. Squared = [0, 0.25, 0]; sum = 0.25
4. E = 0.25 / 3 = 0.0833
**Final answer: E ≈ 0.0833**

**F2-2 [plug-in]** w = 2, b = 0. Find SSE and MSE.
1. Predictions = [2, 4, 6]
2. Errors = [0, 0, −1]; squares = [0, 0, 1]
3. SSE = 1; MSE = 1/3 = 0.3333
**Final answer: SSE = 1, MSE ≈ 0.3333**

**F2-3 [word]** Ice-cream shop: temperature x = [20, 25, 30] °C, sales y = [40, 55, 70]. A student fits sales = 2.5·temp − 10. Find E.
1. Predictions: 2.5·20−10 = 40; 2.5·25−10 = 52.5; 2.5·30−10 = 65
2. Errors: 40−40 = 0; 55−52.5 = 2.5; 70−65 = 5
3. Squares: 0, 6.25, 25 → sum = 31.25
4. E = 31.25 / 3 = 10.4167
**Final answer: E ≈ 10.42**

**F2-4 [find-the-unknown]** A fit on N = 4 points has E = 0.5. What is the SSE?
1. E = SSE / N → SSE = E × N
2. SSE = 0.5 × 4 = 2
**Final answer: SSE = 2**

**F2-5 [conceptual]** Two errors are +2 and −2. Why do we square instead of just adding them?
1. Sum of raw errors = +2 + (−2) = 0 → looks "perfect", but both points are missed
2. Sum of squares = 4 + 4 = 8 → shows the real misfit
**Final answer:** squaring stops positive and negative errors cancelling and punishes large misses more.

**F2-6 [comparison]** Compare model 1 (w = 1.5, b = 0.5) with model 2 (w = 1, b = 1) on the F2 data.
1. Model 1: E = 0.0833 (from F2-1)
2. Model 2 predictions = [2, 3, 4]; errors = [0, 1, 1]; squares sum = 2; E = 2/3 = 0.6667
3. Smaller E is the better fit
**Final answer: model 1 (E 0.0833) beats model 2 (E 0.6667).**

---

## F3 · Numerical (means) solution
```
b = ( ⟨xy⟩ − ⟨x⟩⟨y⟩ ) / ( ⟨x²⟩ − ⟨x⟩² )          a = ⟨y⟩ − b⟨x⟩          ⟨f⟩ = (1/N) Σ f
```

**F3-1 [plug-in]** x = [1,2,3,4,5], y = [2,4,5,4,5]. Find a, b and predict at x = 6.
1. ⟨x⟩ = 15/5 = 3; ⟨y⟩ = 20/5 = 4
2. xy = [2, 8, 15, 16, 25] → ⟨xy⟩ = 66/5 = 13.2
3. x² = [1,4,9,16,25] → ⟨x²⟩ = 55/5 = 11
4. b = (13.2 − 3·4) / (11 − 3²) = 1.2 / 2 = 0.6
5. a = 4 − 0.6·3 = 2.2
6. Predict x = 6: 2.2 + 0.6·6 = 5.8
**Final answer: y = 2.2 + 0.6x; ŷ(6) = 5.8**

**F3-2 [word — the slide-4 house data]** Square feet x = [1400,1600,1700,1875,1100,1550,2350,2450,1425,1700]; price y (in $1000s) = [245,312,279,308,199,219,405,324,319,255]. Fit the line and predict the price of a 2000 sq ft house.
1. Σx = 17150 → ⟨x⟩ = 1715; Σy = 2865 → ⟨y⟩ = 286.5
2. ⟨xy⟩ = 508 597.5; ⟨x²⟩ = 3 098 375
3. Numerator: ⟨xy⟩ − ⟨x⟩⟨y⟩ = 508 597.5 − 1715·286.5 = 508 597.5 − 491 347.5 = 17 250
4. Denominator: ⟨x²⟩ − ⟨x⟩² = 3 098 375 − 2 941 225 = 157 150
5. b = 17 250 / 157 150 = 0.10977
6. a = 286.5 − 0.10977·1715 = 98.248
7. ŷ(2000) = 98.248 + 0.10977·2000 = 317.78
**Final answer: price ≈ 98.25 + 0.1098·sqft; a 2000 sq ft house ≈ $317,800** (each extra sq ft ≈ +$110).

**F3-3 [word]** Study hours x = [1,2,3], exam scores y = [50,60,70]. Find the line and the score for 4 hours.
1. ⟨x⟩ = 2; ⟨y⟩ = 60
2. xy = [50,120,210] → ⟨xy⟩ = 380/3 = 126.667; ⟨x²⟩ = 14/3 = 4.667
3. b = (126.667 − 2·60) / (4.667 − 4) = 6.667 / 0.667 = 10
4. a = 60 − 10·2 = 40
5. ŷ(4) = 40 + 10·4 = 80
**Final answer: score = 40 + 10·hours; 4 h → 80.** (The points lie exactly on a line, so error = 0.)

**F3-4 [find-the-unknown]** (a) ⟨x⟩ = 4, ⟨y⟩ = 10, b = 2.5. Find a. (b) a = 3, b = 2, ⟨x⟩ = 5. Find ⟨y⟩.
1. (a) a = ⟨y⟩ − b⟨x⟩ = 10 − 2.5·4 = 10 − 10 = 0
2. (b) ⟨y⟩ = a + b⟨x⟩ = 3 + 2·5 = 13
**Final answer: (a) a = 0; (b) ⟨y⟩ = 13.** The fitted line always passes through the point (⟨x⟩, ⟨y⟩).

**F3-5 [conceptual]** For x = [1,2,3], y = [5,5,5] compute b and say what it means.
1. ⟨x⟩ = 2, ⟨y⟩ = 5, ⟨xy⟩ = (5+10+15)/3 = 10, ⟨x²⟩ = 14/3
2. Numerator: 10 − 2·5 = 0 → b = 0
3. a = 5 − 0 = 5
**Final answer: b = 0, a = 5.** If ⟨xy⟩ = ⟨x⟩⟨y⟩ the slope is zero: x tells you nothing about y; the best guess is the average of y.

**F3-6 [comparison]** x = [1,2,3], y = [2,3,5]. Solve with the numerical method and compare with Problem F4-1.
1. ⟨x⟩ = 2; ⟨y⟩ = 10/3 = 3.3333; ⟨xy⟩ = 23/3 = 7.6667; ⟨x²⟩ = 14/3 = 4.6667
2. b = (7.6667 − 2·3.3333) / (4.6667 − 4) = 1 / 0.6667 = 1.5
3. a = 3.3333 − 1.5·2 = 0.3333
**Final answer: a = 0.3333, b = 1.5 — identical to the normal-equation answer β = [0.3333, 1.5].** Two methods, same answer, and neither "learns" iteratively.

---

## F4 · Normal equation:  β = (XᵀX)⁻¹ Xᵀ y
For one feature: `XᵀX = [[N, Σx],[Σx, Σx²]]`, `Xᵀy = [Σy, Σxy]ᵀ`. For a 2×2 matrix `[[p,q],[r,s]]`, inverse = `(1/(ps − qr))·[[s,−q],[−r,p]]`.

**F4-1 [plug-in]** x = [1,2,3], y = [2,3,5]. Find β.
1. N = 3, Σx = 6, Σx² = 14, Σy = 10, Σxy = 2+6+15 = 23
2. XᵀX = [[3,6],[6,14]]; Xᵀy = [10, 23]
3. det = 3·14 − 6·6 = 42 − 36 = 6
4. Inverse = (1/6)[[14,−6],[−6,3]]
5. β0 = (14·10 − 6·23)/6 = (140 − 138)/6 = 0.3333
6. β1 = (−6·10 + 3·23)/6 = (−60 + 69)/6 = 1.5
**Final answer: β = [0.3333, 1.5]** → ŷ = 0.3333 + 1.5x

**F4-2 [plug-in]** x = [0,1,2,3], y = [1,3,5,7]. Find β.
1. N = 4, Σx = 6, Σx² = 14, Σy = 16, Σxy = 0+3+10+21 = 34
2. det = 4·14 − 36 = 20
3. β0 = (14·16 − 6·34)/20 = (224 − 204)/20 = 1
4. β1 = (−6·16 + 4·34)/20 = (−96 + 136)/20 = 2
**Final answer: β = [1, 2]** → ŷ = 1 + 2x (exact fit)

**F4-3 [conceptual / dimensions]** You have 1000 training examples and 1 feature. What are the shapes of X, XᵀX and Xᵀy? What if there are 3 features?
1. Add the bias column of 1s: X is 1000 × 2
2. XᵀX = [2×1000][1000×2] = 2 × 2
3. Xᵀy = [2×1000][1000×1] = 2 × 1
4. With 3 features: X is 1000 × 4, XᵀX is 4 × 4, Xᵀy is 4 × 1
**Final answer: 2×2 and 2×1 (one feature); 4×4 and 4×1 (three features).** The size of XᵀX depends on the number of features, **not** the number of examples.

**F4-4 [find-the-unknown]** XᵀX = [[4,10],[10,30]] and Xᵀy = [14, 39]. Find β, and say which x values could produce this.
1. det = 4·30 − 10·10 = 20
2. β0 = (30·14 − 10·39)/20 = (420 − 390)/20 = 1.5
3. β1 = (−10·14 + 4·39)/20 = (−140 + 156)/20 = 0.8
4. N = 4, Σx = 10, Σx² = 30 → e.g., x = [1,2,3,4] (with y = [2,3,5,4], Σy = 14, Σxy = 39)
**Final answer: β = [1.5, 0.8]**

**F4-5 [conceptual]** All x values equal 2: x = [2,2,2]. What happens to the normal equation?
1. N = 3, Σx = 6, Σx² = 12 → XᵀX = [[3,6],[6,12]]
2. det = 3·12 − 6·6 = 36 − 36 = 0
3. det = 0 → XᵀX is not invertible
**Final answer: the inverse does not exist.** With no variation in x you cannot work out a slope (also seen with duplicate features). A pseudo-inverse can help to some extent (slide 22).

**F4-6 [comparison — cost of the two methods]** Compare the O(n³) normal equation for n = 100 and n = 10 000 features.
1. n = 100 → 100³ = 10⁶ operations
2. n = 10 000 → (10⁴)³ = 10¹² operations
3. Ratio = 10¹² / 10⁶ = 10⁶ times more
**Final answer: the normal equation becomes ~a million times costlier — use gradient descent for very many features, the normal equation for few.**

---

## F5 · Gradient descent, one feature
```
h = θ0 + θ1·x        J = (1/2m) Σ (h − y)²
θ0 := θ0 − α·(1/m) Σ (h − y)           θ1 := θ1 − α·(1/m) Σ (h − y)·x       (update both together)
```
Data for F5-1 … F5-6: x = [1,2,3], y = [2,4,6], m = 3.

**F5-1 [plug-in]** Cost at θ = [0, 0].
1. h = 0 for all → errors h − y = [−2, −4, −6]
2. Squares = [4, 16, 36] → sum = 56
3. J = 56 / (2·3) = 9.3333
**Final answer: J = 9.333**

**F5-2 [plug-in / comparison]** Cost at θ = [1, 1] and at θ = [0, 2]; which is better?
1. θ = [1,1]: h = [2,3,4]; errors = [0,−1,−2]; squares sum = 5; J = 5/6 = 0.8333
2. θ = [0,2]: h = [2,4,6]; errors = 0; J = 0
**Final answer: J(1,1) = 0.8333; J(0,2) = 0 → θ = [0,2] is the perfect fit (global minimum).**

**F5-3 [plug-in — one step, α = 0.1, start θ = [0,0]]**
1. Errors (h − y) = [−2,−4,−6]
2. ∂J/∂θ0 = (1/3)(−2−4−6) = −4
3. ∂J/∂θ1 = (1/3)(−2·1 − 4·2 − 6·3) = (1/3)(−28) = −9.3333
4. θ0 = 0 − 0.1·(−4) = 0.4
5. θ1 = 0 − 0.1·(−9.3333) = 0.9333
6. New cost: h = [1.3333, 2.2667, 3.2]; errors = [−0.6667, −1.7333, −2.8]; squares = [0.4444, 3.0044, 7.84] sum 11.2889; J = 11.2889/6 = 1.8815
**Final answer: θ = [0.4, 0.9333]; J fell from 9.333 to 1.882.** ✅ cost went down.

**F5-4 [plug-in — second step]** Continue from θ = [0.4, 0.9333], α = 0.1.
1. h = 0.4 + 0.9333x = [1.3333, 2.2667, 3.2]; errors = [−0.6667, −1.7333, −2.8]
2. ∂J/∂θ0 = (−0.6667 − 1.7333 − 2.8)/3 = −5.2/3 = −1.7333
3. ∂J/∂θ1 = (−0.6667·1 − 1.7333·2 − 2.8·3)/3 = (−12.5333)/3 = −4.1778
4. θ0 = 0.4 + 0.1·1.7333 = 0.5733
5. θ1 = 0.9333 + 0.1·4.1778 = 1.3511
6. J = 0.4028
**Final answer: θ = [0.5733, 1.3511]; J = 0.4028.** The steps get smaller as the slope flattens → approaching convergence (true minimum θ = [0, 2]).

**F5-5 [find-the-unknown]** In one step θ0 moved from 0 to 0.2 and the gradient ∂J/∂θ0 was −4. What was α? If another run's cost *rose* each step, what does that signal?
1. Update: θ0_new = θ0 − α·gradient → 0.2 = 0 − α·(−4) = 4α
2. α = 0.2 / 4 = 0.05
3. If J increases every iteration, the steps overshoot the minimum
**Final answer: α = 0.05; rising cost means α is too large (reduce it).**

**F5-6 [comparison — simultaneous vs wrong update]** From θ = [0,0], α = 0.1, compute the new θ1 (a) correctly and (b) using the already-updated θ0.
1. (a) Correct: both gradients use θ = [0,0] → θ1 = 0.9333 (from F5-3)
2. (b) Incorrect: θ0 first becomes 0.4; now h = 0.4 + 0·x = 0.4 → errors = [0.4−2, 0.4−4, 0.4−6] = [−1.6, −3.6, −5.6]
3. ∂J/∂θ1 = (−1.6·1 − 3.6·2 − 5.6·3)/3 = −25.6/3 = −8.5333
4. θ1 = 0 + 0.1·8.5333 = 0.8533
**Final answer: correct θ1 = 0.9333; wrong (non-simultaneous) θ1 = 0.8533.** The results differ, so the slide marks the second way "Incorrect".

---

## F6 · Gradient descent, many features
```
h_θ(x) = θ0 + θ1x1 + … + θnxn = θᵀx  (x0 = 1)          J = (1/2m) Σ (h − y)²
θj := θj − α·(1/m) Σ (h(x⁽ⁱ⁾) − y⁽ⁱ⁾)·xⱼ⁽ⁱ⁾          for every j = 0..n, all together
```

**F6-1 [plug-in]** θ = [2, 3, −1], x = [1, 4, 5] (x0 = 1). Find h.
1. h = θ0·x0 + θ1·x1 + θ2·x2 = 2·1 + 3·4 + (−1)·5
2. = 2 + 12 − 5 = 9
**Final answer: h = 9**

**F6-2 [word]** House price (in $1000s) = 30 + 0.12·size + 5·rooms − 0.4·age. Predict for size = 1500 sq ft, rooms = 3, age = 10 years.
1. θ = [30, 0.12, 5, −0.4]; x = [1, 1500, 3, 10]
2. 30 + 0.12·1500 = 30 + 180 = 210
3. + 5·3 = 15 → 225
4. − 0.4·10 = −4 → 221
**Final answer: 221 → $221,000** (older houses lower the price because θ_age is negative)

**F6-3 [plug-in — one full step]** m = 2 examples, 2 features: x⁽¹⁾ = [1, 1, 2], y⁽¹⁾ = 6; x⁽²⁾ = [1, 2, 1], y⁽²⁾ = 5. Start θ = [0,0,0], α = 0.1.
1. h = 0 for both → errors (h − y) = [−6, −5]
2. Cost before: J = (36 + 25)/(2·2) = 15.25
3. ∂J/∂θ0 = (1/2)(−6·1 − 5·1) = −5.5
4. ∂J/∂θ1 = (1/2)(−6·1 − 5·2) = −8
5. ∂J/∂θ2 = (1/2)(−6·2 − 5·1) = −8.5
6. θ0 = 0 + 0.1·5.5 = 0.55; θ1 = 0 + 0.1·8 = 0.8; θ2 = 0 + 0.1·8.5 = 0.85
7. Cost after: h⁽¹⁾ = 0.55+0.8+1.7 = 3.05, h⁽²⁾ = 0.55+1.6+0.85 = 3.0; errors = [−2.95, −2.0]; J = (8.7025+4)/4 = 3.1756
**Final answer: θ = [0.55, 0.8, 0.85]; J dropped 15.25 → 3.176.**

**F6-4 [find-the-unknown]** With m = 3 and α = 0.1, parameter θ2 changed from 1.0 to 0.7. Find Σ(h − y)·x2.
1. Change = new − old = 0.7 − 1.0 = −0.3
2. Change = −α·(1/m)·S → −0.3 = −0.1·(1/3)·S
3. S = 0.3 · 3 / 0.1 = 9
**Final answer: Σ(h − y)x2 = 9** (positive → predictions were too high along feature 2, so θ2 was reduced).

**F6-5 [conceptual]** A dataset has n = 4 features and m = 100 examples. How many parameters are there and what is the size of X? Why include x0 = 1?
1. Parameters = n + 1 = 5 (θ0..θ4)
2. X has one row per example and one column per x0..x4 → 100 × 5
3. x0 = 1 turns the bias θ0 into just another weight, so h = θᵀx is a single clean dot product
**Final answer: 5 parameters; X is 100 × 5; x0 = 1 is the "augmented feature" in your notes.**

**F6-6 [comparison]** In F6-3 which parameter moved the most and why?
1. Moves: θ0 = 0.55, θ1 = 0.8, θ2 = 0.85
2. Each gradient is (error) × (that feature's values); θ2's feature values (2 and 1) multiplied the biggest errors, giving the largest gradient 8.5
**Final answer: θ2 moved most (0.85) because its gradient (−8.5) was largest; the bias θ0 multiplies x0 = 1 so it moves least.**

---

## F7 · Epochs, iterations, batch / stochastic / mini-batch
```
batches per epoch = ⌈ m / batch size ⌉          iterations = epochs × batches per epoch
Batch GD: batch size = m (1 update / epoch)     SGD: batch size = 1 (m updates / epoch)
SGD update: θj := θj − α·(ŷ⁽ⁱ⁾ − y⁽ⁱ⁾)·xⱼ⁽ⁱ⁾     (one example at a time, after shuffling)
```

**F7-1 [plug-in]** m = 1000, mini-batch size 100, 20 epochs. Updates per epoch and total iterations?
1. Batches per epoch = 1000 / 100 = 10
2. Iterations = 20 × 10 = 200
**Final answer: 10 per epoch, 200 in total.**

**F7-2 [plug-in]** SGD with m = 500, 10 epochs. How many weight updates?
1. Batch size = 1 → 500 batches per epoch
2. Iterations = 10 × 500 = 5000
**Final answer: 5000 updates.**

**F7-3 [plug-in]** Batch GD, 50 epochs. How many weight updates?
1. Batch size = m → 1 batch per epoch
2. Iterations = 50 × 1 = 50
**Final answer: 50 updates.**

**F7-4 [find-the-unknown]** Training ran 3000 iterations in 15 epochs on m = 6400 examples. What was the batch size?
1. Batches per epoch = 3000 / 15 = 200
2. Batch size = m / batches = 6400 / 200 = 32
**Final answer: batch size = 32.**

**F7-5 [word]** A dataset has 10 500 samples; batch size 500; 4 epochs. Then: a dataset with 1050 samples and batch size 100 — how many batches per epoch?
1. 10 500 / 500 = 21 batches per epoch → 4 × 21 = 84 iterations
2. 1050 / 100 = 10.5 → round up to 11 batches (the last holds the remaining 50)
**Final answer: 84 iterations; 11 batches per epoch for the second dataset.**

**F7-6 [plug-in — two SGD updates]** Model h = θ0 + θ1x, θ = [0,0], α = 0.1. Examples in shuffled order: (x=2, y=5) then (x=3, y=7). Apply SGD.
1. Example 1: h = 0 → (h − y) = −5. θ0 = 0 − 0.1·(−5)·1 = 0.5; θ1 = 0 − 0.1·(−5)·2 = 1.0
2. Example 2 uses the **new** θ: h = 0.5 + 1.0·3 = 3.5 → (h − y) = −3.5
3. θ0 = 0.5 + 0.1·3.5·1 = 0.85; θ1 = 1.0 + 0.1·3.5·3 = 2.05
**Final answer: after two steps θ = [0.85, 2.05].** (Each update uses one example, so the path is noisy — fine for SGD.)

---

## F8 · Regression metrics
```
MAE = (1/n) Σ |yᵢ − ŷᵢ|        MSE = (1/n) Σ (yᵢ − ŷᵢ)²        RMSE = √MSE
```

**F8-1 [plug-in]** y = [3, 5, 2.5, 7], ŷ = [2.5, 5, 4, 8]. Find MAE, MSE, RMSE.
1. Errors y − ŷ = [0.5, 0, −1.5, −1]
2. |errors| = [0.5, 0, 1.5, 1] → sum = 3.0 → MAE = 3.0/4 = 0.75
3. Squares = [0.25, 0, 2.25, 1] → sum = 3.5 → MSE = 0.875
4. RMSE = √0.875 = 0.9354
**Final answer: MAE = 0.75, MSE = 0.875, RMSE ≈ 0.935**

**F8-2 [word]** Actual prices (in $k) = [200, 250, 300]; predicted = [210, 240, 330]. Compute all three and interpret RMSE.
1. Errors = [−10, 10, −30]; |e| = [10, 10, 30] → MAE = 50/3 = 16.67
2. Squares = [100, 100, 900] → sum 1100 → MSE = 366.67
3. RMSE = √366.67 = 19.15
**Final answer: MAE ≈ 16.67, MSE ≈ 366.67, RMSE ≈ 19.15 → typical error ≈ $19k** (RMSE keeps the unit of y; MSE is in $k²).

**F8-3 [comparison — outliers]** Model A errors = [1,1,1,1]; Model B errors = [0,0,0,4]. Compare MAE, MSE, RMSE.
1. A: MAE = 1; MSE = 1; RMSE = 1
2. B: MAE = 4/4 = 1; MSE = 16/4 = 4; RMSE = 2
**Final answer: MAE ties (1 vs 1) but MSE 1 vs 4 and RMSE 1 vs 2 → MSE/RMSE punish the single big error.**

**F8-4 [find-the-unknown]** (a) RMSE = 5 with n = 4 predictions: find Σ(y−ŷ)². (b) MAE = 3 with n = 5: find Σ|y−ŷ|.
1. (a) MSE = RMSE² = 25 → Σ squares = 25 × 4 = 100
2. (b) Σ|e| = MAE × n = 3 × 5 = 15
**Final answer: (a) 100; (b) 15.**

**F8-5 [conceptual]** Why can't we use classification accuracy to judge a house-price regressor?
1. Predictions are continuous, so "exactly equal to the true price" almost never happens → accuracy ≈ 0 even for an excellent model
2. A prediction off by $1 and one off by $100 000 would both count as just "wrong"
**Final answer:** regression needs metrics that measure *how far off* (MAE, MSE, RMSE) — slide 35.

**F8-6 [comparison]** Model A errors = [3,3,3]; Model B errors = [1,1,6]. Which is better by MAE? By RMSE?
1. A: MAE = 3; MSE = 9; RMSE = 3
2. B: MAE = 8/3 = 2.667; MSE = (1+1+36)/3 = 12.667; RMSE = 3.559
3. B has lower MAE but higher RMSE
**Final answer: B wins on MAE (2.67 < 3); A wins on RMSE (3 < 3.56).** The "best" model depends on whether big errors are especially costly.

---

## F9 · Sigmoid and the 0.5 threshold
```
g(z) = 1 / (1 + e^(−z))         h_θ(x) = g(θᵀx)         predict 1 if h ≥ 0.5 (z ≥ 0), else 0
```

**F9-1 [plug-in]** Find g(0).
1. e⁰ = 1 → g(0) = 1/(1+1) = 0.5
**Final answer: 0.5** (the centre of the S-curve — the decision boundary).

**F9-2 [plug-in]** Find g(2) and g(−2).
1. g(2) = 1/(1+e⁻²) = 1/(1+0.1353) = 0.8808
2. g(−2) = 1/(1+e²) = 1/(1+7.389) = 0.1192
3. Check: 0.8808 + 0.1192 = 1
**Final answer: g(2) ≈ 0.8808, g(−2) ≈ 0.1192, and g(−z) = 1 − g(z).**

**F9-3 [plug-in]** θ = [−4, 1, 1], x = [1, 2, 3]. Find h and the predicted class.
1. z = θᵀx = −4·1 + 1·2 + 1·3 = 1
2. h = g(1) = 1/(1+e⁻¹) = 0.7311
3. 0.7311 ≥ 0.5 → predict 1
**Final answer: h ≈ 0.731 → class 1.**

**F9-4 [word]** A spam model gives score z = −1.5 for an email. Probability of spam and decision?
1. h = g(−1.5) = 1/(1 + e^1.5) = 1/(1 + 4.4817) = 0.1824
2. 0.1824 < 0.5 → predict 0 (not spam)
**Final answer: ≈ 18.2 % spam probability → classified "not spam".**

**F9-5 [find-the-unknown]** (a) For which z is g(z) = 0.8? (b) For which z is g(z) = 0.5?
1. (a) 0.8 = 1/(1+e⁻ᶻ) → 1 + e⁻ᶻ = 1.25 → e⁻ᶻ = 0.25 → z = −ln 0.25 = ln 4 = 1.3863
2. (b) 0.5 → e⁻ᶻ = 1 → z = 0
**Final answer: (a) z = ln 4 ≈ 1.386; (b) z = 0.**

**F9-6 [conceptual / decision boundary]** θ = [−3, 1] with x = [1, x1]. Where is the decision boundary? Classify x1 = 4 and x1 = 2.
1. z = −3 + x1; boundary where z = 0 ⇒ x1 = 3
2. x1 = 4: z = 1 → h = 0.7311 → class 1
3. x1 = 2: z = −1 → h = 0.2689 → class 0
**Final answer: boundary at x1 = 3; x1 = 4 → 1, x1 = 2 → 0.**

---

## F10 · Derivative of the sigmoid:  g′(z) = g(z)(1 − g(z))

**F10-1 [plug-in]** Find g′(0).
1. g(0) = 0.5
2. g′(0) = 0.5 × 0.5 = 0.25
**Final answer: 0.25** (the steepest point of the S-curve).

**F10-2 [plug-in]** Find g′(2).
1. g(2) = 0.8808, 1 − g(2) = 0.1192
2. g′(2) = 0.8808 × 0.1192 = 0.1050
**Final answer: ≈ 0.105**

**F10-3 [plug-in / symmetry]** Find g′(−2) and compare with g′(2).
1. g(−2) = 0.1192, 1 − g(−2) = 0.8808
2. g′(−2) = 0.1192 × 0.8808 = 0.1050
**Final answer: g′(−2) = g′(2) ≈ 0.105 — the slope is symmetric.**

**F10-4 [word / conceptual]** A neuron's pre-activation is z = 5. How big is the gradient? What does it imply for learning?
1. g(5) = 0.9933; 1 − g = 0.0067
2. g′(5) = 0.9933 × 0.0067 = 0.00665
**Final answer: ≈ 0.0066 — almost flat, so learning there is very slow (the curve is saturated).**

**F10-5 [find-the-unknown]** (a) g(z) = 0.6 → g′(z)? (b) g′(z) = 0.21 → what could g(z) be?
1. (a) g′ = 0.6 × 0.4 = 0.24
2. (b) g(1−g) = 0.21 → g² − g + 0.21 = 0 → g = (1 ± √(1 − 0.84))/2 = (1 ± 0.4)/2
3. g = 0.7 or g = 0.3
**Final answer: (a) 0.24; (b) g = 0.7 or 0.3** (the two are mirror images).

**F10-6 [derivation check]** Show g′(z) = g(1−g) from g = (1+e⁻ᶻ)⁻¹, and verify at z = 1 numerically.
1. g′ = −(1+e⁻ᶻ)⁻² · (−e⁻ᶻ) = e⁻ᶻ / (1+e⁻ᶻ)²
2. Write as [1/(1+e⁻ᶻ)] · [e⁻ᶻ/(1+e⁻ᶻ)] = g · (1 − g), because 1 − g = e⁻ᶻ/(1+e⁻ᶻ)
3. At z = 1: g = 0.7311 → g(1−g) = 0.7311 × 0.2689 = 0.1966
4. A numerical slope (g(1.001) − g(0.999))/0.002 ≈ 0.19661 ✓
**Final answer: g′(1) ≈ 0.1966, matching the formula.**

---

## F11 · Logistic (log-loss) cost
```
Cost = −ln(h)        if y = 1                    J = −(1/m) Σ [ y·ln(h) + (1−y)·ln(1−h) ]
Cost = −ln(1 − h)    if y = 0                    (natural logarithm)
```

**F11-1 [plug-in]** y = 1: find the cost for h = 0.9 and h = 0.1.
1. h = 0.9: −ln 0.9 = 0.1054
2. h = 0.1: −ln 0.1 = 2.3026
**Final answer: 0.1054 (confident and right) vs 2.3026 (confident and wrong).**

**F11-2 [plug-in]** y = 0: find the cost for h = 0.2 and h = 0.99.
1. h = 0.2: −ln(1 − 0.2) = −ln 0.8 = 0.2231
2. h = 0.99: −ln(0.01) = 4.6052
**Final answer: 0.2231 and 4.6052.**

**F11-3 [plug-in — full J]** m = 3: y = [1, 0, 1], h = [0.9, 0.2, 0.7]. Find J.
1. Example 1 (y=1): −ln 0.9 = 0.1054
2. Example 2 (y=0): −ln 0.8 = 0.2231
3. Example 3 (y=1): −ln 0.7 = 0.3567
4. Sum = 0.6852
5. J = 0.6852 / 3 = 0.2284
**Final answer: J ≈ 0.2284**

**F11-4 [comparison]** Same labels y = [1,0,1]. Model B gives h = [0.6, 0.4, 0.5]. Which model is better?
1. B: −ln 0.6 = 0.5108; y=0 → −ln(1−0.4) = −ln 0.6 = 0.5108; −ln 0.5 = 0.6931
2. Sum = 1.7148; J_B = 1.7148 / 3 = 0.5716
3. J_A = 0.2284 (F11-3)
**Final answer: A is better (0.2284 < 0.5716).** Lower cost = better.

**F11-5 [conceptual — vs squared error]** y = 1 but the model says h = 0.01. Compare squared loss with log-loss.
1. Squared: (1 − 0.01)² = 0.9801
2. Log-loss: −ln 0.01 = 4.6052
3. Squared loss can never exceed 1 here; log-loss → ∞ as h → 0
**Final answer: 0.9801 vs 4.6052 — log-loss punishes confident wrong answers much harder (and keeps the cost convex).**

**F11-6 [find-the-unknown]** (a) y = 1 and cost = 0.6931: find h. (b) y = 0 and cost = 0.3567: find h.
1. (a) −ln h = 0.6931 → h = e^(−0.6931) = 0.5
2. (b) −ln(1−h) = 0.3567 → 1 − h = e^(−0.3567) = 0.7 → h = 0.3
**Final answer: (a) h = 0.5 (maximum uncertainty); (b) h = 0.3.**

---

## F12 · Likelihood and log-likelihood
```
L(θ) = Π h^y · (1−h)^(1−y)        ℓ(θ) = ln L = Σ [ y ln h + (1−y) ln(1−h) ]        J = −ℓ / m
```
For a labeled example the factor is **h** if y = 1 and **1 − h** if y = 0.

**F12-1 [plug-in]** y = [1,0,1], h = [0.9, 0.2, 0.7]. Find L, ℓ and J.
1. Factors: 0.9, (1−0.2) = 0.8, 0.7
2. L = 0.9 × 0.8 × 0.7 = 0.504
3. ℓ = ln 0.504 = −0.6852
4. J = −ℓ/m = 0.6852/3 = 0.2284
**Final answer: L = 0.504, ℓ = −0.6852, J = 0.2284** (matches F11-3 — maximising ℓ = minimising J).

**F12-2 [plug-in]** m = 2: y = [1, 0], h = [0.6, 0.3].
1. Factors: 0.6, (1−0.3) = 0.7
2. L = 0.42; ℓ = ln 0.42 = −0.8675; J = 0.8675/2 = 0.4338
**Final answer: L = 0.42, ℓ ≈ −0.8675, J ≈ 0.4338.**

**F12-3 [comparison — maximum likelihood]** Models A (h = [0.9,0.2,0.7]) and B (h = [0.6,0.4,0.5]) on y = [1,0,1]. Which has higher likelihood?
1. L_A = 0.504 (F12-1)
2. B factors: 0.6, (1−0.4) = 0.6, 0.5 → L_B = 0.18; ℓ_B = −1.7148
**Final answer: A (0.504 > 0.18) — maximum likelihood picks A.**

**F12-4 [find-the-unknown]** One example. (a) y = 1, L = 0.8: find h. (b) y = 0, L = 0.8: find h.
1. (a) factor = h → h = 0.8
2. (b) factor = 1 − h → 1 − h = 0.8 → h = 0.2
**Final answer: (a) 0.8; (b) 0.2.**

**F12-5 [conceptual — why logs?]** 100 examples each have likelihood factor 0.5. Compute L and ℓ.
1. L = 0.5¹⁰⁰ ≈ 7.9 × 10⁻³¹ — a computer can lose this to underflow
2. ℓ = 100 · ln 0.5 = −69.31 — an ordinary number
**Final answer: L ≈ 7.9e−31 vs ℓ = −69.31.** Logs turn a tiny product into an easy sum; since ln is increasing, maximising ℓ maximises L.

---

## F13 · Regularized cost
```
L1 (Lasso):   (1/2m)Σ(y−h)² + λ·Σ|wᵢ|              L2 (Ridge):  (1/2m)Σ(y−h)² + λ·Σ wᵢ²
Elastic Net:  (1/2m)Σ(y−h)² + λ1·Σ|wᵢ| + λ2·Σ wᵢ²
```
Use: m = 4 and Σ(y−h)² = 8 → base term = 8/(2·4) = 1; weights w = [3, −2].

**F13-1 [plug-in — L1]** λ = 0.5.
1. Σ|w| = 3 + 2 = 5
2. Penalty = 0.5 × 5 = 2.5
3. Cost = 1 + 2.5 = 3.5
**Final answer: 3.5**

**F13-2 [plug-in — L2]** λ = 0.5.
1. Σw² = 9 + 4 = 13
2. Penalty = 0.5 × 13 = 6.5
3. Cost = 1 + 6.5 = 7.5
**Final answer: 7.5**

**F13-3 [plug-in — Elastic Net]** λ1 = 0.5, λ2 = 0.1.
1. L1 part = 0.5 × 5 = 2.5; L2 part = 0.1 × 13 = 1.3
2. Cost = 1 + 2.5 + 1.3 = 4.8
**Final answer: 4.8**

**F13-4 [comparison]** Model A has w = [10, 0, 0]; Model B has w = [4, 3, 3]; same data error; λ = 0.1. Compare L1 and L2 penalties.
1. L1: A = 0.1 × 10 = 1.0; B = 0.1 × (4+3+3) = 1.0 → tie
2. L2: A = 0.1 × 100 = 10; B = 0.1 × (16+9+9 = 34) = 3.4
**Final answer: L1 is indifferent (1.0 = 1.0); L2 strongly prefers B (3.4 < 10).** Squaring punishes one big weight, so ridge favours spreading weight over several features.

**F13-5 [find-the-unknown]** An L1 cost is 4.0, the base term is 1.5 and Σ|w| = 5. Find λ.
1. Penalty = 4.0 − 1.5 = 2.5
2. λ = 2.5 / 5 = 0.5
**Final answer: λ = 0.5**

**F13-6 [conceptual — effect of λ]** What happens if λ = 0, and if λ = 100 with Σw² = 13 (L2) and base 1?
1. λ = 0: penalty = 0 → cost = base term → ordinary least squares (may overfit)
2. λ = 100: penalty = 100 × 13 = 1300 ≫ base term 1 → the cheapest way to lower the cost is to shrink w towards 0
3. Weights near 0 → prediction ≈ a flat line → underfitting (high bias)
**Final answer: λ = 0 → no regularization (possible overfit); very large λ → weights shrink to ~0 → underfit.** Tune λ with a validation set.

---

## F14 · Autoregression
```
AR(1): X_t = c + φ·X_(t−1) + ε_t          AR(p): X_t = c + φ1·X_(t−1) + … + φp·X_(t−p) + ε_t
```
(Predictions use ε = 0; the actual noise ε = actual − predicted.)

**F14-1 [plug-in]** c = 2, φ = 0.5, X_(t−1) = 10. Predict X_t.
1. X_t = 2 + 0.5 × 10 = 7
**Final answer: 7**

**F14-2 [multi-step forecast]** Same model, start X₀ = 10. Predict X₁, X₂, X₃ and say what happens in the long run.
1. X₁ = 2 + 0.5·10 = 7
2. X₂ = 2 + 0.5·7 = 5.5
3. X₃ = 2 + 0.5·5.5 = 4.75
4. (beyond slides) the series settles where X = 2 + 0.5X → X = 2/(1−0.5) = 4
**Final answer: 7, 5.5, 4.75 → heading towards 4.**

**F14-3 [plug-in — AR(2)]** c = 1, φ1 = 0.6, φ2 = 0.2, X_(t−1) = 10, X_(t−2) = 5.
1. X_t = 1 + 0.6·10 + 0.2·5
2. = 1 + 6 + 1 = 8
**Final answer: 8**

**F14-4 [find-the-unknown]** (a) X_t = 14, c = 4, X_(t−1) = 20: find φ. (b) X_t = 9, φ = 0.8, X_(t−1) = 10: find c.
1. (a) 14 = 4 + φ·20 → φ = 10/20 = 0.5
2. (b) 9 = c + 0.8·10 → c = 9 − 8 = 1
**Final answer: (a) φ = 0.5; (b) c = 1.**

**F14-5 [word]** Daily temperature follows AR(1) with c = 5, φ = 0.7. Today is 20 °C. Forecast tomorrow; if tomorrow is actually 21 °C, what is ε?
1. Forecast = 5 + 0.7 × 20 = 5 + 14 = 19
2. ε = actual − predicted = 21 − 19 = 2
**Final answer: forecast 19 °C; ε = +2 °C.**

---

# PART IV — Q&A PRACTICE SESSION (36 questions)

**How to use:** cover the answer, write yours in 3–4 lines (that is your quiz length), then compare. Section A is scenario-based (the gaps that appear when concepts were only memorised). Section B is short-answer recall.

---

## SECTION A — Scenario-based questions (Q1–Q26)

**Q1.** Name the learning type in each case: (a) a bank has 1 million transactions, each already marked fraud / not fraud; (b) a streaming service groups viewers by watch history with no categories given; (c) a robot vacuum learns a room layout by bumping into things and getting a "good" signal when it cleans more; (d) a hospital has 50 labeled X-rays and 10 000 unlabeled ones; (e) a model hides a word in a sentence and learns to guess it.

**A1.** (a) **Supervised** (labeled outputs). (b) **Unsupervised** — clustering, no labels. (c) **Reinforcement** — rewards from a sequence of actions. (d) **Semi-supervised** — few labels + many unlabeled. (e) **Self-supervised** — masked-word *pretext task*; the learned representation is then used for a *downstream task* (classification/prediction). Deciding cue: *"Are there labels? How many? Is there a reward?"*

---

**Q2.** Is each a regression or classification problem? (a) tomorrow's rainfall in mm; (b) is this email spam; (c) a house's selling price; (d) which digit 0–9 is written; (e) A teammate says "logistic *regression* is regression, so it predicts a number." Respond.

**A2.** (a) Regression (continuous). (b) Classification (binary). (c) Regression. (d) Classification (multi-class). (e) Logistic regression is a **classification algorithm** despite the name (slide 25/26). The number it outputs is a **probability** between 0 and 1 produced by the sigmoid; a threshold (0.5) then turns it into a class. A rule from your notes: *if the output is not a continuous value, it is classification.*

---

**Q3.** A spam filter learns from emails that users mark as "spam" or "not spam". It is judged by the percentage of emails it labels correctly. Identify E, T and P.

**A3.** **T (task):** classify an email as spam / not spam. **E (experience):** the emails already marked by users (labeled history). **P (performance):** percentage correctly classified (accuracy). Mitchell: the program learns if P on T improves with E. *Quick test: E is what you feed it, T is the goal, P is the score.*

---

**Q4.** Team A builds a sentiment tool that counts happy/sad words from a list. Team B trains a model on 20 000 labeled reviews. Which is machine learning? A new slang word appears — what happens to each?

**A4.** **Team B** is ML — it learns the input→output relation from data. Team A is **rule-based / conventional programming** — no learning, many drawbacks. A new slang word is simply *invisible* to Team A until a human edits the list; Team B can pick it up when retrained on labeled examples containing it. In conventional programming you give input + logic and get output; in ML you give input + output and get the logic (the model).

---

**Q5.** A model scores 99 % accuracy on the training set but 62 % on unseen data. Diagnose, explain why, and give three remedies.

**A5.** **Overfitting = high variance** — it fits the training noise with an over-complex hypothesis, so error on unseen data is high (slide 36). Remedies: (1) **regularization** (L1/L2/Elastic Net), (2) a **simpler model / lower polynomial degree**, (3) **cross-validation** (slide 21) and more data. The gap between train and test error is the clue.

---

**Q6.** A student normalises features using the mean and standard deviation of the *whole* dataset, then splits into train/test. Test accuracy is 97 %, but after deployment it drops to 70 %. What went wrong?

**A6.** **Data leakage** — information from the test set (its values entered the mean/std) leaked into training, so the test score is overly optimistic ("biased towards the data" in your notes). The test set exists to prevent leakage and judge generalisation on truly unseen data. Fix: **split first**, compute any statistics from the training set only, then apply them to the test set.

---

**Q7.** A developer tries α = 0.001, 0.01, 0.1 and keeps the one with the best score on the **test set**. What is wrong, and what should they have used?

**A7.** They tuned using the test set, which leaks information and makes the final score unreliable (the test set must stay untouched until the end). They should have used a **validation set** (a part of the training data) or **k-fold cross-validation** to choose α, then report once on the test set.

---

**Q8.** Training error is 30 and test error is 32 (both high; units the same). Diagnose and say what to change. Then contrast with training error 2 and test error 30.

**A8.** First case: **high bias / underfitting** — error is high on *both* train and test; the hypothesis is too simple (e.g., a straight line on curved data). Make the model richer (more features, polynomial terms). Second case: **high variance / overfitting** — low train, high test; add regularization, simplify, or get more data. Slide 36–37 plus the diagnosis table in T25.

---

**Q9.** While running gradient descent the cost J **increases** every iteration (or bounces back and forth). What is the likely cause and fix?

**A9.** The **learning rate α is too large** — the steps overshoot the minimum (slide 20: "too large, GD might overshoot"). Fix: reduce α. Trade-off from your notes: high α is faster but may not cover every part of the curve; low α is slower but safer — **speed vs accuracy**.

---

**Q10.** Cost decreases, but after 10 000 iterations it has barely moved. What is likely happening, and what is the trade-off in fixing it?

**A10.** α is **too small**, so progress is very slow (slide 20: small α → slow GD). Increase α moderately. Trade-off: a larger α speeds convergence but risks overshooting; so watch the error-vs-iteration (convergence) curve and stop when it flattens "close enough" to zero.

---

**Q11.** A student writes:
```
temp0 = θ0 − α·∂J/∂θ0 ;  θ0 = temp0
temp1 = θ1 − α·∂J/∂θ1 ;  θ1 = temp1
```
What is wrong?

**A11.** It is the **non-simultaneous update** the slide marks as *Incorrect* (slide 19). After θ0 is overwritten, the gradient for θ1 is computed with the **new** θ0. Correct: compute **both** temps from the old θ, then assign θ0 = temp0 and θ1 = temp1. (Problem F5-6 shows θ1 = 0.9333 correct vs 0.8533 incorrect.)

---

**Q12.** You have (a) 10 000 features and 50 000 examples; (b) 3 features and 200 examples. Normal equation or gradient descent for each?

**A12.** (a) **Gradient descent** — the normal equation needs (XᵀX)⁻¹ with O(n³) cost (10¹² operations for n = 10 000) and is slow when features are large. (b) **Normal equation** — one step, no α to choose, trivial 4×4 inverse. (Slide 22.)

---

**Q13.** You include "area in sq ft" and "area in sq m" as two features and the normal equation fails. Why? What can you do?

**A13.** The two columns are exact multiples of each other, so **XᵀX is singular (not invertible)** — its determinant is 0. Remove the redundant feature (or use a **pseudo-inverse**, slide 22). Gradient descent does not need an inverse, so it would still run.

---

**Q14.** A student runs SGD over a dataset sorted by class and does not shuffle. Another student complains "my SGD path is zig-zaggy, so my code is buggy". Respond to both.

**A14.** First: SGD requires you to **randomly shuffle** the training examples before looping (slide 18); unshuffled sorted data makes consecutive updates push in the same biased direction. Second: a noisy, random path is **expected** for SGD because it uses one example at a time; we don't mind the path as long as it reaches the minimum with shorter training time.

---

**Q15.** A dataset has 8 000 samples; mini-batch size 250; 12 epochs. How many weight updates? How many would batch GD and SGD make in the same 12 epochs?

**A15.** Batches per epoch = 8000/250 = 32 → iterations = 12 × 32 = **384**. Batch GD: 1 update/epoch → **12**. SGD: 8000/epoch → 12 × 8000 = **96 000**. (iterations = epochs × batches.)

---

**Q16.** A logistic model gives θᵀx = −0.5 for an input. What is the predicted probability and class? If z were +0.5?

**A16.** g(−0.5) = 1/(1 + e^0.5) = 1/(1 + 1.6487) = **0.3775** → below 0.5 → **class 0**. For z = +0.5: g = 0.6225 → **class 1**. Since g(0) = 0.5, the sign of z decides the class: z ≥ 0 ⇔ h ≥ 0.5.

---

**Q17.** A clinic plots weight (x) against obese = 1 / not obese = 0 and fits a straight line. One very heavy patient is added far to the right and the 0.5 crossing shifts so some obese patients are now classified "not obese". Why is linear regression a poor classifier and what replaces it?

**A17.** A straight line is unbounded — `h(x)` can be far above 1 or below 0 — but a probability must lie in [0, 1]; extreme points drag the line and shift the 0.5 threshold (slide 26). **Logistic regression** squashes the linear score with the sigmoid so the output stays between 0 and 1 and extreme points saturate instead of tilting the whole line.

---

**Q18.** A student plugs the sigmoid into the squared-error cost for classification, runs GD several times from random starts, and ends at different final costs. Explain.

**A18.** The squared-error cost with a **non-linear sigmoid** is **non-convex**, so it has **local minima**; different starting points can settle in different ones (slide 30). Use the logistic (log-loss) cost, which is convex for this model.

---

**Q19.** For a true label y = 0 model A outputs h = 0.99 and model B outputs h = 0.6. Compare the costs and explain what log-loss "wants".

**A19.** Cost = −ln(1 − h). A: −ln(0.01) = **4.605**; B: −ln(0.4) = **0.916**. Both are wrong, but the confident one is punished far more; as h → 1 for a y = 0 example, cost → ∞ (slide 31). Log-loss rewards honest probabilities: right-and-confident → ~0, wrong-and-confident → huge.

---

**Q20.** A ridge model with λ = 1000 predicts almost the same value for every input. Why? What if λ = 0?

**A20.** The penalty λΣw² dominates the cost, so the cheapest way to reduce it is to shrink all weights to ~0 → a nearly flat prediction (≈ w0) → **underfitting / high bias**. With λ = 0 there is no penalty — ordinary least squares, which may **overfit**. Choose λ using a validation set.

---

**Q21.** You have 500 features and suspect most are useless. Between L1 (Lasso) and L2 (Ridge), which would you try first, and what does the L2 penalty do differently? *(partly beyond slides)*

**A21.** Try **L1 (Lasso)**: its |w| penalty tends to drive some weights to **exactly zero**, acting like feature selection *(beyond slides)*. **L2 (Ridge)** (Σw²) shrinks all weights smoothly and punishes a single huge weight much more than several small ones (Problem F13-4). **Elastic Net** combines both (slide 38).

---

**Q22.** A shop wants to forecast next month's sales from the previous 3 months' sales only. Name the model, write its equation, and say how it differs from ordinary linear regression.

**A22.** **Autoregression AR(3):** `X_t = c + φ1·X_(t−1) + φ2·X_(t−2) + φ3·X_(t−3) + ε_t` (p = 3). AR uses **the series' own past values** as inputs (time-series), whereas ordinary linear regression predicts y from *other* independent variables.

---

**Q23.** A degree-9 polynomial passes through all 10 training points (training error 0) but makes wild predictions on new points. Name the problem and three remedies.

**A23.** **Overfitting (high variance)** — slide 21: adding features gives a better fit on training data, but overfitting becomes a problem. Remedies: **cross-validation** (the slide's suggestion), **regularization** (penalise large weights), and **lowering the degree** or collecting more data.

---

**Q24.** A robot learns to leave a maze: it gets +10 at the exit, −1 per step. Identify agent, environment, state, action, reward, policy. Why is this not supervised?

**A24.** **Agent** = the robot; **environment** = the maze; **state** = its current position; **action** = move N/S/E/W; **reward** = +10 at exit, −1 per step; **policy π: S→A** = the rule choosing a move for each position. Not supervised because nobody gives the correct move for each position — it only receives **rewards after a sequence of actions** and must find the policy that maximises total reward.

---

**Q25.** Two house-price models: A makes errors [3, 3, 3]; B makes errors [1, 1, 6] (in $k). A buyer says big mistakes are especially costly. Which metric and which model?

**A25.** A: MAE 3, RMSE 3. B: MAE 2.67, RMSE 3.56. By MAE B looks better, but **RMSE/MSE penalise large errors** so A is preferable when big mistakes are costly. (Metrics from slide 35; accuracy is not used in regression.)

---

**Q26.** Five-fold cross-validation accuracies are [90, 91, 60, 89, 92] %. What does the 60 % suggest, and what do your notes say about variation across folds?

**A26.** One fold behaves very differently — possibly an unrepresentative split, outliers, or an unstable model. Your notes: *"Performance varies in folds → not good learning."* Investigate that fold; compare validation accuracy against test accuracy; consider more data or a more robust model.

---

## SECTION B — Short-answer questions (Q27–Q36) — answer in 3–4 lines

**Q27.** State Tom Mitchell's definition and give one example.

**A27.** A program learns from experience **E** with respect to task **T** and performance measure **P** if its performance on T, measured by P, **improves with E**. Example: fraud detection — T = label transactions fraud/not, P = accuracy (with a higher penalty for missing fraud), E = historical labeled transactions.

---

**Q28.** In machine learning, what does the machine actually learn?

**A28.** The **parameters (weights)** of the model — e.g., w0, w1, w2 attached to the features — chosen to optimise a performance criterion. The model's *structure* is chosen by you (representation); the *numbers* are learned from data.

---

**Q29.** Distinguish training set, validation set and test set.

**A29.** **Training:** used to learn patterns/weights. **Validation:** part of the training data, used to tune choices (e.g., α, λ, model type) without touching the test data. **Test:** used once at the end to measure performance on unseen data and generalisation; it also prevents data leakage.

---

**Q30.** What three things must every ML algorithm have?

**A30.** ① **Representation** of the model (linear, non-linear, tree, graph), ② **Evaluation criteria** (how good is it — e.g., MSE, accuracy), ③ **Optimization criteria** (how to improve — maximise performance / minimise error, e.g., gradient descent).

---

**Q31.** Differentiate hypothesis, loss function and cost function.

**A31.** **Hypothesis h:** the prediction function (e.g., `w0 + w1x`). **Loss:** the penalty on a **single** example (e.g., `(y − ŷ)²` or zero-one). **Cost:** the loss aggregated over the dataset (e.g., MSE or `J(θ)`); training minimises the cost.

---

**Q32.** Why does the cost function use 1/(2m) instead of 1/m?

**A32.** Differentiating the square brings down a factor 2, which cancels the ½, leaving `∂J/∂θ = (1/m)Σ(h−y)x`. It only simplifies the calculus; it doesn't change where the minimum is (just rescales J by a constant).

---

**Q33.** Why does the gradient-descent update **subtract** α × gradient?

**A33.** The gradient points **uphill** (direction of increasing cost). Subtracting moves the parameter in the opposite, downhill direction (your notes: "minus — going in a different direction of the curve"), so the cost goes down until the slope flattens (convergence).

---

**Q34.** Define convergence, epoch and iteration.

**A34.** **Convergence:** error keeps shrinking and flattens close to (not necessarily exactly) zero on the error-vs-iteration curve. **Epoch:** one full pass through all training samples (all batches done). **Iteration:** one weight update; iterations = epochs × batches per epoch.

---

**Q35.** Define bias and variance in one line each and name the failure each causes.

**A35.** **Bias:** gap between the model's predictions and the correct values — too-simple models are wrong on train *and* test → **underfitting**. **Variance:** how much predictions swing with the training data — too-complex models do great on train, poorly on test → **overfitting**.

---

**Q36. (your HW)** *"When should we use which loss function — MSE or MAE?"*

**A36.** **MSE (squared):** squaring gives a smooth, differentiable bowl that is easy to minimise with gradient descent and punishes large errors heavily — good when big errors are costly; sensitive to outliers. **MAE (absolute):** grows linearly, so it is more robust to outliers and its units match y, but it is not differentiable at 0 and has a constant-size gradient. **Zero-one loss** is for classification (right = 0, wrong = 1); **cross-entropy / log-loss** is for probability outputs (logistic regression). *(MSE vs MAE choice reasoning is beyond the slides — the slides only name the metrics; your instructor may expect a specific answer for this HW.)*

---

### 🔚 Final 60-second checklist before the quiz
- Can I say E / T / P for any scenario? · Can I pick the learning type from the clues "labels? how many? reward?"
- Regression = continuous, classification = classes — and logistic regression is **classification**.
- Normal equation / numerical = **no iterative learning**; gradient descent = **learning with α, epochs, convergence**.
- Update **all θ simultaneously**. Cost rising → α too big. Cost crawling → α too small.
- Overfit = low train / high test (variance). Underfit = both high (bias). Fixes: regularization, CV, richer or simpler model.
- Logistic: sigmoid → threshold 0.5 → log-loss (convex) → maximum likelihood.
- Leakage: never let test data influence training or tuning.
