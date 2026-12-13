# 🏰 The Design Patterns Dojo
### A gamified, zero-to-exam-ready C# quest for Lab Exam 1

> **You are:** a second-year CS student, absolute beginner at C#, about to fight 7 bosses (patterns) before the Lab Exam.
> **Your weapons:** VS Code, the .NET SDK, and SOLID principles.
> **Victory condition:** you can look at *any* messy scenario and (a) write clean, correct C#, (b) explain your design in one sentence, and (c) back it with a unit test — without panicking about which pattern "goes here."

---

## 📜 How this dojo works

1. **Base Camp** — get your tools running (VS Code + .NET + unit tests). Do this once.
2. **7 Levels**, one per pattern, each with:
   - 🧠 **Briefing** — a plain-language analogy, then the formal idea, then a tiny worked example.
   - 🥋 **Training Task** — a 5–15 minute warm-up. Small, forgiving.
   - 👑 **Boss Fight** — a lab-exam-shaped scenario: a paragraph of requirements, you write the class design **and** unit tests, just like the real exam.
   - ✅ **Answer Key** — full solution, explained. *Try the task yourself first — write code, even bad code, before reading this.* That's how the skill actually sticks.
3. **Final Boss** — one combined scenario using 3 patterns together, graded against the **real rubric** (Design 50% / Correctness 25% / Code Quality 15% / Tests 10%).
4. **Appendices** — SOLID cheat sheet, unit-testing cheat sheet, and a self-grading rubric checklist.

### XP Table (track your progress — it's more motivating than it sounds)

| Task | XP |
|---|---|
| Base Camp setup working | 50 |
| Each Training Task completed | 20 |
| Each Boss Fight completed (code + tests) | 80 |
| Final Boss completed | 200 |
| **Total possible** | **910 XP** |

Rip through this in order. Each level assumes you know everything before it.

---

## 🏕️ Base Camp — Environment Setup (do this once)

**Why this matters first:** on the actual exam you'll be creating a project, writing code, and running tests under time pressure. If the mechanics ("how do I even run this") are new to you *during* the exam, you lose time you can't afford. Get this muscle memory now.

### Step 1 — Install the tools
1. Install **VS Code** (you likely have it already).
2. Install the **.NET SDK** (version 8 or later) from `dotnet.microsoft.com`. Verify it worked:
   ```bash
   dotnet --version
   ```
   You should see something like `8.0.xxx`.
3. In VS Code, install the extension **"C# Dev Kit"** (search Extensions panel, `Ctrl+Shift+X`).

### Step 2 — Create a console project
Open a terminal in an empty folder and run:
```bash
dotnet new console -n DojoApp
cd DojoApp
dotnet run
```
You should see `Hello, World!` printed. This `DojoApp` folder is where you'll write pattern code for each level — feel free to just edit `Program.cs` and `dotnet run` repeatedly as you go through levels, or make a new file per class (C# doesn't require one class per file, but it's cleaner).

### Step 3 — Create a unit test project
Design patterns exams almost always want **xUnit** (the most common .NET test framework). From the folder that *contains* `DojoApp` (one level up), run:
```bash
dotnet new xunit -n DojoApp.Tests
cd DojoApp.Tests
dotnet add reference ../DojoApp/DojoApp.csproj
```
This makes `DojoApp.Tests` a project that can "see" the classes in `DojoApp` and test them.

> ⚠️ **Gotcha beginners hit:** by default a `dotnet new console` project is compiled as an **executable** (has a `Main` method), and test projects need to reference its classes as a **library**. Two common fixes if `dotnet add reference` complains or tests can't find your classes:
> - Open `DojoApp/DojoApp.csproj` and make sure `<OutputType>Exe</OutputType>` is there (it's fine for it to stay an Exe — modern SDK-style projects can be referenced either way) — just make sure your classes are **`public`**, not left as `internal` (default for top-level statements doesn't apply to classes you define yourself, but double check).
> - Your classes must be in **namespaces/files VS Code can see** — as long as they're `public class Foo { ... }` somewhere in `DojoApp`, the test project can use them once referenced.

### Step 4 — Write and run your first test
In `DojoApp.Tests`, open the auto-generated `UnitTest1.cs` and replace it with:
```csharp
using Xunit;

public class UnitTest1
{
    [Fact]
    public void Addition_TwoAndTwo_ReturnsFour()
    {
        int result = 2 + 2;
        Assert.Equal(4, result);
    }
}
```
Run it:
```bash
dotnet test
```
You should see `Passed! - Failed: 0, Passed: 1`.

**That's it — you now have a repeatable loop: write a class in `DojoApp`, write a test in `DojoApp.Tests`, run `dotnet test`.** This is exactly the loop you'll use in the real exam and for every Boss Fight below.

### ✅ Base Camp checkpoint (+50 XP)
If `dotnet run` printed Hello World and `dotnet test` showed 1 passed test, you're geared up. Move to Level 1.

---

## ⚔️ Level 1 — Strategy Pattern

### 🧠 Briefing

**Plain-language analogy:** Think of how you get to campus. Sometimes you walk, sometimes you bike, sometimes you take the bus. *You* (the context) don't change — only the *way you travel* (the strategy) changes, and you can swap it at any time. Each travel method does the same job ("get me there") but differently.

**Formal idea:** Strategy defines a **family of interchangeable algorithms**, puts each behind the same interface, and lets the object using them be configured with whichever one it needs — without `if/else` chains checking "which algorithm am I."

**The smell it fixes:** if you ever see a method like this —
```csharp
public decimal CalculateDiscount(string customerType, decimal price)
{
    if (customerType == "Regular") return price * 0.95m;
    else if (customerType == "Vip") return price * 0.80m;
    else if (customerType == "Student") return price * 0.90m;
    return price;
}
```
— that's begging for Strategy. Every time you add a new customer type, you edit this method (violates **Open/Closed Principle**: open for extension, closed for modification).

**Worked example:**
```csharp
public interface IDiscountStrategy
{
    decimal Apply(decimal price);
}

public class RegularDiscount : IDiscountStrategy
{
    public decimal Apply(decimal price) => price * 0.95m;
}

public class VipDiscount : IDiscountStrategy
{
    public decimal Apply(decimal price) => price * 0.80m;
}

public class PriceCalculator
{
    private readonly IDiscountStrategy _strategy;

    public PriceCalculator(IDiscountStrategy strategy)
    {
        _strategy = strategy;
    }

    public decimal GetFinalPrice(decimal price) => _strategy.Apply(price);
}
```
Usage:
```csharp
var calc = new PriceCalculator(new VipDiscount());
Console.WriteLine(calc.GetFinalPrice(100m)); // 80
```
Notice: `PriceCalculator` never asks "what type of discount is this?" — it just calls `_strategy.Apply(...)`. Adding a `StudentDiscount` means writing one new class, **zero edits** to existing code.

