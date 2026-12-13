# Quiz 2 — Design Patterns Study Guide

**Syllabus:** Observer · Null Object · Composite · Chain of Responsibility

> **Note on the diagrams:** these are drawn with **Mermaid** class-diagram syntax instead of hand-spaced ASCII boxes. ASCII art breaks alignment depending on the font/viewer (that's why the first version looked wrong) — Mermaid is an actual diagram renderer, so the boxes, arrows, and multiplicities come out structurally correct every time. It renders natively on GitHub, VS Code, Obsidian, and most modern Markdown viewers. Reading guide: a **hollow triangle (`<|--`)** = inherits from / implements; a **hollow diamond (`o--`)** = "has a list of" (the diamond sits on the container's side); a self-loop on one box = that class holds a reference to another object of its own type.

---

## How These Exam Questions Work

Looking at your reference sheet (the tank simulator / robot cleaner quiz), every question has the same shape:

1. A **paragraph** describes a system in plain English (no code, no UML words — just a story).
2. You must **identify which pattern(s)** solve the design problem buried in that story.
3. You draw an **informal class diagram**: boxes for classes, `<<abstract>>` for abstract classes/interfaces, a hollow-triangle arrow for "inherits from / implements", and a diamond or plain arrow for "uses / has-a".

The rubric rewards you three times for the same question:

|What you did|Marks|
|---|---|
|Named the correct pattern|**+10**|
|Each correct, relevant class/method box in the diagram|**+2** each|
|Spotted an _extra_ pattern not on the syllabus hiding in the same story (like how the tank question secretly also wanted Template Method + Factory + Strategy)|**+5** each|

