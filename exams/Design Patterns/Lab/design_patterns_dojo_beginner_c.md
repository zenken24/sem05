# 🏰 The Design Patterns Dojo (Beginner C# Edition)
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

> ⚠️ **Gotcha beginners hit:** by default a `dotnet new console` project is compiled as an **executable** (has a `Main` method), and test projects need to reference its classes as a **library**. Always mark your classes and methods as **`public`** so `DojoApp.Tests` can access them easily.

### Step 4 — Write and run your first test
In `DojoApp.Tests`, open `UnitTest1.cs` and replace it with:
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

**Plain-language analogy:** Think of how you get to campus. Sometimes you walk, sometimes you bike, sometimes you take the bus. *You* (the context) don't change — only the *way you travel* (the strategy) changes, and you can swap it at any time.

**Formal idea:** Strategy defines a **family of interchangeable algorithms**, puts each behind the same interface, and lets the object using them be configured with whichever one it needs — without `if/else` chains.

**The smell it fixes:**
```csharp
public class BadDiscountCalculator
{
    public decimal CalculateDiscount(string customerType, decimal price)
    {
        if (customerType == "Regular")
        {
            return price * 0.95m;
        }
        else if (customerType == "Vip")
        {
            return price * 0.80m;
        }
        else if (customerType == "Student")
        {
            return price * 0.90m;
        }
        else
        {
            return price;
        }
    }
}
```

**Worked example:**
```csharp
using System;

public interface IDiscountStrategy
{
    decimal Apply(decimal price);
}

public class RegularDiscount : IDiscountStrategy
{
    public decimal Apply(decimal price)
    {
        return price * 0.95m;
    }
}

public class VipDiscount : IDiscountStrategy
{
    public decimal Apply(decimal price)
    {
        return price * 0.80m;
    }
}

public class PriceCalculator
{
    private IDiscountStrategy _strategy;

    public PriceCalculator(IDiscountStrategy strategy)
    {
        _strategy = strategy;
    }

    public decimal GetFinalPrice(decimal price)
    {
        return _strategy.Apply(price);
    }
}
```
Usage:
```csharp
PriceCalculator calc = new PriceCalculator(new VipDiscount());
decimal finalPrice = calc.GetFinalPrice(100m);
Console.WriteLine(finalPrice); // 80
```

### 🥋 Training Task (+20 XP)
Add a `StudentDiscount` class (10% off) to the example above, and write a `Main` method that prints the final price for all three discount types on a `price` of `200`.

<details><summary>✅ Answer</summary>

```csharp
using System;

public class StudentDiscount : IDiscountStrategy
{
    public decimal Apply(decimal price)
    {
        return price * 0.90m;
    }
}

public class Program
{
    public static void Main()
    {
        decimal price = 200m;

        IDiscountStrategy[] strategies = new IDiscountStrategy[]
        {
            new RegularDiscount(),
            new VipDiscount(),
            new StudentDiscount()
        };

        foreach (IDiscountStrategy s in strategies)
        {
            PriceCalculator calc = new PriceCalculator(s);
            Console.WriteLine(s.GetType().Name + ": " + calc.GetFinalPrice(price));
        }
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Sorting Service"

**Scenario:**
> A library system needs to sort a list of `Book` objects (each with a `Title` and a `Year`). Sometimes the librarian wants them sorted by title alphabetically, sometimes by year (oldest first). The system should support adding new sort orders later (e.g. "by popularity") **without changing the class that does the sorting**. Write a `BookSorter` class with a method `List<Book> Sort(List<Book> books)` that sorts according to a pluggable rule. Write at least 2 unit tests: one checking sort-by-title, one checking sort-by-year.

<details><summary>✅ Answer Key</summary>

```csharp
using System.Collections.Generic;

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

public interface ISortStrategy
{
    List<Book> Sort(List<Book> books);
}

public class TitleSortStrategy : ISortStrategy
{
    public List<Book> Sort(List<Book> books)
    {
        List<Book> copy = new List<Book>(books);
        copy.Sort((a, b) => string.Compare(a.Title, b.Title));
        return copy;
    }
}

public class YearSortStrategy : ISortStrategy
{
    public List<Book> Sort(List<Book> books)
    {
        List<Book> copy = new List<Book>(books);
        copy.Sort((a, b) => a.Year.CompareTo(b.Year));
        return copy;
    }
}

public class BookSorter
{
    private ISortStrategy _strategy;