### 🥋 Training Task (+20 XP)
Add a `StudentDiscount` class (10% off) to the example above, and write a `Main` method that prints the final price for all three discount types on a `price` of `200`.

<details><summary>✅ Answer</summary>

```csharp
public class StudentDiscount : IDiscountStrategy
{
    public decimal Apply(decimal price) => price * 0.90m;
}

class Program
{
    static void Main()
    {
        decimal price = 200m;
        var strategies = new IDiscountStrategy[]
        {
            new RegularDiscount(),
            new VipDiscount(),
            new StudentDiscount()
        };

        foreach (var s in strategies)
        {
            var calc = new PriceCalculator(s);
            Console.WriteLine($"{s.GetType().Name}: {calc.GetFinalPrice(price)}");
        }
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Sorting Service"

**Scenario (this is how exam questions are phrased — read it like a client brief):**
> A library system needs to sort a list of `Book` objects (each with a `Title` and a `Year`). Sometimes the librarian wants them sorted by title alphabetically, sometimes by year (oldest first). The system should support adding new sort orders later (e.g. "by popularity") **without changing the class that does the sorting**. Write a `BookSorter` class with a method `List<Book> Sort(List<Book> books)` that sorts according to a pluggable rule. Write at least 2 unit tests: one checking sort-by-title, one checking sort-by-year.

Try it yourself first. Think: what's the "algorithm" that varies? What's the fixed context?

<details><summary>✅ Answer Key</summary>

```csharp
// Domain model
public class Book
{
    public string Title { get; set; }
    public int Year { get; set; }

    public Book(string title, int year)
    {
        Title = title;
        Year = year;
    }
}

// Strategy interface
public interface ISortStrategy
{
    List<Book> Sort(List<Book> books);
}

public class TitleSortStrategy : ISortStrategy
{
    public List<Book> Sort(List<Book> books)
        => books.OrderBy(b => b.Title).ToList();
}

public class YearSortStrategy : ISortStrategy
{
    public List<Book> Sort(List<Book> books)
        => books.OrderBy(b => b.Year).ToList();
}

// Context
public class BookSorter
{
    private readonly ISortStrategy _strategy;

    public BookSorter(ISortStrategy strategy)
    {
        _strategy = strategy;
    }

    public List<Book> Sort(List<Book> books) => _strategy.Sort(books);
}
```
(`using System.Linq;` needed for `OrderBy`.)

**Unit tests:**
```csharp
using Xunit;
using System.Collections.Generic;

public class BookSorterTests
{
    [Fact]
    public void Sort_ByTitle_ReturnsAlphabeticalOrder()
    {
        var books = new List<Book>
        {
            new Book("Zebra", 2001),
            new Book("Apple", 1999)
        };
        var sorter = new BookSorter(new TitleSortStrategy());

        var result = sorter.Sort(books);

        Assert.Equal("Apple", result[0].Title);
        Assert.Equal("Zebra", result[1].Title);
    }

    [Fact]
    public void Sort_ByYear_ReturnsOldestFirst()
    {
        var books = new List<Book>
        {
            new Book("Zebra", 2001),
            new Book("Apple", 1999)
        };
        var sorter = new BookSorter(new YearSortStrategy());

        var result = sorter.Sort(books);

        Assert.Equal(1999, result[0].Year);
        Assert.Equal(2001, result[1].Year);
    }
}
```

**Why this earns Rubric 1 marks (design):** `BookSorter` depends only on the `ISortStrategy` **interface** — this is Dependency Inversion (the "D" in SOLID). Adding "sort by popularity" later = one new class, zero changes to `BookSorter` or its tests. If you'd written an `if (sortType == "title")` branch instead, it would still *work* (Rubric 2 fine) but lose most of Rubric 1.
</details>

---

## ⚔️ Level 2 — Template Method Pattern

### 🧠 Briefing

**Plain-language analogy:** A recipe for "making tea" and a recipe for "making coffee" are almost identical: boil water → brew → pour into cup → add condiments. Only the "brew" and "add condiments" steps differ. Template Method writes the **recipe once** (the fixed sequence of steps) in a base class, and lets subclasses override just the steps that actually vary.

**Formal idea:** Define the **skeleton of an algorithm** in a base class method (often marked so it can't be overridden), calling abstract/virtual "hook" methods for the steps that differ. Subclasses fill in the hooks; they can't change the overall sequence.

**Strategy vs Template Method — the question everyone confuses:** Strategy swaps a *whole algorithm* via composition (you hand in an object). Template Method fixes the *sequence of steps* via inheritance and only customizes individual steps. If the overall order of operations never changes, but some steps do → Template Method. If the entire algorithm changes → Strategy.

**Worked example:**
```csharp
public abstract class BeverageMaker
{
    // The "template" — the fixed sequence. Not meant to be overridden.
    public void MakeBeverage()
    {
        BoilWater();
        Brew();
        PourInCup();
        AddCondiments();
    }

    private void BoilWater() => Console.WriteLine("Boiling water...");
    private void PourInCup() => Console.WriteLine("Pouring into cup...");

    protected abstract void Brew();          // varies
    protected abstract void AddCondiments(); // varies
}

public class TeaMaker : BeverageMaker
{
    protected override void Brew() => Console.WriteLine("Steeping tea bag...");
    protected override void AddCondiments() => Console.WriteLine("Adding lemon...");
}

