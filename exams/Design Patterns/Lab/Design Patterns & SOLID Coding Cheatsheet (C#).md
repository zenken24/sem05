# Design Patterns & SOLID Cheatsheet (C#)

Use this when you have to write code for a problem. For each pattern you get: what it means in plain words, how to spot it, what to write first, and a C# template to copy. The code is C# because your lab uses it. The quiz used C++, but the shape of every pattern is the same.

## Step 1: Spot the pattern in 60 seconds

Read the problem and ask these questions from top to bottom. The first "yes" is your main pattern. Some problems need two patterns (see Combined Problems near the end).

| Ask yourself | Pattern | Clue words in the problem |
| --- | --- | --- |
| One thing changes and many other things must react by themselves? | **Observer** | notify, subscribe, alert, listeners, "plugged in later without changing" |
| Something might be missing, and I do not want `if (x == null)` everywhere? | **Null Object** | "if no X", default, do nothing, optional, dummy object |
| Do items and groups of items (even groups inside groups) get the same operation? | **Composite** | tree, nested, contains other, total of everything, folder/file |
| Does a request travel along a line of handlers until one handles it? | **Chain of Responsibility** | escalate, pass to next, tiers, levels, can stop early |
| Are the steps always the same order, with only some steps different? | **Template Method** | same steps, always header-rows-footer, each subclass only changes... |
| Are there several ways to do one job, and I may switch while running? | **Strategy** | switch, change while running, interchangeable, mode, choose at checkout |
| Must I create the right object from a name, code or user input? | **Simple Factory** | create based on type, from the extension, returns an interface |

**Golden rule:** use the smallest pattern that solves the problem. Never add a pattern "just in case".

## Spot the pattern in messy code

If the task is "refactor this code", look for these smells.

| What you see in the code | Pattern | First fix |
| --- | --- | --- |
| A long `if / else if / switch` that picks a calculation | Strategy | One interface, one class per branch |
| `if (type == "x") return new X();` repeated in many places | Simple Factory | Move all of it into one `Create` method |
| Two methods copy-pasted with the same steps, one line different | Template Method | Base class holds the steps, subclasses fill the different line |
| `if (thing != null)` repeated before every call | Null Object | Make a do-nothing class, never pass null |
| One class calls three other classes by name when it changes | Observer | Keep a list of listeners and loop over it |
| `if (x is Folder) ... else ...` and loops inside loops | Composite | One shared interface, recursion in the group |
| `if (can't handle) ask the next one` nested many levels | Chain of Responsibility | Each handler stores a `next` and passes on |

## Step 2: The routine for every coding problem

1. Read the story. Underline the **nouns** (they become classes) and the **verbs** (they become methods).
2. Ask: "What changes? What stays the same?" The part that changes goes behind an interface or an abstract class.
3. Pick the smallest pattern from the table above.
4. Write the interface or abstract base first. Only method names, no bodies.
5. Write ONE concrete class and a tiny `Main`. Run it.
6. Add the other classes one by one. Run after each one.
7. Test the bad cases: null, empty list, unknown type, zero, a loop inside a tree.
8. Final question: "If a new requirement comes tomorrow, which classes must I edit?" The best answer is none, you only add a new class. A factory may need one new line.

**Order of writing, always:** interface or base class, then one concrete class, then the class that uses it (the "context" or "subject"), then `Main`, then the rest.

## SOLID rules in easy language

SOLID is five habits that keep code easy to change. Design patterns are ready-made ways to follow these habits.

### S: Single Responsibility (one class, one job)

- **Detect it:** you describe the class with "and", like "it calculates the fee AND prints the receipt AND saves the file".
- **Fix it:** split it. One class calculates, one prints, one saves.
- **Patterns that help:** Strategy (calculation alone), Simple Factory (creation alone).

### O: Open/Closed (add new code, do not edit old code)

- **Detect it:** adding a new type means opening an old class and adding another `else if`.
- **Fix it:** put the behavior behind an interface. A new type becomes a new class. The old class is untouched.
- **Patterns that help:** Strategy, Simple Factory, Observer, Chain of Responsibility.

### L: Liskov Substitution (a child must work wherever its parent works)

- **Detect it:** a child class throws `NotImplementedException`, does the opposite of what the parent promises, or you write `if (x is Child)` to treat it differently.
- **Fix it:** if a child cannot do what the parent promises, do not inherit from it. Use a smaller interface. Example: a `LootItem` (leaf) should not have an `Add` method that throws. A Null Object must behave like a real one, only harmlessly.

### I: Interface Segregation (small interfaces)

- **Detect it:** a class is forced to write methods it does not need, so it leaves them empty or throws an error.
- **Fix it:** split one big interface into small ones. A class implements only what it really does.

### D: Dependency Inversion (depend on interfaces, not on concrete classes)

- **Detect it:** you see `new SomeConcreteClass()` inside the class that uses it, or fields typed as a concrete class.
- **Fix it:** type the field as an interface and pass the object in through the constructor.
- **Patterns that help:** Strategy, Observer, Null Object.

```csharp
// Breaks D: Checkout is stuck with RainFee forever
class Checkout
{
    private RainFee fee = new RainFee();
}

// Follows D: Checkout accepts any fee strategy
class Checkout
{
    private IFeeStrategy fee;

    public Checkout(IFeeStrategy fee)
    {
        this.fee = fee;
    }
}
```

**Quick link:** O says "add, do not edit". D says "talk to the interface". Together they are why almost every pattern below has an interface at the top.

## Pattern 1: Strategy

**In plain words:** one job, many ways to do it. Each way gets its own small class, and the main class just says "do the job" without caring which way it is.

**How to detect it**

- The story says the way of calculating can be chosen or changed while the program runs.
- You would otherwise write `if (mode == "rain") ... else if (mode == "normal") ...`.
- Words: switch, change at runtime, interchangeable, mode, pricing rule, formula.

**How to structure it (write in this order)**

1. Interface with ONE method for the job, like `int GetFee()`.
2. One class per way (`NormalFee`, `RainFee`), each implementing the interface.
3. The context class (`CheckoutService`) with a private field of the interface type.
4. Constructor takes a strategy. Add `SetStrategy(...)` only if it must change while running.
5. The context's method just calls `strategy.GetFee()`. It never checks which strategy it holds.

```csharp
using System;

interface IFeeStrategy
{
    int GetFee();
}

class NormalFee : IFeeStrategy
{
    public int GetFee()
    {
        return 50;
    }
}

class RainFee : IFeeStrategy
{
    public int GetFee()
    {
        return 80;
    }
}

class CheckoutService
{
    private IFeeStrategy strategy;

    public CheckoutService(IFeeStrategy strategy)
    {
        SetStrategy(strategy);
    }

    public void SetStrategy(IFeeStrategy strategy)
    {
        if (strategy == null)
        {
            throw new ArgumentNullException("strategy");
        }
        this.strategy = strategy;
    }

    public int CalculateFee()
    {
        return strategy.GetFee();
    }
}

class Program
{
    static void Main()
    {
        CheckoutService checkout = new CheckoutService(new NormalFee());
        Console.WriteLine(checkout.CalculateFee());   // 50
        checkout.SetStrategy(new RainFee());
        Console.WriteLine(checkout.CalculateFee());   // 80
    }
}
```

**Mistakes to avoid**

- Writing `if (strategy is RainFee)` inside the context. That kills the pattern.
- Using Strategy when there is only one way that never changes.
- Mixing it up with Factory. Strategy chooses **how** to do the job. Factory chooses **which object** to create.

## Pattern 2: Simple Factory

**In plain words:** one method that looks at a name or code and hands you the right object. Everyone else stops writing `new` for the concrete classes.

**How to detect it**

- The story says "create the right X from the user's choice, the file extension, or a type name".
- Several places in the code would otherwise each decide `new Bike()` or `new Van()`.
- The caller should only know the interface, not the concrete class.

**How to structure it**

1. Product interface (`IVehicle`) with the shared methods.
2. Concrete products (`Bike`, `Van`).
3. A `static class VehicleFactory` with `public static IVehicle Create(string type)`.
4. Inside `Create`: one `if` per type, then `throw new ArgumentException(...)` for an unknown type.
5. The return type is the **interface**, never `Bike`.
6. Clients call `VehicleFactory.Create(...)` and use the interface.

```csharp
using System;

interface IVehicle
{
    int Quote(int km);
}

class Bike : IVehicle
{
    public int Quote(int km)
    {
        return 35 + 8 * km;
    }
}

class Van : IVehicle
{
    public int Quote(int km)
    {
        return 100 + 12 * km;
    }
}

static class VehicleFactory
{
    public static IVehicle Create(string type)
    {
        if (type == "bike")
        {
            return new Bike();
        }
        if (type == "van")
        {
            return new Van();
        }
        throw new ArgumentException("Unknown vehicle: " + type);
    }
}

class Program
{
    static void Main()
    {
        IVehicle v = VehicleFactory.Create("bike");
        Console.WriteLine(v.Quote(6));   // 83
    }
}
```

**Mistakes to avoid**

- Returning `Bike` instead of `IVehicle`.
- Putting calculations inside the factory. The factory only creates.
- Adding a factory when the choice is made once in one place. One `new HtmlReport()` in `Main` needs no factory.

## Pattern 3: Template Method

**In plain words:** the base class owns the recipe (the order of steps). Subclasses only change the ingredients (some steps).

**How to detect it**

- The story says "always the same steps in the same order, but one or two steps differ".
- You see two methods that are almost copy-paste of each other.
- Words: always header, rows, footer; every package does rinse, wash, dry, finish.

**How to structure it**

1. Make an `abstract class` for the process.
2. Write ONE plain public method (the template, like `Run()`) that calls the steps in order. Do **not** make it `virtual`, so nobody can reorder the steps.
3. Steps that every subclass must write: `protected abstract`.
4. Steps with a sensible default that a subclass may change: `protected virtual` (a hook).
5. Steps that are the same for everyone: plain `protected` methods in the base class.
6. Subclasses use `override` and write only the different steps.

| Keyword | Meaning | Use for |
| --- | --- | --- |
| plain `public` method | fixed, cannot be changed | the template method itself |
| `protected abstract` | subclass **must** write it | steps that always differ |
| `protected virtual` | subclass **may** change it | optional steps (hooks) |
| `protected` plain | shared, cannot be changed | steps that are the same for all |

```csharp
using System;

abstract class CarWash
{
    public void Run()   // fixed order
    {
        Rinse();
        WashBody();
        Dry();
        Finish();
    }

    protected void Rinse()
    {
        Console.WriteLine("Rinsing car");
    }

    protected void Dry()
    {
        Console.WriteLine("Drying car");
    }

    protected abstract void WashBody();   // must write

    protected virtual void Finish()       // may change
    {
        Console.WriteLine("Printing receipt");
    }
}

class BasicWash : CarWash
{
    protected override void WashBody()
    {
        Console.WriteLine("Washing body with soap");
    }
}

class PremiumWash : CarWash
{
    protected override void WashBody()
    {
        Console.WriteLine("Washing body with foam wax");
    }

    protected override void Finish()
    {
        Console.WriteLine("Applying shine polish");
        base.Finish();   // reuse the default receipt
    }
}
```

**Mistakes to avoid**

- Making the template method `virtual`.
- Forgetting `override` in the subclass.
- Copying a shared step into every subclass instead of keeping it in the base.
- Mixing it up with Strategy. Strategy swaps the **whole** algorithm by passing an object in. Template Method keeps the algorithm and changes **some steps** by inheritance.

## Pattern 4: Composite

**In plain words:** a folder can hold files and other folders, yet "get size" works the same on both. Single things (leaves) and groups (composites) share one interface, so you never ask "which one is it?".

**How to detect it**

- Words: tree, hierarchy, nested, contains other of its own kind, org chart, squad with smaller squads, playlist inside playlist, folder and file.
- One call (total weight, total salary, move, print) must work on a single item or on a whole group, however deep.

**How to structure it**

1. Interface for the shared operations (`IInventoryNode` with `TotalWeight()` and `Print(int depth)`).
2. Leaf class (`LootItem`): holds its own data and returns it directly.
3. Composite class (`LootBag`): holds `List<IInventoryNode> children`. The list is typed as the **interface**, so it can hold leaves and other bags together.
4. Composite has `Add(...)`. Leaf does not.
5. Composite's operation loops over the children, calls the same method on each, and combines the answers (this is the recursion).
6. In `Add`, reject null and reject adding the bag to itself.

```csharp
using System;
using System.Collections.Generic;

interface IInventoryNode
{
    int TotalWeight();
    void Print(int depth);
}

class LootItem : IInventoryNode
{
    private string name;
    private int weight;

    public LootItem(string name, int weight)
    {
        this.name = name;
        this.weight = weight;
    }

    public int TotalWeight()
    {
        return weight;
    }

    public void Print(int depth)
    {
        Console.WriteLine(new string(' ', depth * 2) + "- " + name);
    }
}

class LootBag : IInventoryNode
{
    private string name;
    private List<IInventoryNode> children = new List<IInventoryNode>();

    public LootBag(string name)
    {
        this.name = name;
    }

    public void Add(IInventoryNode child)
    {
        if (child == null)
        {
            throw new ArgumentNullException("child");
        }
        if (child == this)
        {
            throw new InvalidOperationException("A bag cannot contain itself");
        }
        children.Add(child);
    }

    public int TotalWeight()
    {
        int total = 0;
        foreach (IInventoryNode c in children)
        {
            total += c.TotalWeight();   // works for item or bag
        }
        return total;
    }

    public void Print(int depth)
    {
        Console.WriteLine(new string(' ', depth * 2) + "+ " + name);
        foreach (IInventoryNode c in children)
        {
            c.Print(depth + 1);   // recursion
        }
    }
}
```

**Mistakes to avoid**

- Typing the list as `List<LootBag>` or two separate lists. Use one `List<IInventoryNode>`.
- Forgetting the "bag inside itself" check. Real exams also test a longer loop (A inside B inside A), because the recursion then never ends.
- Giving the leaf an `Add` method that does nothing or throws. Keep `Add` only on the composite.
- Thinking Composite is "a class with a list". It means **items and groups share one interface**.

## Pattern 5: Observer

**In plain words:** like YouTube subscriptions. A channel (the **subject**) does not call each fan. It keeps a list of subscribers (the **observers**), and when something changes it loops through the list and tells each one. Each observer reacts in its own way.

**How to detect it**

- Words: notify, subscribe, follow, broadcast, alert, listeners, "update everyone".
- One thing changes (a price, a sensor, an order status), and several unrelated things must react.
- The story says new listeners can be added later without changing the subject's code.

**How to structure it**

1. Observer interface with one method, usually `Update(...)`. Its parameter is the data that changed.
2. Subject class with `List<Observer>` and three methods: `Attach`, `Detach`, `Notify`.
3. `Notify` loops over the list and calls `Update` with the **same type of value** the observer expects.
4. The subject's state-changing method (`SetTemperature`) changes the state, then calls `Notify`.
5. Concrete observers each write their own `Update`.
6. In `Main`: create the subject, create observers, `Attach`, change state, check the output, `Detach`, change state again.

If the problem asks for an abstract `Subject` class, move the list and `Attach`, `Detach`, `Notify` into the abstract base. The concrete subject then only changes state and calls `Notify`.

```csharp
using System;
using System.Collections.Generic;

interface ITemperatureObserver
{
    void Update(int temperature);
}

class WeatherStation
{
    private List<ITemperatureObserver> observers = new List<ITemperatureObserver>();

    public void Attach(ITemperatureObserver observer)
    {
        if (observer == null)
        {
            throw new ArgumentNullException("observer");
        }
        observers.Add(observer);
    }

    public void Detach(ITemperatureObserver observer)
    {
        observers.Remove(observer);
    }

    private void Notify(int temperature)
    {
        foreach (ITemperatureObserver o in observers)
        {
            o.Update(temperature);
        }
    }

    public void SetTemperature(int t)
    {
        Console.WriteLine("[Station] Temperature is now " + t);
        Notify(t);
    }
}

class PhoneDisplay : ITemperatureObserver
{
    public void Update(int temperature)
    {
        Console.WriteLine("  [Phone] Showing " + temperature + " C");
    }
}

class EmailAlert : ITemperatureObserver
{
    public void Update(int temperature)
    {
        if (temperature > 35)
        {
            Console.WriteLine("  [Email] Heat alert! " + temperature + " C");
        }
    }
}

class Program
{
    static void Main()
    {
        WeatherStation station = new WeatherStation();
        station.Attach(new PhoneDisplay());
        station.Attach(new EmailAlert());
        station.SetTemperature(20);   // phone only
        station.SetTemperature(40);   // phone and email
    }
}
```

**Mistakes to avoid**

- The subject calls observers by their class names (`phone.Show()`, `email.Send()`). It must only know the interface.
- `Notify` passes one kind of value but `Update` expects another.
- Forgetting `Detach`.
- Forgetting that the subject starts with an empty list. Test with zero observers too.

## Pattern 6: Null Object

**In plain words:** instead of using `null` for "nothing", give a real object that does nothing. The rest of the code never checks for null.

**How to detect it**

- Words: "if no X exists", default behavior, optional, missing, dummy, "does nothing", "0% off", "unarmed".
- The story says to avoid `if (x != null)` before every call.
- A guest user has no discount plan. A character holds no weapon. Logging is turned off.

**How to structure it**

1. Interface or abstract class (`ILogger` with `Log(string)`).
2. The real class (`ConsoleLogger`).
3. The null class (`NullLogger`). It sits **next to** the real class (sibling), both implement the interface. Its method body is empty, or returns a neutral value (price unchanged, small punch damage).
4. Anywhere the object might be missing, give the **null class** instead of `null`.
5. The client holds the interface type and calls it directly. No `if`.

```csharp
using System;

interface ILogger
{
    void Log(string message);
}

class ConsoleLogger : ILogger
{
    public void Log(string message)
    {
        Console.WriteLine("[LOG] " + message);
    }
}

class NullLogger : ILogger
{
    public void Log(string message)
    {
        // does nothing on purpose
    }
}

class Application
{
    private ILogger logger;

    public Application(ILogger logger)
    {
        this.logger = logger;   // pass new NullLogger(), never null
    }

    public void Run()
    {
        Console.WriteLine("App running");
        logger.Log("Something happened");   // no null check needed
    }
}

class Program
{
    static void Main()
    {
        new Application(new ConsoleLogger()).Run();   // logging ON
        new Application(new NullLogger()).Run();      // logging OFF, no crash
    }
}
```

**Same shape in other stories**

- `DiscountPlan` with `PercentOffPlan` and `NoDiscountPlan` (returns the price unchanged).
- `Weapon` with `Sword` and `UnarmedFists` (small fixed damage, still no null check).
- `PrintJob` with `DocumentPrintJob` and `BlankTestJob` (`Render` does nothing).

**Mistakes to avoid**

- Making `NullLogger` inherit from `ConsoleLogger`. They are siblings.
- Still writing `if (logger != null)` in the client.
- Passing `null` somewhere by accident. A safe habit: in the constructor, `this.logger = logger ?? new NullLogger();`.

## Pattern 7: Chain of Responsibility

**In plain words:** like tech support levels. You send the request once. Each handler tries it, and if it cannot handle it, passes it to the next handler. The sender does not know who handles it.

**How to detect it**

- Words: escalate, "if it cannot handle it, pass to the next", tiers, levels of approval, bubbles up, stages that can stop the process.
- A fixed order of checkers or handlers, and the first capable one (or each one in turn) deals with the request.

**How to structure it**

1. Abstract `Handler` class with a private field `next` (same type as itself) and a `SetNext(...)` method.
2. A public `Process(request)` method in the base: if I can handle it, handle it; else if `next` exists, pass it on; else report "nobody could handle it".
3. Concrete handlers only say **what they can handle** (`CanHandle`) and **how** (`Handle`).
4. In `Main`, build the chain with `SetNext`, then send every request to the **first** handler only.
5. Test: handled by the first, handled by the middle, handled by the last, handled by nobody.

```csharp
using System;

abstract class Approver
{
    private Approver next;

    public Approver SetNext(Approver next)
    {
        this.next = next;
        return next;   // lets you chain: a.SetNext(b).SetNext(c)
    }

    public void Process(int amount)
    {
        if (CanHandle(amount))
        {
            Handle(amount);
        }
        else if (next != null)
        {
            Console.WriteLine("  passing up...");
            next.Process(amount);
        }
        else
        {
            Console.WriteLine("No one could approve " + amount);
        }
    }

    protected abstract bool CanHandle(int amount);
    protected abstract void Handle(int amount);
}

class Manager : Approver
{
    protected override bool CanHandle(int amount)
    {
        return amount <= 1000;
    }

    protected override void Handle(int amount)
    {
        Console.WriteLine("Manager approved " + amount);
    }
}

class Director : Approver
{
    protected override bool CanHandle(int amount)
    {
        return amount <= 5000;
    }

    protected override void Handle(int amount)
    {
        Console.WriteLine("Director approved " + amount);
    }
}

class Program
{
    static void Main()
    {
        Manager manager = new Manager();
        manager.SetNext(new Director());

        manager.Process(500);      // Manager
        manager.Process(3000);     // passes to Director
        manager.Process(50000);    // nobody
    }
}
```

**Variant: each handler takes a part, then passes the rest.** Use this for "shield, then armor, then health" damage, or ATM bills ($100, then $50, then $20, then $10). The handler always does its part, then forwards what is left. It stops early only if nothing is left.

```csharp
// inside one handler, for example a $50 dispenser
public override void Process(int amount)
{
    int bills = amount / 50;
    int remainder = amount % 50;
    Console.WriteLine(bills + " x $50");
    if (remainder > 0 && next != null)
    {
        next.Process(remainder);
    }
}
```

In this variant `next` must be `protected` in the base class so subclasses can use it.

**Mistakes to avoid**

- Forgetting `SetNext`, or building the chain in the wrong order.
- Forgetting the "no next handler" case (a crash on `null`).
- The client calling handlers one by one. It must call only the first.
- Writing the same "pass to next" code in every subclass. Keep it once in the base class.

## Combined problems

Some stories hide two patterns. Match each sentence of the story to its own pattern before you write code.

| Story sentence | Pattern |
| --- | --- |
| "Zones contain sub-zones and sensors" | Composite |
| "When any sensor triggers, the siren, app and dispatcher must all be told" | Observer |
| "Stages run in order and any stage can stop the pipeline" | Chain of Responsibility |
| "An empty bot commit passes through every stage doing nothing" | Null Object |
| "Pick the parser from the file extension" | Simple Factory |
| "Swap the calculation while the order is being edited" | Strategy |
| "Fixed report steps, but the format comes from user input" | Template Method + Simple Factory |

How to code a combo: build each pattern on its own first, run it, then connect them. For Composite + Observer, the group class holds `List<IInventoryNode>` for the tree and a second `List<IListener>` for the observers.

## Practice: name the pattern

Read only the story column and guess. Then check the answer.

| Story (short) | Pattern | Main classes to write |
| --- | --- | --- |
| Users follow a topic, and each sees new articles at once | Observer | `Topic` (subject), `IUser` (observer), `Follow`, `Unfollow`, `Publish` |
| A guest customer has no discount, treat it as 0% off | Null Object | `IDiscountPlan`, `PercentOffPlan`, `NoDiscountPlan` |
| A character may hold nothing, so give "unarmed" fists | Null Object | `IWeapon`, `Sword`, `UnarmedFists` |
| A playlist holds songs and other playlists, total duration | Composite | `IPlaylistItem`, `Song`, `Playlist` |
| Tickets go from Tier 1 to Tier 2 to legal | Chain of Responsibility | `TicketHandler`, `Tier1`, `Tier2`, `Tier3` |
| ATM gives the fewest bills using 100, 50, 20, 10 | Chain of Responsibility | `Dispenser100`, `Dispenser50`, ... each forwards the remainder |
| A click on a button bubbles to the panel, then the window | Chain of Responsibility | `ClickHandler`, `Button`, `Panel`, `Window` |
| Order becomes "Shipped", so warehouse, email and analytics react | Observer | `Order`, `IOrderListener`, three listeners |
| Registration checks: enrolled, then credits, then prerequisite | Chain of Responsibility | `RegistrationChecker`, three checkers |
| A blank test page is a valid print job that renders nothing | Null Object | `PrintJob`, `DocumentPrintJob`, `BlankTestJob` |
| Damage goes through shield, armor, then health | Chain of Responsibility | `DamageHandler`, `ShieldHandler`, `ArmorHandler`, `HealthHandler` |
| Security zones with sensors, and many services told on trigger | Composite + Observer | `SecurityNode`, `Sensor`, `SecurityZone`, `IMonitoringService` |
| Build stages that can stop, plus an empty bot commit | Chain + Null Object | `PipelineStage`, `Commit`, `CodeCommit`, `NoOpBotCommit` |

## Good coding habits (marks are lost without these)

- **Names:** use names from the story (`RainFee`, `LootBag`), not `ClassA`. Interfaces start with `I`. Methods use PascalCase. Variables and parameters use camelCase. Name booleans like questions: `isEmpty`, `canHandle`.
- **Structure:** one class, one job. Fields are `private`. Methods stay short. No copy-pasted code.
- **Check input early:** null, empty, zero, negative, unknown type. Throw a clear exception: `ArgumentException`, `ArgumentNullException`, `InvalidOperationException`.
- **Never** write `if (x is SomeClass)` inside a class that should only use the interface.
- **Test in `Main`:** one normal case per class, one error case per factory, and the edge cases (empty list, zero, a loop in a tree, a missing strategy, zero observers).
- **Presentation:** 4-space indentation, one statement per line, braces on their own lines, delete unused `using` lines and variables.

**If you get stuck:** go back to the first table, find the clue words in the story, and write the interface first. The rest follows from it.

# BASICS
### Step 1 — Install the tools

1. Install **VS Code** (you likely have it already).
2. Install the **.NET SDK** (version 8 or later) from `dotnet.microsoft.com`. Verify it worked:
    
    ```bash
    dotnet --version
    ```
    
    You should see something like `8.0.xxx`.
3. In VS Code, install the extension **"C# Dev Kit"** (search Extensions panel, `Ctrl+Shift+X`).

### Step 2 — Create a console project

Open a terminal in an empty folder and run:

```bash
dotnet new console -n DojoApp
cd DojoApp
dotnet run
```

You should see `Hello, World!` printed. This `DojoApp` folder is where you'll write pattern code for each level — feel free to just edit `Program.cs` and `dotnet run` repeatedly as you go through levels, or make a new file per class (C# doesn't require one class per file, but it's cleaner).

### Step 3 — Create a unit test project

Design patterns exams almost always want **xUnit** (the most common .NET test framework). From the folder that _contains_ `DojoApp` (one level up), run:

```bash
dotnet new xunit -n DojoApp.Tests
cd DojoApp.Tests
dotnet add reference ../DojoApp/DojoApp.csproj
```

This makes `DojoApp.Tests` a project that can "see" the classes in `DojoApp` and test them.

### Step 4 — Write and run your first test

In `DojoApp.Tests`, open the auto-generated `UnitTest1.cs` and replace it with:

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

You should see `Passed! - Failed: 0, Passed: 1`.

dotnet clean
dotnet build
dotnet run

### Clean and run

Make sure you're inside the main `DojoApp` folder (not `DojoApp.Tests`).

Run these commands one by one:

```
dotnet clean
```

```
rm -rf DojoApp.Tests/bin DojoApp.Tests/obj
```

```
dotnet run
```

### Strategy Pattern — "The Sorting Service"

**Scenario (this is how exam questions are phrased — read it like a client brief):**

> A library system needs to sort a list of `Book` objects (each with a `Title` and a `Year`). Sometimes the librarian wants them sorted by title alphabetically, sometimes by year (oldest first). The system should support adding new sort orders later (e.g. "by popularity") **without changing the class that does the sorting**. Write a `BookSorter` class with a method `List<Book> Sort(List<Book> books)` that sorts according to a pluggable rule. Write at least 2 unit tests: one checking sort-by-title, one checking sort-by-year.

code 
```csharp 
using Microsoft.VisualBasic;

  

class Book

{

public string Title { get; set; }

public int Year { get; set; }

public Book(string Title, int Year)

{

this.Title = Title;

this.Year = Year;

}

}

  

interface ISortBooks

{

public List<Book> SortBooks(List<Book> books);

}

  

class SortByTitle : ISortBooks

{

public List<Book> SortBooks(List<Book> books)

{

return books.OrderBy(books => books.Title).ToList();

}

}

  

class SortByYear : ISortBooks

{

public List<Book> SortBooks(List<Book> books)

{

return books.OrderBy(books => books.Year).ToList();

}

}

class BookSorter

{

private ISortBooks sb;

public BookSorter(ISortBooks sortbooks)

{

sb = sortbooks;

}

public List<Book> SortBooks(List<Book> books)

{

return sb.SortBooks(books);

}

}

  

class Program

{

static void Main(string[] args)

{

var books = new List<Book>

{

new Book("Python", 2020),

new Book("Algorithms", 2015),

new Book("Java", 2018)

};

  

BookSorter sorter = new BookSorter(new SortByTitle());

  

var result = sorter.SortBooks(books);

  

foreach (var book in result)

{

Console.WriteLine($"{book.Title} - {book.Year}");

}

}

}
```

```csharp
using Xunit;

  

public class BookSorterTests

{

[Fact]

public void SortByTitle_ShouldSortAlphabetically()

{

var books = new List<Book>

{

new Book("Python", 2020),

new Book("Algorithms", 2015),

new Book("Java", 2018)

};

  

var sorter = new BookSorter(new SortByTitle());

  

var result = sorter.Sort(books);

  

Assert.Equal("Algorithms", result[0].Title);

Assert.Equal("Java", result[1].Title);

Assert.Equal("Python", result[2].Title);

}

  

[Fact]

public void SortByYear_ShouldSortOldestFirst()

{

var books = new List<Book>

{

new Book("Python", 2020),

new Book("Algorithms", 2015),

new Book("Java", 2018)

};

  

var sorter = new BookSorter(new SortByYear());

  

var result = sorter.SortBooks(books);

  

Assert.Equal(2015, result[0].Year);

Assert.Equal(2018, result[1].Year);

Assert.Equal(2020, result[2].Year);

}

}
```

### Template Pattern — "The Report Pipeline"

**Scenario:**

> A company generates reports in different formats (`CSV` and `JSON`) but the overall process is always: (1) fetch raw data (assume it returns a fixed `List<string>` of fake rows for simplicity), (2) format the data into the target format, (3) add a footer line `"-- end of report --"`, (4) print the whole thing. The fetch and footer steps are identical for every format; only formatting differs. Design this with Template Method. Write 2 unit tests verifying each format produces the expected formatted output (you can have the format step return a string instead of printing, to make it testable).

1. `ReportGenerator.cs` — Abstract parent class.
2. `CsvReport.cs` — CSV implementation.
3. `JsonReport.cs` — JSON implementation.
4. `ReportTests.cs` — Two xUnit unit tests.

Just make sure your test project has the xUnit package installed.

One small improvement: add this to `ReportTests.cs` if `Environment.NewLine` isn't recognized:

```
using System;
```

And for JSON, add:

```
using System.Text.Json;
```

The solution uses standard C# features: **abstract classes, inheritance, method overriding, LINQ, and xUnit.**