So the money is in two places: **naming the pattern** (10 pts, binary — you either see it or you don't) and **drawing a complete, correct diagram** (lots of small +2s that add up). A perfect diagram with 6–7 correct boxes/methods can be worth more than the pattern-naming itself. This is why Part 3 of this guide drills you on _drawing_, not just _naming_.

---

# PART 1 — The Four Patterns

---

## 1. Observer Pattern

### Analogy first

Think of **YouTube subscriptions**. You subscribe to a channel. You don't call the channel every hour asking "did you upload yet?" — instead, the moment the channel uploads, YouTube pushes a notification to _every single subscriber_ automatically. The channel doesn't even know your name or how many subscribers read the notification in what order — it just shouts "I changed!" and whoever is listening, listens.

That's it. That's the whole pattern.

### Formal definition

> Define a **one-to-many** dependency between objects so that when **one object (the Subject) changes state**, all its dependents (**Observers**) are **notified and updated automatically**.

### When you should smell "Observer" in a question

- A word like **"notify", "subscribe", "broadcast", "alert", "update everyone", "listeners"**.
- One thing changes, and **many different, unrelated things** need to react to that change (a display, a logger, an email service — things that have nothing to do with each other except they all care about the same event).

### UML Diagram

```mermaid
classDiagram
    class Subject {
        <<abstract>>
        -observers Observer[]
        +attach(obs Observer) void
        +detach(obs Observer) void
        +notify(temperature int) void
    }
    class Observer {
        <<abstract>>
        +update(temperature int) void
    }
    class WeatherStation {
        -temperature int
        +setTemperature(t int) void
    }
    class PhoneDisplay {
        +update(temperature int) void
    }
    class EmailAlert {
        +update(temperature int) void
    }
    Subject <|-- WeatherStation
    Observer <|-- PhoneDisplay
    Observer <|-- EmailAlert
    Subject o-- "0..*" Observer : observers
```

**Key structural facts examiners check for:**

- `Subject` is abstract and **holds a list of Observers** (the hollow diamond sits on `Subject`'s side — this single relationship is worth marks on its own).
- `Subject` has `attach()`, `detach()`, `notify()`.
- `Observer` is abstract with one method, usually `update()`.
- `notify()`'s parameter matches `update()`'s parameter — whatever state the Subject is pushing out has to travel through both methods unchanged. A diagram where `notify()` takes nothing but `update()` takes a value is a mismatch examiners dock.
- The **ConcreteSubject** (`WeatherStation`) is the one that actually changes state and decides _when_ to call `notify()`.
- The **ConcreteObservers** (`EmailAlert`, `PhoneDisplay`) each implement `update()` differently — that's the whole point, each reacts in its own way.

### Step-by-step trace (so you can picture it running)

```
1. app = new PhoneDisplay()
2. station = new WeatherStation()
3. station.attach(app)           // app is now in station's observers[] list
4. station.setTemperature(30)    // state changes
5.    -> inside setTemperature, station calls notify(30)
6.         -> notify() loops through observers[], calling update(30) on each
7.              -> app.update(30) runs, app shows "30 C" on screen
```

### C++ code (beginner style — plain arrays, no STL containers)

```cpp
#include <iostream>
using namespace std;

// ---------- Observer interface ----------
class Observer {
public:
    virtual void update(int temperature) = 0;
    virtual ~Observer() {}
};

// ---------- Subject (abstract) ----------
class Subject {
protected:
    Observer* observers[10];   // plain array, fixed size for simplicity
    int observerCount;
public:
    Subject() { observerCount = 0; }

    void attach(Observer* obs) {
        observers[observerCount] = obs;
        observerCount++;
    }

    void detach(Observer* obs) {
        for (int i = 0; i < observerCount; i++) {
            if (observers[i] == obs) {
                // shift everything after it back by one
                for (int j = i; j < observerCount - 1; j++)
                    observers[j] = observers[j + 1];
                observerCount--;
                break;
            }
        }
    }

    virtual void notify(int temperature) {
        for (int i = 0; i < observerCount; i++)
            observers[i]->update(temperature);
    }
};

// ---------- Concrete Subject ----------
class WeatherStation : public Subject {
public:
    void setTemperature(int t) {
        cout << "[Station] Temperature changed to " << t << endl;
        notify(t);   // tell everyone who's listening
    }
};

// ---------- Concrete Observers ----------
class PhoneDisplay : public Observer {
public:
    void update(int temperature) {
        cout << "  [Phone] Showing: " << temperature << " C" << endl;
    }
};

class EmailAlert : public Observer {
public:
    void update(int temperature) {
        if (temperature > 35)
            cout << "  [Email] WARNING: Heat alert! " << temperature << " C" << endl;
    }
};

int main() {
    WeatherStation station;
    PhoneDisplay phone;
    EmailAlert email;

    station.attach(&phone);
    station.attach(&email);

    station.setTemperature(20);   // phone updates, email stays quiet
    station.setTemperature(40);   // phone updates, email fires warning
    return 0;
}
```

---

## 2. Null Object Pattern

### Analogy first

Imagine a cashier at a store. Normally, before ringing you up, the system checks "does this customer have a loyalty discount? If yes, apply it. **If no discount object exists (null), don't crash — just charge full price.**"

The lazy/dangerous way: litter your code with `if (discount != null) { ... } else { ... }` everywhere.

The Null Object way: instead of `null`, give the customer a **"NoDiscount" object** that _behaves_ like a discount but always gives 0% off. Now the rest of the code never has to check for null — it just calls `discount.apply(price)` and trusts it to do the right (neutral) thing.

### Formal definition

> Provide an object with **neutral ("do nothing") behavior** as a stand-in for an actual object, instead of using a `null` reference. This removes the need for null-checks scattered through client code.

### When you should smell "Null Object" in a question

- A scenario explicitly mentions **"if no X exists"**, **"default behavior"**, **"in case nothing is assigned"**, **"optional"**, **"missing / absent"**.
- The alternative being described is "avoid crashing / avoid repeated if-checks when something might be unset".

### UML Diagram

```mermaid
classDiagram
    class Logger {
        <<abstract>>
        +log(message string) void
    }
    class ConsoleLogger {
        +log(message string) void
    }
    class NullLogger {
        +log(message string) void
    }
    Logger <|-- ConsoleLogger
    Logger <|-- NullLogger
    note for NullLogger "log() body is empty — does nothing, but is a valid, non-null object"
```

**Key structural facts examiners check for:**

- One **abstract base** (`Logger`) that both the "real" class and the "null" class implement — **as siblings**, not one inheriting from the other.
- The **NullObject class exists as its own box** (`NullLogger`) and overrides the method(s) with an **empty / neutral body** — don't forget to note that it does nothing, that's a scorable detail.
- Client code only ever talks to the abstract type (`Logger`) — it never knows or cares whether it got the real one or the null one.

### C++ code

```cpp
#include <iostream>
using namespace std;

// ---------- Abstract Logger ----------
class Logger {
public:
    virtual void log(string message) = 0;
    virtual ~Logger() {}
};

// ---------- Real Logger ----------
class ConsoleLogger : public Logger {
public:
    void log(string message) {
        cout << "[LOG] " << message << endl;
    }
};

// ---------- Null Logger ----------
class NullLogger : public Logger {
public:
    void log(string message) {
        // intentionally does nothing
    }
};

// ---------- Client code ----------
class Application {
private:
    Logger* logger;
public:
    Application(Logger* l) { logger = l; }
    void run() {
        cout << "App running..." << endl;
        logger->log("Something happened");   // never needs an if-check!
        cout << "App finished." << endl;
    }
};

int main() {
    ConsoleLogger realLogger;
    NullLogger silentLogger;

    Application app1(&realLogger);   // user turned logging ON
    app1.run();

    Application app2(&silentLogger); // user turned logging OFF
    app2.run();                      // runs fine, logs nothing, no crash, no if-check

    return 0;
}
```

### Why this matters (the detail examiners love)

Without Null Object, `Application::run()` would need:

```cpp
if (logger != nullptr) logger->log("Something happened");
```

With Null Object, that `if` disappears completely because `NullLogger` is a _real, valid, non-null_ object that just happens to do nothing.

---

## 3. Composite Pattern

### Analogy first

Your computer's **file system**. A folder can contain files, and it can also contain _other folders_ (which contain more files and folders...). Yet when you right-click and choose "Get Size" or "Delete", it works **the exact same way** whether you clicked a single file or an entire folder tree. You, the user, never have to think "wait, is this a file or a folder, so I call a different delete function?" — it's all just "an item", recursively.

### Formal definition

> Compose objects into **tree structures** to represent part-whole hierarchies. Composite lets clients treat **individual objects (Leaves)** and **compositions of objects (Composites)** **uniformly** — through the same interface.

### When you should smell "Composite" in a question

- Words like **"hierarchy", "tree", "contains other X", "nested", "sub-groups", "folder/file", "organization chart", "squad containing soldiers and smaller squads"**.
- The key tell: an object can contain **more of its own kind**, recursively, and you operate on the whole tree with one method call.

### UML Diagram

```mermaid
classDiagram
    class FileSystemItem {
        <<abstract>>
        +getSize() int
        +display(indent int) void
    }
    class File {
        -size int
        +getSize() int
        +display(indent int) void
    }
    class Folder {
        -children FileSystemItem[]
        +add(item FileSystemItem) void
        +remove(item FileSystemItem) void
        +getSize() int
        +display(indent int) void
    }
    FileSystemItem <|-- File
    FileSystemItem <|-- Folder
    Folder o-- "0..*" FileSystemItem : children
    note for Folder "children[] is typed as the ABSTRACT base — this is what lets a Folder hold a mix of Files and other Folders"
```

**Key structural facts examiners check for:**

- One abstract **Component** base class (`FileSystemItem`) implemented by both **Leaf** (`File`) and **Composite** (`Folder`).
- `Folder` **contains an array/list of `FileSystemItem`** — note that the array is typed as the **abstract base**, not as "Folder" or "File" specifically. This is the single most important relationship in the whole diagram — it's what lets a Folder hold _either_ Files or other Folders in the same list.
- `Folder` implements `add()`/`remove()` (Leaf usually doesn't need these, or they do nothing / throw).
- Both `getSize()` and `display()` exist on **both** Leaf and Composite — Leaf returns its own value directly; Composite **recursively calls the same method on every child** and combines the results.

### Step-by-step trace

```
root (Folder)
 ├── photo.png (File, size=5)
 └── docs (Folder)
       ├── notes.txt (File, size=2)
       └── report.txt (File, size=3)

root.getSize():
  -> is a Folder, so loop over children:
       photo.png.getSize() -> 5          (File: just returns its own size)
       docs.getSize():
            -> is a Folder, so loop over children:
                 notes.txt.getSize()  -> 2
                 report.txt.getSize() -> 3
            -> docs returns 2 + 3 = 5
  -> root returns 5 + 5 = 10
```

Notice: `root` never needed to know that `docs` was "secretly" a folder full of other things — it just called `getSize()` and trusted the answer. That's the whole payoff of Composite.

### C++ code (beginner style, plain array for children)

```cpp
#include <iostream>
using namespace std;

// ---------- Component (abstract) ----------
class FileSystemItem {
public:
    virtual int getSize() = 0;
    virtual void display(int indent) = 0;
    virtual ~FileSystemItem() {}
};

// ---------- Leaf ----------
class File : public FileSystemItem {
private:
    string name;
    int size;
public:
    File(string n, int s) { name = n; size = s; }

    int getSize() { return size; }

    void display(int indent) {
        for (int i = 0; i < indent; i++) cout << "  ";
        cout << "- " << name << " (" << size << " KB)" << endl;
    }
};

// ---------- Composite ----------
class Folder : public FileSystemItem {
private:
    string name;
    FileSystemItem* children[20];   // plain array holding the ABSTRACT type
    int childCount;
public:
    Folder(string n) { name = n; childCount = 0; }

    void add(FileSystemItem* item) {
        children[childCount] = item;
        childCount++;
    }

    void remove(FileSystemItem* item) {
        for (int i = 0; i < childCount; i++) {
            if (children[i] == item) {
                for (int j = i; j < childCount - 1; j++)
                    children[j] = children[j + 1];
                childCount--;
                break;
            }
        }
    }

    int getSize() {
        int total = 0;
        for (int i = 0; i < childCount; i++)
            total += children[i]->getSize();   // works for File OR Folder, don't care which
        return total;
    }

    void display(int indent) {
        for (int i = 0; i < indent; i++) cout << "  ";
        cout << "+ " << name << "/" << endl;
        for (int i = 0; i < childCount; i++)
            children[i]->display(indent + 1);   // recursion!
    }
};

int main() {
    Folder* root = new Folder("root");
    File* photo = new File("photo.png", 5);
    Folder* docs = new Folder("docs");
    File* notes = new File("notes.txt", 2);
    File* report = new File("report.txt", 3);

    docs->add(notes);
    docs->add(report);
    root->add(photo);
    root->add(docs);

    root->display(0);
    cout << "Total size: " << root->getSize() << " KB" << endl;
    return 0;
}
```

---

## 4. Chain of Responsibility Pattern

### Analogy first

You call **tech support**. The level-1 agent tries to help. If they can't solve it, they say "let me escalate you to level 2" — and level 2 either fixes it or escalates to level 3. **You never dial a different number yourself** — the request just travels down a chain of people until someone who _can_ handle it does, and you don't know or care how many people it passed through.

### Formal definition

> Avoid coupling the sender of a request to its receiver by giving **more than one object** a chance to handle the request. **Chain the receiving objects** and pass the request along the chain until **some object handles it** (or it falls off the end, unhandled).

### When you should smell "Chain of Responsibility" in a question

- Words like **"escalate", "if cannot handle, pass to the next", "levels of approval", "tiers", "try the first one, then the next"**.
- The key tell: a request goes through a **sequence of possible handlers**, and only **one of them** (usually the first one capable) actually deals with it.

### UML Diagram

```mermaid
classDiagram
    class Approver {
        <<abstract>>
        #nextApprover Approver
        +setNext(next Approver) void
        +processRequest(amount int) void
    }
    class Manager {
        +processRequest(amount int) void
    }
    class Director {
        +processRequest(amount int) void
    }
    class VicePresident {
        +processRequest(amount int) void
    }
    Approver <|-- Manager
    Approver <|-- Director
    Approver <|-- VicePresident
    Approver --> Approver : nextApprover
```

**Key structural facts examiners check for:**

- Abstract `Approver` holds a **pointer/reference to the next handler in the chain** (`nextApprover`) — this self-referencing relationship (`Approver` points to another `Approver`) is the single most distinctive feature of this pattern's diagram, and it's an easy +2 that students often forget to draw.
- A `setNext()` method to wire the chain together.
- Each concrete handler's `processRequest()` has **two branches**: "can I handle this?" → handle it; "no?" → call `nextApprover->processRequest()`.

### Step-by-step trace

```
chain: manager -> director -> vp
request: processRequest(5000)

1. manager.processRequest(5000)
     -> 5000 > manager's limit (1000)? yes -> pass along
2. director.processRequest(5000)
     -> 5000 > director's limit (5000)? no, equal -> director handles it, STOP
```

### C++ code

```cpp
#include <iostream>
using namespace std;

// ---------- Handler (abstract) ----------
class Approver {
protected:
    Approver* nextApprover;
public:
    Approver() { nextApprover = nullptr; }
    void setNext(Approver* next) { nextApprover = next; }
    virtual void processRequest(int amount) = 0;
};

// ---------- Concrete Handlers ----------
class Manager : public Approver {
public:
    void processRequest(int amount) {
        if (amount <= 1000) {
            cout << "Manager approved $" << amount << endl;
        } else if (nextApprover != nullptr) {
            cout << "Manager can't approve, passing up..." << endl;
            nextApprover->processRequest(amount);
        } else {
            cout << "No one could approve this request." << endl;
        }
    }
};

class Director : public Approver {
public:
    void processRequest(int amount) {
        if (amount <= 5000) {
            cout << "Director approved $" << amount << endl;
        } else if (nextApprover != nullptr) {
            cout << "Director can't approve, passing up..." << endl;
            nextApprover->processRequest(amount);
        } else {
            cout << "No one could approve this request." << endl;
        }
    }
};

class VicePresident : public Approver {
public:
    void processRequest(int amount) {
        if (amount <= 20000) {
            cout << "VP approved $" << amount << endl;
        } else {
            cout << "Amount too large, rejected entirely." << endl;
        }
    }
};

int main() {
    Manager manager;
    Director director;
    VicePresident vp;

    manager.setNext(&director);
    director.setNext(&vp);

    manager.processRequest(500);     // Manager handles
    manager.processRequest(3000);    // escalates to Director
    manager.processRequest(50000);   // escalates all the way, still rejected
    return 0;
}
```

---

# PART 2 — Quick Comparison Table (for last-minute review)

|Pattern|One-line trigger phrase|Core relationship to draw|What's "weird" if forgotten|
|---|---|---|---|
|**Observer**|"many things react to one change"|Subject **has-a list of** Observer|Forgetting `attach()`/`detach()`/`notify()` on Subject, or letting `notify()`'s parameter not match `update()`'s|
|**Null Object**|"default / do-nothing / avoid null checks"|Abstract base ← Real class AND ← Null class (siblings)|Forgetting the Null class's methods are literally empty|
|**Composite**|"tree / hierarchy / contains more of itself"|Composite **has-a list of the abstract base type** (not of itself!)|Typing the children array as "Folder" instead of as the abstract `FileSystemItem`|
|**Chain of Responsibility**|"escalate / pass to next level if can't handle"|Abstract handler **has-a pointer to the next handler (same abstract type)**|Forgetting `setNext()` / the self-referencing pointer|

---

# PART 3 — Practice Scenarios (Exam-Style)

Read each scenario the way you'd read it on the real quiz: **don't look for the words "Observer" or "Composite" written anywhere** — they never are. You're looking for the _structure_ of the problem.

> Scoring reminder while you practice: **+10** for naming the pattern, **+2** for each correct class/method box, **+5** bonus if you spot a second, non-syllabus pattern also hiding in the story.

---

### Q1.

A news app lets users follow topics like "Sports" or "Politics". Whenever a new article is published under a topic, every user following that topic should immediately see it appear in their feed, without refreshing.

### Q2.

A stock trading platform has a `StockTicker` class. Multiple independent widgets — a price chart, a portfolio summary panel, and a mobile push-notification service — all need to react the instant a stock's price changes, each updating itself differently.

### Q3.

In a smart home system, when the front door sensor detects it has been opened, several independent devices should react: the hallway light turns on, a security camera starts recording, and a notification is sent to the homeowner's phone. New devices may be added to "listen" for the door event later without changing the door sensor's code.

### Q4.

A company's shipping system calculates a shipping discount for each customer. Most customers have a specific discount plan (e.g., "10% off orders over $50"), but guest customers have no discount plan at all. Rather than checking `if (discountPlan != null)` everywhere in the billing code, the system should treat "no discount" as just another kind of discount plan that happens to give 0% off.

### Q5.

A video game has a `Weapon` slot for each character. A character might not be holding anything. Instead of the game crashing or checking `if (weapon == null)` before every attack, an unarmed character is given an "Unarmed" weapon object that deals a small fixed punch damage, so the attack code never needs a null check.

### Q6.

A music-streaming app lets a playlist contain either a single song OR an entire other playlist (nested playlists-within-playlists). When the user hits "play all" on the top-level playlist, every song — no matter how deeply nested inside sub-playlists — should play in order, and the total duration of the whole playlist should be calculated by adding up durations recursively.

### Q7.

An HR system models a company's org chart: a `Manager` can supervise other `Manager`s and/or individual `Employee`s. When asked for the "total salary cost" of any node in the chart (an individual employee or an entire department), the system should return the correct sum, whether you ask about one person or the whole company.

### Q8.

A military simulation models units: a `Soldier` is the smallest unit, but a `Squad` can contain soldiers AND smaller squads. Every unit (soldier or squad) must respond to a `move(x, y)` command the same way — a soldier just walks there, a squad tells all of its members to move there too, cascading down to the smallest unit.

### Q9.

A customer support system routes incoming tickets: a Tier-1 agent handles simple password-reset tickets. If the ticket is about a billing dispute, it's too complex for Tier-1 and should automatically go to a Tier-2 agent. If it's a legal complaint, even Tier-2 can't handle it and it must go further, to a Tier-3 legal specialist. Each ticket should automatically land with the right tier without the customer knowing which tier exists.

### Q10.

An ATM needs to dispense cash using the fewest bills possible. It has a $100-bill dispenser, a $50-bill dispenser, a $20-bill dispenser, and a $10-bill dispenser wired together in that order. Each dispenser handles as many bills of its own denomination as it can from the requested amount, then forwards the remainder to the next smaller denomination's dispenser.

### Q11.

A company's expense-reimbursement system: a team lead can approve expenses up to $200. Anything above that is forwarded to a department head (up to $2,000). Anything above that goes to the finance VP (up to $50,000). An employee just submits the expense once and doesn't need to know who ultimately approves it.

### Q12.

A GUI framework has event handling for mouse clicks. A `Button` inside a `Panel` inside a `Window` — when you click the button, the button first gets a chance to handle it (e.g., trigger its own action). If it doesn't fully handle the click (like a right-click with no custom handler), the click event is passed up to the containing `Panel`, and if the panel doesn't handle it either, it bubbles up to the `Window`.

### Q13.

An e-commerce order system needs to alert multiple departments the instant an order's status changes to "Shipped": the warehouse inventory system updates stock counts, the customer-email service sends a shipping confirmation, and the analytics dashboard logs the event — all three react independently to the same status change, and the order object itself has no idea any of them exist.

### Q14.

A chat application may or may not assign a "typing indicator" handler to a conversation depending on whether the other user has that feature enabled. If they don't have it enabled, the system still calls `showTypingIndicator()` on _something_ every time — a dummy indicator object that simply does nothing — rather than checking `if (indicator != null)` before every keystroke.

### Q15.

A drawing application lets a user group shapes together: a `Group` can contain individual shapes (circles, rectangles) and even other `Group`s. When the user drags the top-level group, every shape inside it — no matter how deeply nested — should move together. When asked to compute the bounding box of any shape or group, the system should return the correct combined area.

### Q16.

A university course-registration system checks prerequisites in stages: first, a basic eligibility checker verifies the student is enrolled at all. If that passes, a credit-hour checker verifies the student has enough earned credits. If that passes, a prerequisite-course checker verifies the specific class prerequisite was completed. Each checker only checks its own one thing and either rejects the registration immediately or hands it to the next checker.

### Q17.

A subscription-box service wants to notify a customer's loyalty-points tracker, a recommendation engine, and an inventory-forecasting tool the moment a customer's subscription tier changes (e.g., upgrades from Basic to Premium). None of these three systems know about each other, and new systems can be "plugged in" later to also react to tier changes without modifying the subscription class.

### Q18.

A printer-driver framework needs a `PrintJob` object for every document sent to print, even blank "test page" requests that have no actual content or formatting. Rather than special-casing "empty" print jobs throughout the print queue manager's code, a blank test job is represented as a fully valid `PrintJob` object whose `render()` method simply produces nothing.

### Q19.

A company directory models departments: a `Department` can contain `Employee`s directly and also contain smaller sub-`Department`s (e.g., "Engineering" contains "Backend Team" and "Frontend Team" as sub-departments, plus a few employees reporting directly to the Engineering head). Printing the full directory tree, or counting total headcount under any node, must work identically whether that node is a single employee or an entire branch of the org chart.

### Q20.

A video game's damage system processes an incoming attack: first, a shield-check handler reduces damage if the character has an active shield; if the shield fully absorbs it, processing stops there. Otherwise, the remaining damage passes to an armor-check handler, which reduces it further; if any damage remains after that, it finally passes to the health-point handler, which applies the final damage to HP.

### Q21. _(combo question)_

A home security system's control panel is organized as a tree: the top-level `SecurityZone` for "Entire House" contains two sub-zones, "Upstairs" and "Downstairs", each of which directly contains individual `Sensor` leaf objects (door sensors, window sensors). When ANY sensor anywhere in the tree is triggered, every registered monitoring service — the alarm siren, the mobile app alert, and the call-center dispatcher — must be notified immediately, regardless of how deep in the tree the triggered sensor was.

### Q22. _(combo question)_

A software build pipeline processes a commit through stages: a lint-checker stage runs first; if it finds a blocking error it stops the pipeline and reports failure. Otherwise, the commit passes to a test-runner stage, then a security-scan stage, in a fixed sequence, each capable of stopping the pipeline. If a commit comes from a bot account with no actual code changes (an empty/no-op commit), it is represented as a valid commit object that simply passes through every stage doing nothing, instead of special-casing "is this commit empty?" logic in the pipeline itself.

---

# PART 4 — Answer Key

---

### A1. Observer

**Pattern:** Observer — "Topic" is the Subject, "User" is the Observer. Many users react independently when one topic publishes.

```mermaid
classDiagram
    class Topic {
        <<abstract>>
        -followers User[]
        +follow(u User) void
        +unfollow(u User) void
        +publish(article Article) void
    }
    class User {
        <<abstract>>
        +update(article Article) void
    }
    class SportsTopic {
        +addArticle(article Article) void
    }
    class ConcreteUser {
        +update(article Article) void
    }
    Topic <|-- SportsTopic
    User <|-- ConcreteUser
    Topic o-- "0..*" User : followers
```

_Scorable boxes:_ Topic (abstract, +2), followers list relationship (+2), follow/unfollow/publish (+2 each), User interface (+2), update() method (+2), concrete subject (+2).

---

### A2. Observer

**Pattern:** Observer. `StockTicker` = Subject; `PriceChart`, `PortfolioPanel`, `PushNotifier` = three different ConcreteObservers, each implementing `update()` differently.

```mermaid
classDiagram
    class StockTicker {
        -observers PriceObserver[]
        +attach(o PriceObserver) void
        +detach(o PriceObserver) void
        +notify(price double) void
        +setPrice(p double) void
    }
    class PriceObserver {
        <<abstract>>
        +update(price double) void
    }
    class PriceChart {
        +update(price double) void
    }
    class PortfolioPanel {
        +update(price double) void
    }
    class PushNotifier {
        +update(price double) void
    }
    PriceObserver <|-- PriceChart
    PriceObserver <|-- PortfolioPanel
    PriceObserver <|-- PushNotifier
    StockTicker o-- "0..*" PriceObserver : observers
```

---

### A3. Observer

**Pattern:** Observer. `DoorSensor` = Subject; `HallwayLight`, `SecurityCamera`, `PhoneNotifier` = Observers. "New devices may be added later without changing the sensor's code" is the textbook Observer open/closed-principle giveaway.

```mermaid
classDiagram
    class DoorSensor {
        -listeners DeviceListener[]
        +attach(l DeviceListener) void
        +detach(l DeviceListener) void
        +triggerOpen() void
    }
    class DeviceListener {
        <<abstract>>
        +onTrigger() void
    }
    class HallwayLight {
        +onTrigger() void
    }
    class SecurityCamera {
        +onTrigger() void
    }
    class PhoneNotifier {
        +onTrigger() void
    }
    DeviceListener <|-- HallwayLight
    DeviceListener <|-- SecurityCamera
    DeviceListener <|-- PhoneNotifier
    DoorSensor o-- "0..*" DeviceListener : listeners
```

---

### A4. Null Object

**Pattern:** Null Object. `DiscountPlan` abstract ← `PercentOffPlan` (real) and `NoDiscountPlan` (null, returns the price unchanged).

```mermaid
classDiagram
    class DiscountPlan {
        <<abstract>>
        +apply(price double) double
    }
    class PercentOffPlan {
        -percent double
        +apply(price double) double
    }
    class NoDiscountPlan {
        +apply(price double) double
    }
    DiscountPlan <|-- PercentOffPlan
    DiscountPlan <|-- NoDiscountPlan
    note for NoDiscountPlan "apply(price) just returns price unchanged — 0% off, no null check needed"
```

---

### A5. Null Object

**Pattern:** Null Object. `Weapon` abstract ← `Sword`/`Bow` (real) and `UnarmedFists` (null-style, fixed small damage instead of nothing — still counts, because the point is "no special-case check needed", not literally zero).

```mermaid
classDiagram
    class Weapon {
        <<abstract>>
        +attack() int
    }
    class Sword {
        +attack() int
    }
    class Bow {
        +attack() int
    }
    class UnarmedFists {
        +attack() int
    }
    Weapon <|-- Sword
    Weapon <|-- Bow
    Weapon <|-- UnarmedFists
    note for UnarmedFists "attack() returns a small fixed value — neutral default, so attack code never checks for a missing weapon"
```

---

### A6. Composite

**Pattern:** Composite. `Playlist` can contain `Song` leaves AND other `Playlist` composites. `play()` and `getDuration()` recurse.

```mermaid
classDiagram
    class PlaylistItem {
        <<abstract>>
        +play() void
        +getDuration() int
    }
    class Song {
        -length int
        +play() void
        +getDuration() int
    }
    class Playlist {
        -items PlaylistItem[]
        +add(item PlaylistItem) void
        +play() void
        +getDuration() int
    }
    PlaylistItem <|-- Song
    PlaylistItem <|-- Playlist
    Playlist o-- "0..*" PlaylistItem : items
```

---

### A7. Composite

**Pattern:** Composite. `OrgNode` abstract ← `Employee` (leaf) and `Manager` (composite, holds other `OrgNode`s). `getTotalSalary()` recurses.

```mermaid
classDiagram
    class OrgNode {
        <<abstract>>
        +getTotalSalary() double
    }
    class Employee {
        -salary double
        +getTotalSalary() double
    }
    class Manager {
        -reports OrgNode[]
        +addReport(n OrgNode) void
        +getTotalSalary() double
    }
    OrgNode <|-- Employee
    OrgNode <|-- Manager
    Manager o-- "0..*" OrgNode : reports
```

---

### A8. Composite

**Pattern:** Composite. `MilitaryUnit` abstract ← `Soldier` (leaf) and `Squad` (composite, holding other `MilitaryUnit`s, soldiers or squads mixed).

```mermaid
classDiagram
    class MilitaryUnit {
        <<abstract>>
        +move(x int, y int) void
    }
    class Soldier {
        +move(x int, y int) void
    }
    class Squad {
        -members MilitaryUnit[]
        +add(u MilitaryUnit) void
        +move(x int, y int) void
    }
    MilitaryUnit <|-- Soldier
    MilitaryUnit <|-- Squad
    Squad o-- "0..*" MilitaryUnit : members
```

---

### A9. Chain of Responsibility

**Pattern:** Chain of Responsibility. `SupportAgent` abstract holds `nextAgent`; `Tier1Agent → Tier2Agent → Tier3Legal`.

```mermaid
classDiagram
    class SupportAgent {
        <<abstract>>
        #nextAgent SupportAgent
        +setNext(next SupportAgent) void
        +handleTicket(ticket Ticket) void
    }
    class Tier1Agent {
        +handleTicket(ticket Ticket) void
    }
    class Tier2Agent {
        +handleTicket(ticket Ticket) void
    }
    class Tier3Legal {
        +handleTicket(ticket Ticket) void
    }
    SupportAgent <|-- Tier1Agent
    SupportAgent <|-- Tier2Agent
    SupportAgent <|-- Tier3Legal
    SupportAgent --> SupportAgent : nextAgent
```

---

### A10. Chain of Responsibility

**Pattern:** Chain of Responsibility. `BillDispenser` abstract, each denomination handler forwards the remainder.

```mermaid
classDiagram
    class BillDispenser {
        <<abstract>>
        #nextDispenser BillDispenser
        +setNext(next BillDispenser) void
        +dispense(amount int) void
    }
    class HundredDispenser {
        +dispense(amount int) void
    }
    class FiftyDispenser {
        +dispense(amount int) void
    }
    class TwentyDispenser {
        +dispense(amount int) void
    }
    class TenDispenser {
        +dispense(amount int) void
    }
    BillDispenser <|-- HundredDispenser
    BillDispenser <|-- FiftyDispenser
    BillDispenser <|-- TwentyDispenser
    BillDispenser <|-- TenDispenser
    BillDispenser --> BillDispenser : nextDispenser
```

---

### A11. Chain of Responsibility

**Pattern:** Chain of Responsibility. `ExpenseApprover` abstract, `TeamLead → DeptHead → FinanceVP`.

```mermaid
classDiagram
    class ExpenseApprover {
        <<abstract>>
        #nextApprover ExpenseApprover
        +setNext(next ExpenseApprover) void
        +approve(amount double) void
    }
    class TeamLead {
        +approve(amount double) void
    }
    class DeptHead {
        +approve(amount double) void
    }
    class FinanceVP {
        +approve(amount double) void
    }
    ExpenseApprover <|-- TeamLead
    ExpenseApprover <|-- DeptHead
    ExpenseApprover <|-- FinanceVP
    ExpenseApprover --> ExpenseApprover : nextApprover
```

---

### A12. Chain of Responsibility (+ Composite, visible in the same diagram)

**Pattern:** Chain of Responsibility (this is the classic "GUI event bubbling" example). `UIComponent` abstract holds `parent`; `Button → Panel → Window`. Note the chain pointer here is conceptually "up to parent" rather than "to a configured next", but structurally identical.

```mermaid
classDiagram
    class UIComponent {
        <<abstract>>
        #parent UIComponent
        +handleClick(event ClickEvent) void
    }
    class Button {
        +handleClick(event ClickEvent) void
    }
    class Panel {
        -children UIComponent[]
        +add(c UIComponent) void
        +handleClick(event ClickEvent) void
    }
    class Window {
        -children UIComponent[]
        +add(c UIComponent) void
        +handleClick(event ClickEvent) void
    }
    UIComponent <|-- Button
    UIComponent <|-- Panel
    UIComponent <|-- Window
    UIComponent --> UIComponent : parent
    Panel o-- "0..*" UIComponent : children
    Window o-- "0..*" UIComponent : children
```

_Bonus non-syllabus pattern (+5):_ This diagram shows both patterns at once — the `parent` self-reference is Chain of Responsibility (bubbling up), and `Panel`/`Window` holding a `children[]` of the abstract `UIComponent` type is simultaneously the **Composite** pattern (Button inside Panel inside Window is a containment tree). Calling out both is exactly the kind of layering the tank-simulator reference sheet rewarded.

---

### A13. Observer

**Pattern:** Observer. `Order` = Subject; `InventorySystem`, `EmailService`, `AnalyticsLogger` = Observers, all reacting to the same `statusChanged` event independently.

```mermaid
classDiagram
    class Order {
        -observers OrderObserver[]
        +attach(o OrderObserver) void
        +setStatus(status String) void
        +notify(status String) void
    }
    class OrderObserver {
        <<abstract>>
        +onStatusChanged(status String) void
    }
    class InventorySystem {
        +onStatusChanged(status String) void
    }
    class EmailService {
        +onStatusChanged(status String) void
    }
    class AnalyticsLogger {
        +onStatusChanged(status String) void
    }
    OrderObserver <|-- InventorySystem
    OrderObserver <|-- EmailService
    OrderObserver <|-- AnalyticsLogger
    Order o-- "0..*" OrderObserver : observers
```

---

### A14. Null Object

**Pattern:** Null Object. `TypingIndicator` abstract ← `RealIndicator` and `NullIndicator` (empty `showTypingIndicator()`).

```mermaid
classDiagram
    class TypingIndicator {
        <<abstract>>
        +showTypingIndicator() void
    }
    class RealIndicator {
        +showTypingIndicator() void
    }
    class NullIndicator {
        +showTypingIndicator() void
    }
    TypingIndicator <|-- RealIndicator
    TypingIndicator <|-- NullIndicator
    note for NullIndicator "showTypingIndicator() body is empty — does nothing, every keystroke"
```

---

### A15. Composite

**Pattern:** Composite. `Shape` abstract ← `Circle`/`Rectangle` (leaves) and `Group` (composite holding `Shape[]`).

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +move(dx int, dy int) void
        +getBoundingBox() Rect
    }
    class Circle {
        +move(dx int, dy int) void
        +getBoundingBox() Rect
    }
    class Rectangle {
        +move(dx int, dy int) void
        +getBoundingBox() Rect
    }
    class Group {
        -shapes Shape[]
        +add(s Shape) void
        +move(dx int, dy int) void
        +getBoundingBox() Rect
    }
    Shape <|-- Circle
    Shape <|-- Rectangle
    Shape <|-- Group
    Group o-- "0..*" Shape : shapes
```

---

### A16. Chain of Responsibility

**Pattern:** Chain of Responsibility. `RegistrationChecker` abstract, `EligibilityChecker → CreditHourChecker → PrerequisiteChecker`.

```mermaid
classDiagram
    class RegistrationChecker {
        <<abstract>>
        #nextChecker RegistrationChecker
        +setNext(next RegistrationChecker) void
        +check(student Student, course Course) void
    }
    class EligibilityChecker {
        +check(student Student, course Course) void
    }
    class CreditHourChecker {
        +check(student Student, course Course) void
    }
    class PrerequisiteChecker {
        +check(student Student, course Course) void
    }
    RegistrationChecker <|-- EligibilityChecker
    RegistrationChecker <|-- CreditHourChecker
    RegistrationChecker <|-- PrerequisiteChecker
    RegistrationChecker --> RegistrationChecker : nextChecker
```

---

### A17. Observer

**Pattern:** Observer. `Subscription` = Subject; `LoyaltyTracker`, `RecommendationEngine`, `InventoryForecaster` = Observers. "New systems can be plugged in later without modifying the subscription class" is the Observer-decoupling giveaway, same wording style as Q3.

```mermaid
classDiagram
    class Subscription {
        -listeners TierChangeListener[]
        +attach(l TierChangeListener) void
        +upgradeTier(newTier String) void
        +notify(newTier String) void
    }
    class TierChangeListener {
        <<abstract>>
        +onTierChanged(newTier String) void
    }
    class LoyaltyTracker {
        +onTierChanged(newTier String) void
    }
    class RecommendationEngine {
        +onTierChanged(newTier String) void
    }
    class InventoryForecaster {
        +onTierChanged(newTier String) void
    }
    TierChangeListener <|-- LoyaltyTracker
    TierChangeListener <|-- RecommendationEngine
    TierChangeListener <|-- InventoryForecaster
    Subscription o-- "0..*" TierChangeListener : listeners
```

---

### A18. Null Object

**Pattern:** Null Object. `PrintJob` abstract ← `DocumentPrintJob` (real) and `BlankTestJob` (null, `render()` produces nothing).

```mermaid
classDiagram
    class PrintJob {
        <<abstract>>
        +render() void
    }
    class DocumentPrintJob {
        +render() void
    }
    class BlankTestJob {
        +render() void
    }
    PrintJob <|-- DocumentPrintJob
    PrintJob <|-- BlankTestJob
    note for BlankTestJob "render() body is empty — produces nothing"
```

---

### A19. Composite

**Pattern:** Composite. `OrgUnit` abstract ← `Employee` (leaf) and `Department` (composite, holding mixed `OrgUnit[]` — both Employees directly and sub-Departments).

```mermaid
classDiagram
    class OrgUnit {
        <<abstract>>
        +print(indent int) void
        +getHeadcount() int
    }
    class Employee {
        +print(indent int) void
        +getHeadcount() int
    }
    class Department {
        -members OrgUnit[]
        +add(u OrgUnit) void
        +print(indent int) void
        +getHeadcount() int
    }
    OrgUnit <|-- Employee
    OrgUnit <|-- Department
    Department o-- "0..*" OrgUnit : members
```

---

### A20. Chain of Responsibility

**Pattern:** Chain of Responsibility. `DamageHandler` abstract, `ShieldHandler → ArmorHandler → HealthHandler`, each capable of fully absorbing and stopping the chain early.

```mermaid
classDiagram
    class DamageHandler {
        <<abstract>>
        #nextHandler DamageHandler
        +setNext(next DamageHandler) void
        +processDamage(amount int) void
    }
    class ShieldHandler {
        +processDamage(amount int) void
    }
    class ArmorHandler {
        +processDamage(amount int) void
    }
    class HealthHandler {
        +processDamage(amount int) void
    }
    DamageHandler <|-- ShieldHandler
    DamageHandler <|-- ArmorHandler
    DamageHandler <|-- HealthHandler
    DamageHandler --> DamageHandler : nextHandler
```

---

### A21. Composite + Observer (combo question)

**Primary syllabus pattern (+10):** Composite — `SecurityNode` abstract ← `Sensor` (leaf) and `SecurityZone` (composite, containing sub-zones/sensors).  
**Non-syllabus bonus pattern (+5):** Observer — when any sensor triggers, multiple independent services (siren, app, dispatcher) are notified from the root zone. This is exactly like the reference sheet's tank question layering Template Method + Factory + Strategy onto one scenario — here we layer Observer onto a Composite tree.

```mermaid
classDiagram
    class SecurityNode {
        <<abstract>>
        +trigger() void
    }
    class Sensor {
        +trigger() void
    }
    class SecurityZone {
        -children SecurityNode[]
        -services MonitoringService[]
        +add(n SecurityNode) void
        +attach(s MonitoringService) void
        +trigger() void
        +notify() void
    }
    class MonitoringService {
        <<abstract>>
        +onAlarm() void
    }
    class Siren {
        +onAlarm() void
    }
    class MobileApp {
        +onAlarm() void
    }
    class CallCenterDispatcher {
        +onAlarm() void
    }
    SecurityNode <|-- Sensor
    SecurityNode <|-- SecurityZone
    SecurityZone o-- "0..*" SecurityNode : children
    MonitoringService <|-- Siren
    MonitoringService <|-- MobileApp
    MonitoringService <|-- CallCenterDispatcher
    SecurityZone o-- "0..*" MonitoringService : services
```

_How to read it:_ the `children` relationship is the Composite half (a zone contains sensors and/or smaller zones); the `services` relationship is the Observer half (any zone can notify its attached monitoring services). Both live on the same `SecurityZone` box because, in this design, every zone is both a composite node _and_ a subject.

---

### A22. Chain of Responsibility + Null Object (combo question)

**Primary syllabus pattern (+10):** Chain of Responsibility — `PipelineStage` abstract, `LintStage → TestStage → SecurityScanStage`, each capable of stopping the chain.  
**Non-syllabus bonus pattern (+5):** Null Object — the empty "bot/no-op commit" is represented as a valid `Commit` object whose diff-producing method returns nothing, so the pipeline never special-cases "is this commit empty?"

```mermaid
classDiagram
    class PipelineStage {
        <<abstract>>
        #nextStage PipelineStage
        +setNext(next PipelineStage) void
        +run(commit Commit) void
    }
    class LintStage {
        +run(commit Commit) void
    }
    class TestStage {
        +run(commit Commit) void
    }
    class SecurityScanStage {
        +run(commit Commit) void
    }
    class Commit {
        <<abstract>>
        +getChangedFiles() String[]
    }
    class CodeCommit {
        +getChangedFiles() String[]
    }
    class NoOpBotCommit {
        +getChangedFiles() String[]
    }
    PipelineStage <|-- LintStage
    PipelineStage <|-- TestStage
    PipelineStage <|-- SecurityScanStage
    PipelineStage --> PipelineStage : nextStage
    Commit <|-- CodeCommit
    Commit <|-- NoOpBotCommit
    PipelineStage ..> Commit : processes
    note for NoOpBotCommit "getChangedFiles() returns an empty list — pipeline passes through doing nothing, no special-case check"
```

---

# PART 5 — Last-Minute Self-Check

Before the quiz, cover Part 4 and re-answer Q1–Q22 from memory using just the one-line triggers in the Part 2 table. If you can name the pattern **and** sketch the chain-pointer / children-array / observer-list relationship from memory for every single one, you're ready.

**The three structural "tells" to burn into memory:**

- Observer → Subject **has-a list of** Observer, plus `attach/detach/notify`, and `notify()`'s parameter matches `update()`'s.
- Null Object → abstract base with **two siblings**, one of which does **nothing**.
- Composite → container **has-a list typed as the abstract base itself** (so it can hold a mix of leaves and more containers).
- Chain of Responsibility → abstract handler **has-a pointer to another handler of the same type** (`next`), plus `setNext`.