public class CoffeeMaker : BeverageMaker
{
    protected override void Brew() => Console.WriteLine("Dripping coffee through filter...");
    protected override void AddCondiments() => Console.WriteLine("Adding sugar and milk...");
}
```
Usage: `new TeaMaker().MakeBeverage();` — the *caller* never needs to know the steps, only that "a beverage gets made."

### 🥋 Training Task (+20 XP)
Add a `HotChocolateMaker` (brew = "Mixing cocoa powder with hot water", condiments = "Adding marshmallows"). Confirm `MakeBeverage()` still runs all 4 steps in order without you touching `BeverageMaker`.

<details><summary>✅ Answer</summary>

```csharp
public class HotChocolateMaker : BeverageMaker
{
    protected override void Brew() => Console.WriteLine("Mixing cocoa powder with hot water...");
    protected override void AddCondiments() => Console.WriteLine("Adding marshmallows...");
}
```
Nothing in `BeverageMaker` changed — that's the point.
</details>

### 👑 Boss Fight (+80 XP) — "The Report Pipeline"

**Scenario:**
> A company generates reports in different formats (`CSV` and `JSON`) but the overall process is always: (1) fetch raw data (assume it returns a fixed `List<string>` of fake rows for simplicity), (2) format the data into the target format, (3) add a footer line `"-- end of report --"`, (4) print the whole thing. The fetch and footer steps are identical for every format; only formatting differs. Design this with Template Method. Write 2 unit tests verifying each format produces the expected formatted output (you can have the format step return a string instead of printing, to make it testable).

<details><summary>✅ Answer Key</summary>

Key exam insight: **if a step needs to be unit-tested, don't let it just `Console.WriteLine` — return a value.** Printing is for the final glue layer only.

```csharp
public abstract class ReportGenerator
{
    public string GenerateReport(List<string> rawData)
    {
        var fetched = FetchData(rawData);
        var formatted = Format(fetched);
        var footer = "-- end of report --";
        return formatted + "\n" + footer;
    }

    protected virtual List<string> FetchData(List<string> rawData) => rawData; // fixed step
    protected abstract string Format(List<string> data);                      // varies
}

public class CsvReportGenerator : ReportGenerator
{
    protected override string Format(List<string> data) => string.Join(",", data);
}

public class JsonReportGenerator : ReportGenerator
{
    protected override string Format(List<string> data)
        => "[" + string.Join(",", data.Select(d => $"\"{d}\"")) + "]";
}
```

**Unit tests:**
```csharp
using Xunit;
using System.Collections.Generic;

public class ReportGeneratorTests
{
    [Fact]
    public void CsvReport_FormatsAsCommaSeparated()
    {
        var generator = new CsvReportGenerator();
        var result = generator.GenerateReport(new List<string> { "a", "b", "c" });

        Assert.Equal("a,b,c\n-- end of report --", result);
    }

    [Fact]
    public void JsonReport_FormatsAsJsonArray()
    {
        var generator = new JsonReportGenerator();
        var result = generator.GenerateReport(new List<string> { "a", "b" });

        Assert.Equal("[\"a\",\"b\"]\n-- end of report --", result);
    }
}
```
**Design-quality note:** `GenerateReport` is the template — it's not marked `virtual`, signaling "don't override the sequence, only the steps." If you'd made it `virtual` for no reason, a strict grader might ding Rubric 1 slightly for weakening the pattern's intent (anyone could now change the order arbitrarily, defeating the purpose).
</details>

---

## ⚔️ Level 3 — Simple Factory Pattern

### 🧠 Briefing

**Plain-language analogy:** You walk up to a vending machine and press "B4" — you don't care *how* the snack gets dropped, which spring mechanism is used, or how it's wrapped. You just get a `Snack` back. The vending machine's insides (the "factory") decide which concrete item to construct based on your input.

**Formal idea:** Centralize **object creation logic** in one place (often a static method) so client code asks for "a shape called Circle" and gets back an `IShape`, without `new Circle()` scattered across the codebase and without the client needing to know all the concrete classes exist.

> ⚠️ Note: "Simple Factory" isn't one of the classic Gang-of-Four 23 patterns (Factory Method and Abstract Factory are) — it's a simpler, very common idiom. Don't overthink it: it's "one class whose job is to build other classes."

**Worked example:**
```csharp
public interface IShape
{
    double GetArea();
}

public class Circle : IShape
{
    public double Radius { get; set; }
    public Circle(double radius) => Radius = radius;
    public double GetArea() => Math.PI * Radius * Radius;
}

public class Square : IShape
{
    public double Side { get; set; }
    public Square(double side) => Side = side;
    public double GetArea() => Side * Side;
}