    public BookSorter(ISortStrategy strategy)
    {
        _strategy = strategy;
    }

    public List<Book> Sort(List<Book> books)
    {
        return _strategy.Sort(books);
    }
}
```

**Unit tests:**
```csharp
using System.Collections.Generic;
using Xunit;

public class BookSorterTests
{
    [Fact]
    public void Sort_ByTitle_ReturnsAlphabeticalOrder()
    {
        List<Book> books = new List<Book>
        {
            new Book("Zebra", 2001),
            new Book("Apple", 1999)
        };
        BookSorter sorter = new BookSorter(new TitleSortStrategy());

        List<Book> result = sorter.Sort(books);

        Assert.Equal("Apple", result[0].Title);
        Assert.Equal("Zebra", result[1].Title);
    }

    [Fact]
    public void Sort_ByYear_ReturnsOldestFirst()
    {
        List<Book> books = new List<Book>
        {
            new Book("Zebra", 2001),
            new Book("Apple", 1999)
        };
        BookSorter sorter = new BookSorter(new YearSortStrategy());

        List<Book> result = sorter.Sort(books);

        Assert.Equal(1999, result[0].Year);
        Assert.Equal(2001, result[1].Year);
    }
}
```
</details>

---

## ⚔️ Level 2 — Template Method Pattern

### 🧠 Briefing

**Plain-language analogy:** A recipe for "making tea" and a recipe for "making coffee" are almost identical: boil water → brew → pour into cup → add condiments. Only the "brew" and "add condiments" steps differ.

**Formal idea:** Define the **skeleton of an algorithm** in a base class method, calling `abstract` or `virtual` methods for the steps that subclasses customize.

**Worked example:**
```csharp
using System;

public abstract class BeverageMaker
{
    public void MakeBeverage()
    {
        BoilWater();
        Brew();
        PourInCup();
        AddCondiments();
    }

    private void BoilWater()
    {
        Console.WriteLine("Boiling water...");
    }

    private void PourInCup()
    {
        Console.WriteLine("Pouring into cup...");
    }

    protected abstract void Brew();
    protected abstract void AddCondiments();
}

public class TeaMaker : BeverageMaker
{
    protected override void Brew()
    {
        Console.WriteLine("Steeping tea bag...");
    }

    protected override void AddCondiments()
    {
        Console.WriteLine("Adding lemon...");
    }
}

public class CoffeeMaker : BeverageMaker
{
    protected override void Brew()
    {
        Console.WriteLine("Dripping coffee through filter...");
    }

    protected override void AddCondiments()
    {
        Console.WriteLine("Adding sugar and milk...");
    }
}
```
Usage:
```csharp
BeverageMaker tea = new TeaMaker();
tea.MakeBeverage();
```

### 🥋 Training Task (+20 XP)
Add a `HotChocolateMaker` (brew = `"Mixing cocoa powder with hot water..."`, condiments = `"Adding marshmallows..."`).

<details><summary>✅ Answer</summary>

```csharp
using System;

public class HotChocolateMaker : BeverageMaker
{
    protected override void Brew()
    {
        Console.WriteLine("Mixing cocoa powder with hot water...");
    }