public static class ShapeFactory
{
    public static IShape Create(string shapeType, double size)
    {
        return shapeType switch
        {
            "circle" => new Circle(size),
            "square" => new Square(size),
            _ => throw new ArgumentException($"Unknown shape: {shapeType}")
        };
    }
}
```
Usage: `IShape s = ShapeFactory.Create("circle", 5);` — client code never writes `new Circle(...)` directly.

### 🥋 Training Task (+20 XP)
Add a `Triangle` (needs base and height; area = `0.5 * base * height`) to the factory. Write a quick `Main` that creates one of each shape through the factory and prints their areas.

<details><summary>✅ Answer</summary>

```csharp
public class Triangle : IShape
{
    public double Base { get; set; }
    public double Height { get; set; }
    public Triangle(double b, double h) { Base = b; Height = h; }
    public double GetArea() => 0.5 * Base * Height;
}
```
For the factory, since `Triangle` needs two numbers, a quick beginner-friendly fix is to overload or accept an array/tuple:
```csharp
public static IShape Create(string shapeType, params double[] dims)
{
    return shapeType switch
    {
        "circle" => new Circle(dims[0]),
        "square" => new Square(dims[0]),
        "triangle" => new Triangle(dims[0], dims[1]),
        _ => throw new ArgumentException($"Unknown shape: {shapeType}")
    };
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Notification Builder"

**Scenario:**
> A messaging app needs to send `EmailNotification`, `SmsNotification`, or `PushNotification` objects, each implementing `INotification` with a method `string Compose(string message)` that formats the message differently (e.g. Email prepends `"Subject: Alert\n"`, SMS truncates to 160 chars, Push wraps in `"[PUSH] " + message`). Build a factory that creates the right notification type from a string key, and throws a clear exception for unknown types. Write unit tests for: each valid type returns the right concrete behavior, and an invalid type throws.

<details><summary>✅ Answer Key</summary>

```csharp
public interface INotification
{
    string Compose(string message);
}

public class EmailNotification : INotification
{
    public string Compose(string message) => "Subject: Alert\n" + message;
}

public class SmsNotification : INotification
{
    public string Compose(string message)
        => message.Length > 160 ? message.Substring(0, 160) : message;
}

public class PushNotification : INotification
{
    public string Compose(string message) => "[PUSH] " + message;
}

public static class NotificationFactory
{
    public static INotification Create(string type)
    {
        return type switch
        {
            "email" => new EmailNotification(),
            "sms" => new SmsNotification(),
            "push" => new PushNotification(),
            _ => throw new ArgumentException($"Unknown notification type: {type}")
        };
    }
}
```

**Unit tests:**
```csharp
using Xunit;

public class NotificationFactoryTests
{
    [Fact]
    public void Create_Email_ReturnsEmailNotification()
    {
        var notification = NotificationFactory.Create("email");
        Assert.IsType<EmailNotification>(notification);
    }

    [Fact]
    public void Create_Sms_TruncatesLongMessage()
    {
        var notification = NotificationFactory.Create("sms");
        string longMessage = new string('x', 200);

        var result = notification.Compose(longMessage);

        Assert.Equal(160, result.Length);
    }

    [Fact]
    public void Create_UnknownType_ThrowsArgumentException()
    {
        Assert.Throws<ArgumentException>(() => NotificationFactory.Create("carrier-pigeon"));
    }
}
```
**Rubric 1 tip:** notice the factory returns `INotification`, not a concrete type — this means client code can be written against the interface and never needs an `if` statement to decide what to do with the result.
</details>

---

## ⚔️ Level 4 — Null Object Pattern

### 🧠 Briefing

**Plain-language analogy:** Instead of handing someone an empty box and saying "careful, there's nothing in here, check before you open it" (i.e., `null`, and a `null` check everywhere), you hand them a box that's labeled "does nothing when opened" — it behaves like a real box, just inertly. No surprises, no crashes.

**Formal idea:** Replace `null` references (and the defensive `if (x == null)` checks scattered through the codebase) with an object that implements the same interface but performs **no-op / neutral behavior**. Callers can call methods on it exactly like a real object, safely.

**The smell it fixes:**
```csharp
public void Greet(Customer customer)
{
    if (customer != null)
        Console.WriteLine($"Hello, {customer.Name}");
    else
        Console.WriteLine("Hello, Guest");
}
```
Every single place that touches `Customer` needs its own null check, and it's easy to forget one (`NullReferenceException` incoming).

**Worked example:**
```csharp
public interface ICustomer
{
    string Name { get; }
    bool IsNull { get; } // handy escape hatch if you ever need to know
}

public class RealCustomer : ICustomer
{
    public string Name { get; }
    public bool IsNull => false;
    public RealCustomer(string name) => Name = name;
}

public class NullCustomer : ICustomer
{
    public string Name => "Guest";
    public bool IsNull => true;
}

public class Greeter
{
    public void Greet(ICustomer customer)
    {
        Console.WriteLine($"Hello, {customer.Name}"); // no null check needed, ever
    }
}
```
Whoever looks up a customer (e.g., a repository) returns `new NullCustomer()` instead of `null` when nothing is found. Every downstream piece of code just works.

### 🥋 Training Task (+20 XP)
Write a `CustomerRepository` class with a method `ICustomer FindByName(string name)` that searches a hardcoded `List<RealCustomer>` and returns a `NullCustomer` if nothing matches. Test it manually in `Main` with a name that exists and one that doesn't.

<details><summary>✅ Answer</summary>

```csharp
public class CustomerRepository
{
    private List<RealCustomer> _customers = new List<RealCustomer>
    {
        new RealCustomer("Alice"),
        new RealCustomer("Bob")
    };

    public ICustomer FindByName(string name)
    {
        foreach (var c in _customers)
        {
            if (c.Name == name) return c;
        }
        return new NullCustomer();
    }
}
```
```csharp
var repo = new CustomerRepository();
var greeter = new Greeter();
greeter.Greet(repo.FindByName("Alice")); // Hello, Alice
greeter.Greet(repo.FindByName("Zara"));  // Hello, Guest
```
</details>

### 👑 Boss Fight (+80 XP) — "The Discount-Free Cart"

**Scenario:**
> An online store's `ShoppingCart` can have a `IDiscountCode` applied (same shape as Level 1's discount strategies: `decimal Apply(decimal total)`). If no discount code is entered, instead of leaving a `null` discount and special-casing it in `CheckOut()`, design a `NoDiscount` null object so `CheckOut()` never needs an `if (discount != null)` check. Write unit tests confirming: (1) a real discount code reduces the total correctly, (2) checkout with no code applied (i.e. `NoDiscount`) returns the total unchanged.

<details><summary>✅ Answer Key</summary>

```csharp
public interface IDiscountCode
{
    decimal Apply(decimal total);
}

public class PercentageDiscount : IDiscountCode
{
    private readonly decimal _percent;
    public PercentageDiscount(decimal percent) => _percent = percent;
    public decimal Apply(decimal total) => total - (total * _percent / 100m);
}

public class NoDiscount : IDiscountCode
{
    public decimal Apply(decimal total) => total; // no-op
}

public class ShoppingCart
{
    private readonly IDiscountCode _discount;
    private decimal _total;

    public ShoppingCart(IDiscountCode discount = null)
    {
        _discount = discount ?? new NoDiscount(); // the one and only null check, right at the boundary
    }

    public void AddItem(decimal price) => _total += price;

    public decimal CheckOut() => _discount.Apply(_total);
}
```

**Unit tests:**
```csharp
using Xunit;

public class ShoppingCartTests
{
    [Fact]
    public void CheckOut_WithPercentageDiscount_ReducesTotal()
    {
        var cart = new ShoppingCart(new PercentageDiscount(10));
        cart.AddItem(100m);

        var result = cart.CheckOut();

        Assert.Equal(90m, result);
    }

    [Fact]
    public void CheckOut_NoDiscountApplied_ReturnsFullTotal()
    {
        var cart = new ShoppingCart(); // defaults to NoDiscount

        cart.AddItem(50m);
        cart.AddItem(30m);
        var result = cart.CheckOut();

        Assert.Equal(80m, result);
    }
}
```
**Design-quality note:** the `?? new NoDiscount()` null check happens **exactly once**, at construction — the one legitimate place for it. `CheckOut()` itself is 100% null-check-free. That's the whole payoff of this pattern.
</details>

---

## ⚔️ Level 5 — Observer Pattern

### 🧠 Briefing

**Plain-language analogy:** A YouTube channel (the **subject**) has subscribers (**observers**). When the channel uploads a new video, every subscriber gets notified automatically — the channel doesn't need to know *who* its subscribers are individually or *what* each one does with the notification (one opens the app, one gets an email, one gets a push alert). Subscribers can also unsubscribe at any time.

**Formal idea:** Define a **one-to-many dependency**: when one object (the subject) changes state, all its registered dependents (observers) are notified and updated automatically, without the subject being tightly coupled to concrete observer classes.

**Worked example:**
```csharp
public interface IObserver
{
    void Update(string eventData);
}

public class Subject
{
    private readonly List<IObserver> _observers = new List<IObserver>();

    public void Subscribe(IObserver observer) => _observers.Add(observer);
    public void Unsubscribe(IObserver observer) => _observers.Remove(observer);

    protected void Notify(string eventData)
    {
        foreach (var observer in _observers)
            observer.Update(eventData);
    }
}

public class YouTubeChannel : Subject
{
    public void UploadVideo(string title) => Notify($"New video: {title}");
}

public class EmailSubscriber : IObserver
{
    public void Update(string eventData) => Console.WriteLine($"[Email] {eventData}");
}

public class AppNotificationSubscriber : IObserver
{
    public void Update(string eventData) => Console.WriteLine($"[App] {eventData}");
}
```
Usage:
```csharp
var channel = new YouTubeChannel();
channel.Subscribe(new EmailSubscriber());
channel.Subscribe(new AppNotificationSubscriber());
channel.UploadVideo("Design Patterns in 10 Minutes"); // both subscribers print
```

### 🥋 Training Task (+20 XP)
Add an `SmsSubscriber` and write a quick `Main` showing that if you `Unsubscribe` the `EmailSubscriber` before uploading, only the other two fire.

<details><summary>✅ Answer</summary>

```csharp
public class SmsSubscriber : IObserver
{
    public void Update(string eventData) => Console.WriteLine($"[SMS] {eventData}");
}

var channel = new YouTubeChannel();
var email = new EmailSubscriber();
channel.Subscribe(email);
channel.Subscribe(new AppNotificationSubscriber());
channel.Subscribe(new SmsSubscriber());

channel.Unsubscribe(email);
channel.UploadVideo("Unsubscribe test"); // only App and SMS print
```
</details>

### 👑 Boss Fight (+80 XP) — "The Stock Ticker"

**Scenario:**
> A `Stock` class holds a `Price`. When the price changes (via a `SetPrice(decimal newPrice)` method), all registered `IInvestor` observers should be notified with the stock's symbol and new price so they can decide whether to buy/sell. Design this with Observer. Write unit tests verifying: (1) all subscribed investors get notified on a price change, (2) an unsubscribed investor does NOT get notified.