    protected override void AddCondiments()
    {
        Console.WriteLine("Adding marshmallows...");
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Report Pipeline"

**Scenario:**
> A company generates reports in different formats (`CSV` and `JSON`) but the overall process is always: (1) fetch raw data, (2) format the data into the target format, (3) add a footer line `"-- end of report --"`, (4) return/output the whole report. The fetch and footer steps are identical for every format; only formatting differs. Design this with Template Method and write 2 unit tests.

<details><summary>✅ Answer Key</summary>

```csharp
using System.Collections.Generic;

public abstract class ReportGenerator
{
    public string GenerateReport(List<string> rawData)
    {
        List<string> fetched = FetchData(rawData);
        string formatted = Format(fetched);
        string footer = "-- end of report --";
        return formatted + "\n" + footer;
    }

    protected virtual List<string> FetchData(List<string> rawData)
    {
        return rawData;
    }

    protected abstract string Format(List<string> data);
}

public class CsvReportGenerator : ReportGenerator
{
    protected override string Format(List<string> data)
    {
        return string.Join(",", data);
    }
}

public class JsonReportGenerator : ReportGenerator
{
    protected override string Format(List<string> data)
    {
        List<string> quotedItems = new List<string>();
        foreach (string item in data)
        {
            quotedItems.Add("\"" + item + "\"");
        }
        return "[" + string.Join(",", quotedItems) + "]";
    }
}
```

**Unit tests:**
```csharp
using System.Collections.Generic;
using Xunit;

public class ReportGeneratorTests
{
    [Fact]
    public void CsvReport_FormatsAsCommaSeparated()
    {
        ReportGenerator generator = new CsvReportGenerator();
        List<string> rows = new List<string> { "a", "b", "c" };

        string result = generator.GenerateReport(rows);

        Assert.Equal("a,b,c\n-- end of report --", result);
    }

    [Fact]
    public void JsonReport_FormatsAsJsonArray()
    {
        ReportGenerator generator = new JsonReportGenerator();
        List<string> rows = new List<string> { "a", "b" };

        string result = generator.GenerateReport(rows);

        Assert.Equal("[\"a\",\"b\"]\n-- end of report --", result);
    }
}
```
</details>

---

## ⚔️ Level 3 — Simple Factory Pattern

### 🧠 Briefing

**Plain-language analogy:** You walk up to a vending machine and press a button — you don't care how the item is constructed inside, you just get back what you asked for.

**Formal idea:** Centralize **object creation logic** in one place (such as a static method) so callers ask for a type by name/key and receive an interface type.

**Worked example:**
```csharp
using System;

public interface IShape
{
    double GetArea();
}

public class Circle : IShape
{
    public double Radius { get; set; }

    public Circle(double radius)
    {
        Radius = radius;
    }

    public double GetArea()
    {
        return Math.PI * Radius * Radius;
    }
}

public class Square : IShape
{
    public double Side { get; set; }

    public Square(double side)
    {
        Side = side;
    }

    public double GetArea()
    {
        return Side * Side;
    }
}

public class ShapeFactory
{
    public static IShape Create(string shapeType, double size)
    {
        if (shapeType == "circle")
        {
            return new Circle(size);
        }
        else if (shapeType == "square")
        {
            return new Square(size);
        }
        else
        {
            throw new ArgumentException("Unknown shape: " + shapeType);
        }
    }
}
```
Usage:
```csharp
IShape s = ShapeFactory.Create("circle", 5);
Console.WriteLine(s.GetArea());
```

### 🥋 Training Task (+20 XP)
Add a `Triangle` (base and height; area = `0.5 * base * height`) and update the factory so it can create circles, squares, and triangles.

<details><summary>✅ Answer</summary>

```csharp
using System;

public class Triangle : IShape
{
    public double Base { get; set; }
    public double Height { get; set; }

    public Triangle(double b, double h)
    {
        Base = b;
        Height = h;
    }

    public double GetArea()
    {
        return 0.5 * Base * Height;
    }
}

public class ExtendedShapeFactory
{
    public static IShape Create(string shapeType, double first, double second = 0)
    {
        if (shapeType == "circle")
        {
            return new Circle(first);
        }
        else if (shapeType == "square")
        {
            return new Square(first);
        }
        else if (shapeType == "triangle")
        {
            return new Triangle(first, second);
        }
        else
        {
            throw new ArgumentException("Unknown shape: " + shapeType);
        }
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Notification Builder"

**Scenario:**
> A messaging app needs `EmailNotification`, `SmsNotification`, or `PushNotification` objects, each implementing `INotification` with `string Compose(string message)`:
> - Email prepends `"Subject: Alert\n"`
> - SMS truncates messages longer than 160 characters to 160 characters
> - Push prepends `"[PUSH] "`
> Create a factory class that builds the right `INotification` from a string key and throws `ArgumentException` for unknown keys. Write unit tests for valid types and an unknown type.

<details><summary>✅ Answer Key</summary>

```csharp
using System;

public interface INotification
{
    string Compose(string message);
}

public class EmailNotification : INotification
{
    public string Compose(string message)
    {
        return "Subject: Alert\n" + message;
    }
}

public class SmsNotification : INotification
{
    public string Compose(string message)
    {
        if (message.Length > 160)
        {
            return message.Substring(0, 160);
        }
        return message;
    }
}

public class PushNotification : INotification
{
    public string Compose(string message)
    {
        return "[PUSH] " + message;
    }
}

public class NotificationFactory
{
    public static INotification Create(string type)
    {
        if (type == "email")
        {
            return new EmailNotification();
        }
        else if (type == "sms")
        {
            return new SmsNotification();
        }
        else if (type == "push")
        {
            return new PushNotification();
        }
        else
        {
            throw new ArgumentException("Unknown notification type: " + type);
        }
    }
}
```

**Unit tests:**
```csharp
using System;
using Xunit;

public class NotificationFactoryTests
{
    [Fact]
    public void Create_Email_ReturnsEmailNotification()
    {
        INotification notification = NotificationFactory.Create("email");
        Assert.IsType<EmailNotification>(notification);
    }

    [Fact]
    public void Create_Sms_TruncatesLongMessage()
    {
        INotification notification = NotificationFactory.Create("sms");
        string longMessage = new string('x', 200);

        string result = notification.Compose(longMessage);

        Assert.Equal(160, result.Length);
    }

    [Fact]
    public void Create_UnknownType_ThrowsArgumentException()
    {
        Assert.Throws<ArgumentException>(() =>
        {
            NotificationFactory.Create("carrier-pigeon");
        });
    }
}
```
</details>

---

## ⚔️ Level 4 — Null Object Pattern

### 🧠 Briefing

**Plain-language analogy:** Instead of returning `null` when no user is found and forcing every caller to write `if (user != null)`, return a `GuestCustomer` object that safely does the default behavior.

**Formal idea:** Replace `null` with an object implementing the same interface that performs safe, neutral ("no-op" or default) behavior.

**Worked example:**
```csharp
using System;

public interface ICustomer
{
    string Name { get; }
    bool IsNull { get; }
}

public class RealCustomer : ICustomer
{
    public string Name { get; private set; }
    public bool IsNull
    {
        get { return false; }
    }

    public RealCustomer(string name)
    {
        Name = name;
    }
}

public class NullCustomer : ICustomer
{
    public string Name
    {
        get { return "Guest"; }
    }

    public bool IsNull
    {
        get { return true; }
    }
}

public class Greeter
{
    public void Greet(ICustomer customer)
    {
        Console.WriteLine("Hello, " + customer.Name);
    }
}
```

### 🥋 Training Task (+20 XP)
Write a `CustomerRepository` with `ICustomer FindByName(string name)` that searches a list of `RealCustomer` items and returns a `NullCustomer` if not found.

<details><summary>✅ Answer</summary>

```csharp
using System.Collections.Generic;

public class CustomerRepository
{
    private List<RealCustomer> _customers;

    public CustomerRepository()
    {
        _customers = new List<RealCustomer>
        {
            new RealCustomer("Alice"),
            new RealCustomer("Bob")
        };
    }

    public ICustomer FindByName(string name)
    {
        foreach (RealCustomer c in _customers)
        {
            if (c.Name == name)
            {
                return c;
            }
        }
        return new NullCustomer();
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Discount-Free Cart"

**Scenario:**
> A `ShoppingCart` can take an `IDiscountCode` (`decimal Apply(decimal total)`). If no discount code is provided, use a `NoDiscount` null object so `CheckOut()` has no `null` checks. Write unit tests for a percentage discount and no discount.

<details><summary>✅ Answer Key</summary>

```csharp
public interface IDiscountCode
{
    decimal Apply(decimal total);
}

public class PercentageDiscount : IDiscountCode
{
    private decimal _percent;

    public PercentageDiscount(decimal percent)
    {
        _percent = percent;
    }

    public decimal Apply(decimal total)
    {
        return total - (total * _percent / 100m);
    }
}

public class NoDiscount : IDiscountCode
{
    public decimal Apply(decimal total)
    {
        return total;
    }
}

public class ShoppingCart
{
    private IDiscountCode _discount;
    private decimal _total;

    public ShoppingCart(IDiscountCode discount = null)
    {
        if (discount == null)
        {
            _discount = new NoDiscount();
        }
        else
        {
            _discount = discount;
        }
    }

    public void AddItem(decimal price)
    {
        _total += price;
    }

    public decimal CheckOut()
    {
        return _discount.Apply(_total);
    }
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
        ShoppingCart cart = new ShoppingCart(new PercentageDiscount(10m));
        cart.AddItem(100m);

        decimal result = cart.CheckOut();

        Assert.Equal(90m, result);
    }

    [Fact]
    public void CheckOut_NoDiscountApplied_ReturnsFullTotal()
    {
        ShoppingCart cart = new ShoppingCart();
        cart.AddItem(50m);
        cart.AddItem(30m);

        decimal result = cart.CheckOut();

        Assert.Equal(80m, result);
    }
}
```
</details>

---

## ⚔️ Level 5 — Observer Pattern

### 🧠 Briefing

**Plain-language analogy:** Subscribers follow a channel. When a new video comes out, every active subscriber is notified automatically, and anyone can unsubscribe.

**Formal idea:** Define a **one-to-many dependency** so when one object changes state, all registered observers are notified automatically.

**Worked example:**
```csharp
using System;
using System.Collections.Generic;

public interface IObserver
{
    void Update(string eventData);
}

public class Subject
{
    private List<IObserver> _observers = new List<IObserver>();

    public void Subscribe(IObserver observer)
    {
        _observers.Add(observer);
    }

    public void Unsubscribe(IObserver observer)
    {
        _observers.Remove(observer);
    }

    protected void Notify(string eventData)
    {
        foreach (IObserver observer in _observers)
        {
            observer.Update(eventData);
        }
    }
}

public class YouTubeChannel : Subject
{
    public void UploadVideo(string title)
    {
        Notify("New video: " + title);
    }
}

public class EmailSubscriber : IObserver
{
    public void Update(string eventData)
    {
        Console.WriteLine("[Email] " + eventData);
    }
}

public class AppNotificationSubscriber : IObserver
{
    public void Update(string eventData)
    {
        Console.WriteLine("[App] " + eventData);
    }
}
```

### 🥋 Training Task (+20 XP)
Add an `SmsSubscriber` and show in `Main` that unsubscribing `EmailSubscriber` stops it from receiving updates.

<details><summary>✅ Answer</summary>

```csharp
using System;

public class SmsSubscriber : IObserver
{
    public void Update(string eventData)
    {
        Console.WriteLine("[SMS] " + eventData);
    }
}

public class ObserverDemoMain
{
    public static void Run()
    {
        YouTubeChannel channel = new YouTubeChannel();
        EmailSubscriber email = new EmailSubscriber();
        AppNotificationSubscriber app = new AppNotificationSubscriber();
        SmsSubscriber sms = new SmsSubscriber();

        channel.Subscribe(email);
        channel.Subscribe(app);
        channel.Subscribe(sms);

        channel.Unsubscribe(email);
        channel.UploadVideo("Unsubscribe test");
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Stock Ticker"

**Scenario:**
> A `Stock` holds a `Symbol` and `Price`. When `SetPrice(decimal newPrice)` is called, all subscribed `IInvestor` observers get notified with the symbol and new price. Write unit tests verifying subscribed investors are notified and unsubscribed investors are not.

<details><summary>✅ Answer Key</summary>

```csharp
using System.Collections.Generic;

public interface IInvestor
{
    void Notify(string symbol, decimal newPrice);
}

public class Stock
{
    private List<IInvestor> _investors = new List<IInvestor>();

    public string Symbol { get; private set; }
    public decimal Price { get; private set; }

    public Stock(string symbol, decimal initialPrice)
    {
        Symbol = symbol;
        Price = initialPrice;
    }

    public void Subscribe(IInvestor investor)
    {
        _investors.Add(investor);
    }

    public void Unsubscribe(IInvestor investor)
    {
        _investors.Remove(investor);
    }

    public void SetPrice(decimal newPrice)
    {
        Price = newPrice;
        foreach (IInvestor investor in _investors)
        {
            investor.Notify(Symbol, newPrice);
        }
    }
}

public class FakeInvestor : IInvestor
{
    public string LastSymbol { get; private set; }
    public decimal LastPrice { get; private set; }
    public int NotifyCallCount { get; private set; }

    public void Notify(string symbol, decimal newPrice)
    {
        LastSymbol = symbol;
        LastPrice = newPrice;
        NotifyCallCount += 1;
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
        Stock stock = new Stock("ACME", 100m);
        FakeInvestor investor1 = new FakeInvestor();
        FakeInvestor investor2 = new FakeInvestor();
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
        Stock stock = new Stock("ACME", 100m);
        FakeInvestor investor = new FakeInvestor();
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

**Plain-language analogy:** A folder can hold files and other folders. Calling `GetSize()` on either one returns its total size using the same interface.

**Formal idea:** Compose objects into **tree structures** so clients treat individual objects and groups of objects uniformly.

**Worked example:**
```csharp
using System;
using System.Collections.Generic;

public interface IFileSystemItem
{
    string Name { get; }
    long GetSize();
}

public class FileItem : IFileSystemItem
{
    public string Name { get; private set; }
    private long _size;

    public FileItem(string name, long size)
    {
        Name = name;
        _size = size;
    }

    public long GetSize()
    {
        return _size;
    }
}

public class FolderItem : IFileSystemItem
{
    public string Name { get; private set; }
    private List<IFileSystemItem> _children = new List<IFileSystemItem>();

    public FolderItem(string name)
    {
        Name = name;
    }

    public void Add(IFileSystemItem item)
    {
        _children.Add(item);
    }

    public long GetSize()
    {
        long total = 0;
        foreach (IFileSystemItem child in _children)
        {
            total += child.GetSize();
        }
        return total;
    }
}
```

### 🥋 Training Task (+20 XP)
Add a folder inside `subfolder` and check that `GetSize()` sums across all 3 levels.

<details><summary>✅ Answer</summary>

```csharp
using System;

public class CompositeDemoMain
{
    public static void Run()
    {
        FolderItem root = new FolderItem("root");
        root.Add(new FileItem("notes.txt", 10));

        FolderItem sub = new FolderItem("subfolder");
        sub.Add(new FileItem("photo.jpg", 500));

        FolderItem deepest = new FolderItem("deepest");
        deepest.Add(new FileItem("secret.txt", 25));

        sub.Add(deepest);
        root.Add(sub);

        Console.WriteLine(root.GetSize()); // 535
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Org Chart Salary Report"

**Scenario:**
> An org chart has `Employee`s and `Manager`s (who can have direct reports who are `Employee`s or `Manager`s). Every node has `Name` and `GetTotalSalary()` returning its own salary plus all nested reports' salaries. Write 3 unit tests covering a single employee, a manager with 2 direct reports, and nested managers.

<details><summary>✅ Answer Key</summary>

```csharp
using System.Collections.Generic;

public interface IOrgMember
{
    string Name { get; }
    decimal GetTotalSalary();
}

public class Employee : IOrgMember
{
    public string Name { get; private set; }
    private decimal _salary;

    public Employee(string name, decimal salary)
    {
        Name = name;
        _salary = salary;
    }

    public decimal GetTotalSalary()
    {
        return _salary;
    }
}

public class Manager : IOrgMember
{
    public string Name { get; private set; }
    private decimal _salary;
    private List<IOrgMember> _reports = new List<IOrgMember>();

    public Manager(string name, decimal salary)
    {
        Name = name;
        _salary = salary;
    }

    public void AddReport(IOrgMember member)
    {
        _reports.Add(member);
    }

    public decimal GetTotalSalary()
    {
        decimal total = _salary;
        foreach (IOrgMember report in _reports)
        {
            total += report.GetTotalSalary();
        }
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
        Employee employee = new Employee("Alice", 50000m);
        Assert.Equal(50000m, employee.GetTotalSalary());
    }

    [Fact]
    public void Manager_WithTwoReports_SumsCorrectly()
    {
        Manager manager = new Manager("Bob", 80000m);
        manager.AddReport(new Employee("Alice", 50000m));
        manager.AddReport(new Employee("Carol", 55000m));

        Assert.Equal(185000m, manager.GetTotalSalary());
    }

    [Fact]
    public void Manager_WithNestedManager_SumsAcrossAllLevels()
    {
        Manager topManager = new Manager("Dana", 100000m);
        Manager midManager = new Manager("Eve", 70000m);
        midManager.AddReport(new Employee("Frank", 40000m));
        topManager.AddReport(midManager);
        topManager.AddReport(new Employee("Grace", 45000m));

        Assert.Equal(255000m, topManager.GetTotalSalary());
    }
}
```
</details>

---

## ⚔️ Level 7 — Chain of Responsibility Pattern

### 🧠 Briefing

**Plain-language analogy:** A support ticket goes to tier 1 first; if they can't handle it, it moves to tier 2, and so on.

**Formal idea:** Pass a request along a chain of handlers until one handles it or the chain ends.

**Worked example:**
```csharp
using System;

public abstract class SupportHandler
{
    protected SupportHandler _next;

    public void SetNext(SupportHandler next)
    {
        _next = next;
    }

    public void Handle(string issue, int severity)
    {
        if (CanHandle(severity))
        {
            Console.WriteLine(GetType().Name + " resolved: " + issue);
        }
        else if (_next != null)
        {
            _next.Handle(issue, severity);
        }
        else
        {
            Console.WriteLine("No one could handle: " + issue);
        }
    }

    protected abstract bool CanHandle(int severity);
}

public class FirstLineSupport : SupportHandler
{
    protected override bool CanHandle(int severity)
    {
        return severity <= 1;
    }
}

public class SecondLineSupport : SupportHandler
{
    protected override bool CanHandle(int severity)
    {
        return severity <= 3;
    }
}

public class EngineeringSupport : SupportHandler
{
    protected override bool CanHandle(int severity)
    {
        return severity <= 5;
    }
}
```

### 🥋 Training Task (+20 XP)
Add `ExecutiveEscalation` handling any severity (`true`) and chain it after `EngineeringSupport`.

<details><summary>✅ Answer</summary>

```csharp
public class ExecutiveEscalation : SupportHandler
{
    protected override bool CanHandle(int severity)
    {
        return true;
    }
}
```
</details>

### 👑 Boss Fight (+80 XP) — "The Expense Approval Chain"

**Scenario:**
> Approve expenses by amount: `TeamLead` up to `1000`, `Director` up to `10000`, and `VP` above `10000`. Return who approved the request (`"TeamLead"`, `"Director"`, or `"VP"`) and write 3 unit tests.

<details><summary>✅ Answer Key</summary>

```csharp
public abstract class Approver
{
    protected Approver _next;

    public void SetNext(Approver next)
    {
        _next = next;
    }

    public string Approve(decimal amount)
    {
        if (CanApprove(amount))
        {
            return GetType().Name;
        }
        if (_next != null)
        {
            return _next.Approve(amount);
        }
        return "Unapproved";
    }

    protected abstract bool CanApprove(decimal amount);
}

public class TeamLead : Approver
{
    protected override bool CanApprove(decimal amount)
    {
        return amount <= 1000m;
    }
}

public class Director : Approver
{
    protected override bool CanApprove(decimal amount)
    {
        return amount <= 10000m;
    }
}

public class VP : Approver
{
    protected override bool CanApprove(decimal amount)
    {
        return true;
    }
}
```

**Unit tests:**
```csharp
using Xunit;

public class ApproverTests
{
    private Approver BuildChain()
    {
        TeamLead lead = new TeamLead();
        Director director = new Director();
        VP vp = new VP();

        lead.SetNext(director);
        director.SetNext(vp);
        return lead;
    }

    [Fact]
    public void SmallAmount_ApprovedByTeamLead()
    {
        Approver chain = BuildChain();
        string result = chain.Approve(500m);
        Assert.Equal("TeamLead", result);
    }

    [Fact]
    public void MidAmount_ApprovedByDirector()
    {
        Approver chain = BuildChain();
        string result = chain.Approve(5000m);
        Assert.Equal("Director", result);
    }

    [Fact]
    public void LargeAmount_ApprovedByVP()
    {
        Approver chain = BuildChain();
        string result = chain.Approve(50000m);
        Assert.Equal("VP", result);
    }
}
```
</details>

---

## 👑👑 FINAL BOSS (+200 XP) — "The Support Ticket Platform"

<details><summary>✅ Full Answer Key (Beginner C#)</summary>

```csharp
using System;
using System.Collections.Generic;

public class Ticket
{
    public string Description { get; private set; }
    public int Severity { get; private set; }

    public Ticket(string description, int severity)
    {
        Description = description;
        Severity = severity;
    }
}

public interface ITicketObserver
{
    void OnResolved(string resolver, string description);
}

public class TicketLogger : ITicketObserver
{
    public List<string> Log { get; private set; }

    public TicketLogger()
    {
        Log = new List<string>();
    }

    public void OnResolved(string resolver, string description)
    {
        Log.Add(resolver + " resolved: " + description);
    }
}

public class CustomerNotifier : ITicketObserver
{
    public int NotificationCount { get; private set; }

    public void OnResolved(string resolver, string description)
    {
        NotificationCount += 1;
    }
}

public abstract class TicketHandler
{
    protected TicketHandler Next;
    private List<ITicketObserver> _observers;

    protected TicketHandler()
    {
        Next = new NoHandler();
        _observers = new List<ITicketObserver>();
    }

    public void SetNext(TicketHandler next)
    {
        Next = next;
    }

    public void Subscribe(ITicketObserver observer)
    {
        _observers.Add(observer);
    }

    public virtual string Handle(Ticket ticket)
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
        foreach (ITicketObserver observer in _observers)
        {
            observer.OnResolved(resolver, description);
        }
    }

    protected abstract bool CanHandle(int severity);
}

public class JuniorAgent : TicketHandler
{
    protected override bool CanHandle(int severity)
    {
        return severity <= 1;
    }
}

public class SeniorAgent : TicketHandler
{
    protected override bool CanHandle(int severity)
    {
        return severity <= 2;
    }
}

public class Manager : TicketHandler
{
    protected override bool CanHandle(int severity)
    {
        return severity >= 3;
    }
}

public class NoHandler : TicketHandler
{
    protected override bool CanHandle(int severity)
    {
        return true;
    }

    public override string Handle(Ticket ticket)
    {
        Console.WriteLine("no handler available");
        return "NoHandler";
    }
}
```

**Unit tests:**
```csharp
using Xunit;

public class TicketHandlerTests
{
    private (TicketHandler chain, TicketLogger logger, CustomerNotifier notifier) BuildSystem()
    {
        JuniorAgent junior = new JuniorAgent();
        SeniorAgent senior = new SeniorAgent();
        Manager manager = new Manager();

        junior.SetNext(senior);
        senior.SetNext(manager);

        TicketLogger logger = new TicketLogger();
        CustomerNotifier notifier = new CustomerNotifier();

        TicketHandler[] handlers = new TicketHandler[] { junior, senior, manager };
        foreach (TicketHandler handler in handlers)
        {
            handler.Subscribe(logger);
            handler.Subscribe(notifier);
        }

        return (junior, logger, notifier);
    }

    [Fact]
    public void LowSeverityTicket_ResolvedByJuniorAgent()
    {
        var system = BuildSystem();
        string result = system.chain.Handle(new Ticket("Can't log in", 1));
        Assert.Equal("JuniorAgent", result);
    }

    [Fact]
    public void MediumSeverityTicket_ResolvedBySeniorAgent()
    {
        var system = BuildSystem();
        string result = system.chain.Handle(new Ticket("Payment failed", 2));
        Assert.Equal("SeniorAgent", result);
    }

    [Fact]
    public void HighSeverityTicket_ResolvedByManager()
    {
        var system = BuildSystem();
        string result = system.chain.Handle(new Ticket("Data breach", 3));
        Assert.Equal("Manager", result);
    }

    [Fact]
    public void ResolvedTicket_NotifiesAllObservers()
    {
        var system = BuildSystem();
        system.chain.Handle(new Ticket("Server down", 3));

        Assert.Single(system.logger.Log);
        Assert.Contains("Manager resolved: Server down", system.logger.Log[0]);
        Assert.Equal(1, system.notifier.NotificationCount);
    }
}
```
</details>

---

## 📘 Appendix A — SOLID Cheat Sheet

| Principle | One-sentence meaning | Example in this guide |
|---|---|---|
| **S** — Single Responsibility | A class should have one clear job | `BookSorter` only sorts books |
| **O** — Open/Closed | Open for extension, closed for modification | Adding `StudentDiscount` without changing `PriceCalculator` |
| **L** — Liskov Substitution | Subtypes work anywhere their base type/interface is expected | Any `IOrgMember` works inside `Manager.GetTotalSalary()` |
| **I** — Interface Segregation | Keep interfaces small and focused | `ISortStrategy` only defines `Sort(...)` |
| **D** — Dependency Inversion | Depend on interfaces/abstractions, not concrete classes | `PriceCalculator` takes `IDiscountStrategy` |

---

## 📘 Appendix B — Unit Testing Cheat Sheet (xUnit)

```csharp
using Xunit;

public class ExampleTests
{
    [Fact]
    public void MethodName_Scenario_ExpectedResult()
    {
        int actual = 2 + 2;
        Assert.Equal(4, actual);
    }

    [Theory]
    [InlineData(1, 2, 3)]
    [InlineData(5, 5, 10)]
    public void Add_TwoNumbers_ReturnsSum(int a, int b, int expected)
    {
        Assert.Equal(expected, a + b);
    }
}
```

---

## 📘 Appendix C — Self-Grading Rubric Checklist

- **Design Quality (50%):** Interfaces used instead of type-checking `if/else` chains; clear responsibilities; no unnecessary `null` checks.
- **Correctness (25%):** Verified with `dotnet run` and `dotnet test`; edge cases handled.
- **Code Quality (15%):** Clear names, consistent braces/indentation, no dead code.
- **Unit Tests (10%):** Clear test names (`Method_Scenario_Result`) and meaningful assertions.