*(Hint: since you can't easily "see" a Console.WriteLine in a unit test, give your test observer a way to record what it received — e.g. a field it stores the last message in.)*

<details><summary>✅ Answer Key</summary>

```csharp
public interface IInvestor
{
    void Notify(string symbol, decimal newPrice);
}

public class Stock
{
    private readonly List<IInvestor> _investors = new List<IInvestor>();
    public string Symbol { get; }
    public decimal Price { get; private set; }

    public Stock(string symbol, decimal initialPrice)
    {
        Symbol = symbol;
        Price = initialPrice;
    }

    public void Subscribe(IInvestor investor) => _investors.Add(investor);
    public void Unsubscribe(IInvestor investor) => _investors.Remove(investor);

    public void SetPrice(decimal newPrice)
    {
        Price = newPrice;
        foreach (var investor in _investors)
            investor.Notify(Symbol, newPrice);
    }
}
```

**A test-friendly fake observer (this trick is worth remembering for the exam — "spy" objects are the easiest way to unit-test Observer):**
```csharp
public class FakeInvestor : IInvestor
{
    public string LastSymbol { get; private set; }
    public decimal LastPrice { get; private set; }
    public int NotifyCallCount { get; private set; }

    public void Notify(string symbol, decimal newPrice)
    {
        LastSymbol = symbol;
        LastPrice = newPrice;
        NotifyCallCount++;
    }
}
```

**Unit tests:**
```csharp
using Xunit;

public class StockTests
{
    [Fact]
    public void SetPrice_NotifiesAllSubscribedInvestors()
    {
        var stock = new Stock("ACME", 100m);
        var investor1 = new FakeInvestor();
        var investor2 = new FakeInvestor();
        stock.Subscribe(investor1);
        stock.Subscribe(investor2);

        stock.SetPrice(105m);

        Assert.Equal(1, investor1.NotifyCallCount);
        Assert.Equal(105m, investor1.LastPrice);
        Assert.Equal(1, investor2.NotifyCallCount);
    }

    [Fact]
    public void SetPrice_UnsubscribedInvestor_DoesNotGetNotified()
    {
        var stock = new Stock("ACME", 100m);
        var investor = new FakeInvestor();
        stock.Subscribe(investor);
        stock.Unsubscribe(investor);

        stock.SetPrice(110m);

        Assert.Equal(0, investor.NotifyCallCount);
    }
}
```
</details>

---

## ⚔️ Level 6 — Composite Pattern

### 🧠 Briefing

**Plain-language analogy:** A folder on your computer can contain files, *or* it can contain other folders (which contain more files or folders, forever). But when you ask "how big is this folder," you don't care whether you're looking at a single file or a deeply nested folder tree — you just call `GetSize()` and it recursively adds everything up. Files and folders are treated **uniformly** through the same interface.

**Formal idea:** Compose objects into **tree structures** to represent part-whole hierarchies. A `Composite` (folder) and a `Leaf` (file) both implement the same interface, so client code can treat an individual object and a group of objects identically.

**Worked example:**
```csharp
public interface IFileSystemItem
{
    string Name { get; }
    long GetSize();
}

public class File : IFileSystemItem
{
    public string Name { get; }
    private readonly long _size;

    public File(string name, long size)
    {
        Name = name;
        _size = size;
    }

    public long GetSize() => _size;
}

public class Folder : IFileSystemItem
{
    public string Name { get; }
    private readonly List<IFileSystemItem> _children = new List<IFileSystemItem>();

    public Folder(string name) => Name = name;

    public void Add(IFileSystemItem item) => _children.Add(item);

    public long GetSize()
    {
        long total = 0;
        foreach (var child in _children)
            total += child.GetSize(); // works whether child is a File or another Folder!
        return total;
    }
}
```
Usage:
```csharp
var root = new Folder("root");
root.Add(new File("notes.txt", 10));
var sub = new Folder("subfolder");
sub.Add(new File("photo.jpg", 500));
root.Add(sub);

Console.WriteLine(root.GetSize()); // 510 — recursion handled it all
```

### 🥋 Training Task (+20 XP)
Add a 3rd nesting level (a folder inside `sub`) and confirm `root.GetSize()` still sums correctly.

<details><summary>✅ Answer</summary>

```csharp
var deepest = new Folder("deepest");
deepest.Add(new File("secret.txt", 25));
sub.Add(deepest);

Console.WriteLine(root.GetSize()); // 10 + 500 + 25 = 535
```
No change to `Folder.GetSize()` was needed — that's the proof the pattern works. The recursion naturally handles any depth.
</details>

### 👑 Boss Fight (+80 XP) — "The Org Chart Salary Report"

**Scenario:**
> A company's org chart has `Employee`s (leaf) and `Manager`s (composite, since a manager has a list of direct reports who can themselves be employees or managers). Every node has a `Name` and a `Salary`. Design a `GetTotalSalary()` method that, called on any node, returns that node's own salary plus the total salary of everyone under them (recursively). Write unit tests: (1) a single employee's total salary is just their own salary, (2) a manager with 2 direct employee reports sums correctly, (3) a manager with a nested manager (reports of reports) sums correctly across all levels.

<details><summary>✅ Answer Key</summary>

```csharp
public interface IOrgMember
{
    string Name { get; }
    decimal GetTotalSalary();
}

public class Employee : IOrgMember
{
    public string Name { get; }
    private readonly decimal _salary;

    public Employee(string name, decimal salary)
    {
        Name = name;
        _salary = salary;
    }

    public decimal GetTotalSalary() => _salary;
}

public class Manager : IOrgMember
{
    public string Name { get; }
    private readonly decimal _salary;
    private readonly List<IOrgMember> _reports = new List<IOrgMember>();

    public Manager(string name, decimal salary)
    {
        Name = name;
        _salary = salary;
    }

    public void AddReport(IOrgMember member) => _reports.Add(member);

    public decimal GetTotalSalary()
    {
        decimal total = _salary;
        foreach (var report in _reports)
            total += report.GetTotalSalary(); // recursion — works for Employee or nested Manager
        return total;
    }
}
```

**Unit tests:**
```csharp
using Xunit;

public class OrgMemberTests
{
    [Fact]
    public void Employee_GetTotalSalary_ReturnsOwnSalaryOnly()
    {
        var employee = new Employee("Alice", 50000m);
        Assert.Equal(50000m, employee.GetTotalSalary());
    }

    [Fact]
    public void Manager_WithTwoReports_SumsCorrectly()
    {
        var manager = new Manager("Bob", 80000m);
        manager.AddReport(new Employee("Alice", 50000m));
        manager.AddReport(new Employee("Carol", 55000m));

        Assert.Equal(185000m, manager.GetTotalSalary()); // 80000 + 50000 + 55000
    }

    [Fact]
    public void Manager_WithNestedManager_SumsAcrossAllLevels()
    {
        var topManager = new Manager("Dana", 100000m);
        var midManager = new Manager("Eve", 70000m);
        midManager.AddReport(new Employee("Frank", 40000m));
        topManager.AddReport(midManager);
        topManager.AddReport(new Employee("Grace", 45000m));

        // 100000 (Dana) + 70000 (Eve) + 40000 (Frank) + 45000 (Grace)
        Assert.Equal(255000m, topManager.GetTotalSalary());
    }
}
```
**Rubric 1 tip:** the key design signal graders look for is that `Manager.GetTotalSalary()` calls `IOrgMember.GetTotalSalary()` polymorphically — it never checks "is this report an Employee or a Manager?" If you see yourself writing `if (report is Manager) ... else ...` inside a Composite, you've broken the pattern.
</details>

---

## ⚔️ Level 7 — Chain of Responsibility Pattern

### 🧠 Briefing

**Plain-language analogy:** You submit an IT help-desk ticket. First-line support looks at it — if they can solve it (e.g. "reset my password"), they do, and it stops there. If not, they pass it up to second-line support. If *they* can't solve it either, it goes to engineering. Each handler either deals with the request or passes it along — the person submitting the ticket never needs to know how many levels exist.

**Formal idea:** Give more than one object a chance to handle a request by **chaining the receiving objects** and passing the request along the chain until one handles it (or it falls through, unhandled).

**Worked example:**
```csharp
public abstract class SupportHandler
{
    protected SupportHandler _next;

    public void SetNext(SupportHandler next) => _next = next;

    public void Handle(string issue, int severity)
    {
        if (CanHandle(severity))
            Console.WriteLine($"{GetType().Name} resolved: {issue}");
        else if (_next != null)
            _next.Handle(issue, severity);
        else
            Console.WriteLine($"No one could handle: {issue}");
    }

    protected abstract bool CanHandle(int severity);
}

public class FirstLineSupport : SupportHandler
{
    protected override bool CanHandle(int severity) => severity <= 1;
}

public class SecondLineSupport : SupportHandler
{
    protected override bool CanHandle(int severity) => severity <= 3;
}

public class EngineeringSupport : SupportHandler
{
    protected override bool CanHandle(int severity) => severity <= 5;
}
```
Usage:
```csharp
var first = new FirstLineSupport();
var second = new SecondLineSupport();
var eng = new EngineeringSupport();
first.SetNext(second);
second.SetNext(eng);

first.Handle("Password reset", 1);   // FirstLineSupport resolves
first.Handle("Server crash", 4);     // EngineeringSupport resolves
```

### 🥋 Training Task (+20 XP)
Add a 4th handler `ExecutiveEscalation` that handles anything (`severity <= int.MaxValue`), so nothing ever falls through unhandled. Chain it after `EngineeringSupport`.

<details><summary>✅ Answer</summary>

```csharp
public class ExecutiveEscalation : SupportHandler
{
    protected override bool CanHandle(int severity) => true; // catches everything
}

eng.SetNext(new ExecutiveEscalation());
first.Handle("Nuclear meltdown", 999); // ExecutiveEscalation resolves
```
</details>

### 👑 Boss Fight (+80 XP) — "The Expense Approval Chain"

**Scenario:**
> A company approves expense requests based on amount: a `TeamLead` can approve up to `$1000`, a `Director` up to `$10000`, and a `VP` can approve anything above that. Design a chain where an `ExpenseRequest` (amount + description) is passed along until someone approves it, returning **who approved it** (not just printing — make it testable). Write unit tests: (1) a small amount is approved by `TeamLead`, (2) a mid-size amount skips to `Director`, (3) a very large amount reaches `VP`.

<details><summary>✅ Answer Key</summary>

Key testability trick, same lesson as Observer's Boss Fight: **return a value instead of only printing**, so a unit test can assert on it.

```csharp
public abstract class Approver
{
    protected Approver _next;
    public void SetNext(Approver next) => _next = next;

    public string Approve(decimal amount)
    {
        if (CanApprove(amount))
            return GetType().Name;
        if (_next != null)
            return _next.Approve(amount);
        return "Unapproved";
    }

    protected abstract bool CanApprove(decimal amount);
}

public class TeamLead : Approver
{
    protected override bool CanApprove(decimal amount) => amount <= 1000m;
}

public class Director : Approver
{
    protected override bool CanApprove(decimal amount) => amount <= 10000m;
}

public class VP : Approver
{
    protected override bool CanApprove(decimal amount) => true; // anything left over
}
```

**Unit tests:**
```csharp
using Xunit;

public class ApproverTests
{
    private Approver BuildChain()
    {
        var lead = new TeamLead();
        var director = new Director();
        var vp = new VP();
        lead.SetNext(director);
        director.SetNext(vp);
        return lead; // entry point of the chain
    }

    [Fact]
    public void SmallAmount_ApprovedByTeamLead()
    {
        var chain = BuildChain();
        var result = chain.Approve(500m);
        Assert.Equal("TeamLead", result);
    }

    [Fact]
    public void MidAmount_ApprovedByDirector()
    {
        var chain = BuildChain();
        var result = chain.Approve(5000m);
        Assert.Equal("Director", result);
    }

    [Fact]
    public void LargeAmount_ApprovedByVP()
    {
        var chain = BuildChain();
        var result = chain.Approve(50000m);
        Assert.Equal("VP", result);
    }
}
```
</details>

---

## 👑👑 FINAL BOSS (+200 XP) — "The Support Ticket Platform"

This is deliberately shaped like an actual Lab Exam question: one paragraph, multiple patterns implied, and you must *notice* them yourself rather than being told "use Observer here."

### Scenario
> Build a small support-ticket system.
> - A `Ticket` has a `Description` and a `Severity` (1 = low, 2 = medium, 3 = high).
> - Tickets are routed through a chain of handlers by severity: `JuniorAgent` (severity 1), `SeniorAgent` (severity 2), `Manager` (severity 3 and above).
> - Whenever a ticket is resolved, all subscribed `IObserver`s (e.g., a `TicketLogger` and a `CustomerNotifier`) should be informed of who resolved it and the description.
> - If a ticket somehow has no assigned severity handler available (e.g., the chain isn't set up), the system should use a **safe default handler** that does nothing harmful and simply logs "no handler available" instead of crashing — rather than special-casing `null` checks everywhere a handler might be missing.
> - Write unit tests for: the chain resolving correctly at each severity level, and observers being notified correctly on resolution.

**Stop and think before expanding the answer:** which 3 patterns from this dojo map onto "routed through a chain," "observers informed," and "safe default instead of null checks"? (Chain of Responsibility, Observer, Null Object — in that order.) Try designing the classes yourself first.

<details><summary>✅ Full Answer Key</summary>

```csharp
using System;
using System.Collections.Generic;

// ---------- Domain ----------
public class Ticket
{
    public string Description { get; }
    public int Severity { get; }

    public Ticket(string description, int severity)
    {
        Description = description;
        Severity = severity;
    }
}

// ---------- Observer side ----------
public interface ITicketObserver
{
    void OnResolved(string resolver, string description);
}

public class TicketLogger : ITicketObserver
{
    public List<string> Log { get; } = new List<string>();

    public void OnResolved(string resolver, string description)
        => Log.Add($"{resolver} resolved: {description}");
}

public class CustomerNotifier : ITicketObserver
{
    public int NotificationCount { get; private set; }

    public void OnResolved(string resolver, string description) => NotificationCount++;
}

// ---------- Chain of Responsibility side, with Observer baked in ----------
public abstract class TicketHandler
{
    protected TicketHandler Next = new NoHandler(); // Null Object as the default "next"
    private readonly List<ITicketObserver> _observers = new List<ITicketObserver>();

    public void SetNext(TicketHandler next) => Next = next;
    public void Subscribe(ITicketObserver observer) => _observers.Add(observer);

    public string Handle(Ticket ticket)
    {
        if (CanHandle(ticket.Severity))
        {
            string resolver = GetType().Name;
            NotifyObservers(resolver, ticket.Description);
            return resolver;
        }
        return Next.Handle(ticket);
    }

    protected void NotifyObservers(string resolver, string description)
    {
        foreach (var observer in _observers)
            observer.OnResolved(resolver, description);
    }

    protected abstract bool CanHandle(int severity);
}

public class JuniorAgent : TicketHandler
{
    protected override bool CanHandle(int severity) => severity <= 1;
}

public class SeniorAgent : TicketHandler
{
    protected override bool CanHandle(int severity) => severity <= 2;
}

public class Manager : TicketHandler
{
    protected override bool CanHandle(int severity) => severity >= 3;
}

// Null Object: a safe terminal handler instead of null-checking "is Next set?" everywhere
public class NoHandler : TicketHandler
{
    protected override bool CanHandle(int severity) => true; // always "handles" it, safely

    public new string Handle(Ticket ticket)
    {
        Console.WriteLine("no handler available");
        return "NoHandler";
    }
}
```

> **Beginner note on the `NoHandler` trick above:** making `Next` default to a `NoHandler()` instead of `null` means `Handle()` never needs `if (Next != null)`. This is exactly Level 4's lesson, applied inside Level 7's pattern — that's the kind of cross-pattern thinking Rubric 1 rewards.

**Wiring it together (this would live in your "composition root," e.g. `Main` or a setup method):**
```csharp
var junior = new JuniorAgent();
var senior = new SeniorAgent();
var manager = new Manager();
junior.SetNext(senior);
senior.SetNext(manager);

var logger = new TicketLogger();
var notifier = new CustomerNotifier();
foreach (var handler in new TicketHandler[] { junior, senior, manager })
{
    handler.Subscribe(logger);
    handler.Subscribe(notifier);
}
```

**Unit tests:**
```csharp
using Xunit;

public class TicketHandlerTests
{
    private (TicketHandler chain, TicketLogger logger, CustomerNotifier notifier) BuildSystem()
    {
        var junior = new JuniorAgent();
        var senior = new SeniorAgent();
        var manager = new Manager();
        junior.SetNext(senior);
        senior.SetNext(manager);

        var logger = new TicketLogger();
        var notifier = new CustomerNotifier();
        foreach (var handler in new TicketHandler[] { junior, senior, manager })
        {
            handler.Subscribe(logger);
            handler.Subscribe(notifier);
        }
        return (junior, logger, notifier);
    }

    [Fact]
    public void LowSeverityTicket_ResolvedByJuniorAgent()
    {
        var (chain, _, _) = BuildSystem();
        var result = chain.Handle(new Ticket("Can't log in", 1));
        Assert.Equal("JuniorAgent", result);
    }

    [Fact]
    public void MediumSeverityTicket_ResolvedBySeniorAgent()
    {
        var (chain, _, _) = BuildSystem();
        var result = chain.Handle(new Ticket("Payment failed", 2));
        Assert.Equal("SeniorAgent", result);
    }

    [Fact]
    public void HighSeverityTicket_ResolvedByManager()
    {
        var (chain, _, _) = BuildSystem();
        var result = chain.Handle(new Ticket("Data breach", 3));
        Assert.Equal("Manager", result);
    }

    [Fact]
    public void ResolvedTicket_NotifiesAllObservers()
    {
        var (chain, logger, notifier) = BuildSystem();
        chain.Handle(new Ticket("Server down", 3));

        Assert.Single(logger.Log);
        Assert.Contains("Manager resolved: Server down", logger.Log[0]);
        Assert.Equal(1, notifier.NotificationCount);
    }
}
```
</details>

---

## 📘 Appendix A — SOLID Cheat Sheet (Rubric 1 is basically "did you follow these")

| Principle | One-sentence meaning | Where you saw it above |
|---|---|---|
| **S** — Single Responsibility | A class should have one reason to change | `BookSorter` only sorts; it doesn't fetch books or print them |
| **O** — Open/Closed | Open for extension, closed for modification | Adding `StudentDiscount` never touched `PriceCalculator` |
| **L** — Liskov Substitution | A subclass must be usable anywhere its base type is expected | Any `IOrgMember` (Employee or Manager) works wherever the interface is expected |
| **I** — Interface Segregation | Don't force a class to implement methods it doesn't need | `ISortStrategy` has exactly one method — no bloat |
| **D** — Dependency Inversion | Depend on abstractions, not concrete classes | `PriceCalculator` depends on `IDiscountStrategy`, never on `VipDiscount` directly |

**The single biggest design mistake to avoid on the exam:** a giant `if/else` or `switch` chain checking an object's "type" to decide behavior. Almost every pattern above exists specifically to replace that smell with polymorphism.

---

## 📘 Appendix B — Unit Testing Cheat Sheet (xUnit)

```csharp
using Xunit;

public class ExampleTests
{
    [Fact] // a single, parameterless test
    public void MethodName_Scenario_ExpectedResult()
    {
        // Arrange — set up objects
        var sut = new SomeClass(); // "sut" = system under test

        // Act — call the method you're testing
        var result = sut.DoSomething();

        // Assert — check the result
        Assert.Equal(42, result);
    }

    [Theory] // a test that runs multiple times with different inputs
    [InlineData(1, 2, 3)]
    [InlineData(5, 5, 10)]
    public void Add_TwoNumbers_ReturnsSum(int a, int b, int expected)
    {
        Assert.Equal(expected, a + b);
    }
}
```

**Common assertions you'll actually need:**
| Assertion | Use for |
|---|---|
| `Assert.Equal(expected, actual)` | values match |
| `Assert.True(condition)` / `Assert.False(condition)` | boolean checks |
| `Assert.Throws<ExceptionType>(() => someCall())` | confirming an exception is thrown |
| `Assert.IsType<T>(obj)` | confirming the concrete type returned |
| `Assert.Contains(item, collection)` | a list/string contains something |
| `Assert.Single(collection)` | a collection has exactly one item |
| `Assert.Null(obj)` / `Assert.NotNull(obj)` | null checks (rare once you've used Null Object!) |

**Exam-day naming convention that reads well to graders:** `MethodName_Scenario_ExpectedBehavior` (e.g. `CheckOut_NoDiscountApplied_ReturnsFullTotal`) — a grader can understand what broke from the test name alone, without reading the body. This is a Rubric 3 (code quality) win for free.

**The #1 testability trick used throughout this dojo:** if a method only prints to the console, you can't assert on it. Either (a) have it **return** a value, or (b) use a **fake/spy object** (like `FakeInvestor` in Level 5) that records what it received so your test can check it afterward.

---

## 📘 Appendix C — Self-Grading Rubric Checklist

Before submitting *anything* on the real exam (or a Boss Fight above), run through this:

**Rubric 1 — Design Quality (50%)**
- [ ] Is there any `if/else` or `switch` checking an object's "type" that could instead be polymorphism?
- [ ] Does every class have one clear job (Single Responsibility)?
- [ ] Do my classes depend on interfaces, not concrete classes, where it matters?
- [ ] Could I add a new variant (new discount, new shape, new handler) without editing existing classes?
- [ ] Are there scattered `null` checks that a Null Object could eliminate?

**Rubric 2 — Correctness (25%)**
- [ ] Did I actually run `dotnet run` / `dotnet test` and see it work, not just "look correct"?
- [ ] Did I handle the edge case the scenario implied (empty list, unknown type, zero amount)?

**Rubric 3 — Code Quality & Formatting (15%)**
- [ ] Consistent indentation, meaningful variable names, no leftover debug `Console.WriteLine`s.
- [ ] No dead code, no commented-out blocks.
- [ ] Methods are short and do one thing.

**Rubric 4 — Unit Tests (10%)**
- [ ] Did I write the exact number of tests asked for (no more panic-tests, no fewer)?
- [ ] Does each test name describe the scenario and expected result?
- [ ] Do my tests actually fail if I break the logic? (Quick sanity check: temporarily break your code and confirm the test goes red, then fix it back.)

---

## 🏆 You've cleared the dojo

Recap of what each pattern is *for*, in one line each — if you can say these from memory, you're exam-ready:

- **Strategy** — swap an entire algorithm at runtime via composition.
- **Template Method** — fix the sequence of steps, let subclasses override individual steps.
- **Simple Factory** — centralize object creation so callers don't `new` concrete classes directly.
- **Null Object** — replace `null` + scattered checks with a safe, do-nothing implementation.
- **Observer** — one-to-many notification without tight coupling between subject and subscribers.
- **Composite** — treat individual objects and groups of objects uniformly via recursion.
- **Chain of Responsibility** — pass a request along a chain until someone (or nothing) handles it.

Good luck on Lab Exam 1. 🎓
