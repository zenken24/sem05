# Design Patterns Cheatsheet (C#)

Exam: Lab on Wednesday, 25 November 2026. Topics: Strategy, Simple Factory, Template Method, Composite.

---

## 0. Decision Table: Which Pattern?

Ask the question in the middle column. The clue words on the right are what the exam is likely to use.

| Pattern | Ask yourself | Clue words in the problem |
|---|---|---|
| **Strategy** | Are there several ways to do the same job, chosen or changed at runtime? | "switch", "change while running", "interchangeable", "choose at checkout", "mode" |
| **Simple Factory** | Does one place need to choose which object to create from a type code or input? | "create based on type/extension/name", "unknown type", "returns an interface" |
| **Template Method** | Is the order of steps fixed while some steps vary by subclass? | "same steps in the same order", "always header, rows, footer", "each subclass only changes ..." |
| **Composite** | Do single items and groups of items need the same operation, including groups inside groups? | "nested", "contains other", "bags inside bags", "total of everything inside", "tree" |

**Golden rule:** Propose the smallest pattern that solves the problem. Do not add a pattern because it is possible. Each pattern needs a clear reason.

---

## 1. Strategy

### Intent
Define a family of interchangeable algorithms. Put each in its own class behind one interface. The caller can choose or change the algorithm while the program runs.

### Roles
| Role | Example | Job |
|---|---|---|
| Strategy interface | `IFeeStrategy` | The shared rule (`int GetFee()`) |
| Concrete strategies | `NormalFee`, `RainFee` | One algorithm each |
| Context | `CheckoutService` | Holds one strategy and calls it. Never checks its type. |

### Template
```csharp
using System;

// Strategy interface
interface IFeeStrategy
{
    int GetFee();
}

// Concrete strategies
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

// Context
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

### Refactoring steps (from messy `if` code)
1. Find the repeated `if (Mode == ...)` blocks.
2. Write one interface with the shared method.
3. Move each branch into its own class.
4. Store the interface in the context and call it.
5. Add `SetStrategy` only if the algorithm must change at runtime.
6. Test each strategy, plus an edge case (for example, empty input).

### Pitfalls
- Using `if (strategy is FeeRain)` inside the context. That defeats the pattern.
- Using Strategy when there is only one algorithm that never changes.
- Confusing it with Factory: Strategy chooses **how** to do the job. Factory chooses **which object** to create.

### Diagram
```
+-----------------+  has-a   +-----------------+
| CheckoutService |--------->| <<interface>>   |
+-----------------+          | IFeeStrategy    |
                             +-----------------+
                                ^           ^
                                : (implements) :
                            +---------+  +---------+
                            |NormalFee|  |RainFee  |
                            +---------+  +---------+
```

---

## 2. Simple Factory

### Intent
One method, usually `static`, takes a type code and returns an object through a shared interface. Clients never write `new` for the concrete classes.

### Roles
| Role | Example | Job |
|---|---|---|
| Product interface | `IVehicle` | What every product can do |
| Concrete products | `Bike`, `Van` | Each does its own job |
| Factory | `VehicleFactory` | Turns a type code into a product |
| Client | `BookingScreen` | Asks the factory, uses the interface |

### Template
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
        Console.WriteLine(v.Quote(6));          // 83
    }
}
```

### Refactoring steps
1. Search for repeated `new` decisions in several clients.
2. Move them into one `Create` method.
3. Return the **interface** type, never the concrete class.
4. Throw a clear exception for unknown input.
5. Make all clients call the factory.

### When a factory is optional
If the choice is made once in one place (for example, `new HtmlReport()` in `Main`), a factory only adds a class. Add a factory when **several** places decide the type from input.

### Pitfalls
- Returning `Bike` instead of `IVehicle`.
- Putting the calculation (`Quote`) inside the factory. The factory only creates.
- Calling Simple Factory "Factory Method". The course uses the simple static version.

### Diagram
```
+------------------+  creates  +------------------+
| VehicleFactory   - - - - - ->| <<interface>>    |
+------------------+           | IVehicle         |
| + Create(type)  |           +------------------+
+------------------+               ^         ^
                                  : implements :
                              +-------+   +-------+
                              | Bike  |   | Van   |
                              +-------+   +-------+
```

Dashed arrow from factory to product: **creates**.

---

## 3. Template Method

### Intent
A base class defines the fixed order of steps in one public method. Subclasses override only the steps that differ.

### Method types (the key to the pattern)
| Keyword | Meaning | Use for |
|---|---|---|
| plain method, `public void Run()` | Fixed, shared, cannot be changed | The template method itself |
| `protected abstract` | Every subclass **must** write it | The steps that vary |
| `protected virtual` | Subclass **may** change it, default exists | Optional steps (hooks) |
| `protected` plain | Shared by all subclasses, cannot be changed | Shared steps |

### Template
```csharp
using System;

abstract class CarWash
{
    // Fixed order. Not virtual, so subclasses cannot reorder it.
    public void Run()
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

    protected abstract void WashBody();        // every package must write this

    protected virtual void Finish()            // hook: optional change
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
        base.Finish();                         // reuse the default receipt line
    }
}

class Program
{
    static void Main()
    {
        CarWash basic = new BasicWash();
        basic.Run();

        CarWash premium = new PremiumWash();
        premium.Run();
    }
}
```

### Refactoring steps
1. Find two or more methods with the same step order.
2. Write the shared order in one method in a base class.
3. Make varying steps `abstract`. Make optional steps `virtual`.
4. Move shared code into `protected` plain methods.
5. Make the template method non-virtual.
6. Subclasses fill in only the differences.

### Pitfalls
- Making the template `virtual`. Then subclasses can reorder the steps.
- Forgetting `override` on a subclass method.
- Forgetting an `abstract` method in a subclass. The compiler will say it must be implemented.
- Copying a shared step into each subclass.

### Difference from Strategy
| | Strategy | Template Method |
|---|---|---|
| Varies | the whole algorithm | some steps of a fixed algorithm |
| Mechanism | composition (an object is passed in) | inheritance (a base class) |
| Question | "Which way should I do the job?" | "Which steps differ in this fixed process?" |

### Diagram
```
+----------------------+
| <<abstract>>         |
| CarWash              |
+----------------------+
| + Run()              |
| # Rinse()            |
| # Dry()              |
| # {abstract} WashBody()|
| # virtual Finish()   |
+----------------------+
          ^  is a kind of
     +----+-----+
     |          |
+-----------+ +-----------+
| BasicWash | |PremiumWash|
+-----------+ +-----------+
```

---

## 4. Composite

### Intent
Individual objects (leaves) and groups (composites) implement the same interface. Callers treat them the same way, and a group can contain other groups.

### Roles
| Role | Example | Job |
|---|---|---|
| Component interface | `IInventoryNode` | The shared operations |
| Leaf | `LootItem` | Has no children |
| Composite | `LootBag` | Holds children, and forwards each operation to them |

### Template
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
        LootBag bag = child as LootBag;
        if (bag != null && bag.Contains(this))
        {
            throw new InvalidOperationException("Circular nesting");
        }
        children.Add(child);
    }

    // Is 'target' this bag or inside it (at any depth)?
    private bool Contains(LootBag target)
    {
        if (this == target)
        {
            return true;
        }
        foreach (IInventoryNode c in children)
        {
            LootBag bag = c as LootBag;
            if (bag != null && bag.Contains(target))
            {
                return true;
            }
        }
        return false;
    }

    public int TotalWeight()
    {
        int total = 0;
        foreach (IInventoryNode c in children)
        {
            total += c.TotalWeight();
        }
        return total;
    }

    public void Print(int depth)
    {
        Console.WriteLine(new string(' ', depth * 2) + "+ " + name);
        foreach (IInventoryNode c in children)
        {
            c.Print(depth + 1);
        }
    }
}

class Program
{
    static void Main()
    {
        LootBag hero = new LootBag("Hero");
        hero.Add(new LootItem("Sword", 4));

        LootBag backpack = new LootBag("Backpack");
        backpack.Add(new LootItem("Potion", 1));
        hero.Add(backpack);

        hero.Print(0);
        Console.WriteLine("Weight: " + hero.TotalWeight());   // 5

        try
        {
            backpack.Add(hero);                               // would make a cycle
        }
        catch (InvalidOperationException e)
        {
            Console.WriteLine("Rejected: " + e.Message);
        }
    }
}
```

### Pitfalls
- A leaf should not have `Add`. Keep `Add` only in the composite, or give the leaf an error.
- Forgetting the cycle check. A bag containing itself makes recursion run forever.
- Writing `List<LootItem>` and `List<LootBag>` separately. Use one `List<IInventoryNode>`.
- Calling the pattern "a class that contains a list". It is a structure where **groups and items share one interface**.

### Diagram
```
     IInventoryNode
     + TotalWeight()
     + Print(depth)
        ^            ^
        :            |  contains 0..*
   +---------+    +----------+ -----> IInventoryNode
   | LootItem|    | LootBag  |
   | (leaf)  |    |(composite)|
   +---------+    +----------+
```

---

## 5. Comparing All Four Patterns

| | Strategy | Simple Factory | Template Method | Composite |
|---|---|---|---|---|
| Solves | several ways to do one job | which object to create | fixed steps, varying details | items and groups treated the same |
| Key structure | context **has** a strategy | factory **creates** products | subclass **is a** base | composite **contains** nodes |
| Key keyword | `SetStrategy` / interface | `static Create(type)` | `abstract`, `virtual`, `base` | `Add`, recursion over children |
| Typical sign | "change during run" | "from type name" | "same steps, different parts" | "nested", "tree", "bags in bags" |

### Combined problems
Some problems need two or more patterns. Map each requirement to its own pattern before you write code.
- Example: "Choose a parser from the file extension (Factory), and swap the calculation method at runtime (Strategy)."
- Example: "Fixed report steps (Template), and the choice of report format from user input (Factory)."

---

## 6. Good Coding Practices (required in the lab)

### Naming
- Use names from the problem: `RainFee`, `LootBag`, not `Strategy1` or `ClassA`.
- Interfaces start with `I`. Methods are PascalCase. Parameters and local variables are camelCase.
- Name booleans as questions: `isEmpty`, `canCarry`.

### Structure
- Each class has one job. Creation, calculation, and workflow are separate.
- Keep fields `private`. Expose behavior through methods.
- Keep methods short. If a method needs a comment to explain it, split it.
- No duplicated code. If two methods share a step, move it to a base class or helper.
- Don't add patterns "just in case". Use the smallest design that meets the requirement.

### Behavior
- Validate input at the entry point: null, empty, zero, negative, unknown type.
- Throw specific exceptions with a clear message: `ArgumentException`, `ArgumentNullException`, `InvalidOperationException`.
- Never write `if (x is SomeClass)` inside a context that should use an interface.
- Return the interface type from factories.

### Testing (show these in `Main`)
- One happy-path case per strategy, product, or step.
- One error case per factory (unknown type).
- Edge cases: empty collection, zero value, a cycle in a tree, a missing strategy.

### Code presentation
- Use consistent indentation (4 spaces).
- One statement per line.
- Put braces on their own lines.
- Remove unused `using` lines and unused variables.

---

## 7. Refactoring Workflow

### The 8-step ladder
1. **Characterize:** run the original code and record its output.
2. **Locate variation:** find `if` branches, duplicates, repeated `new`, or nested structure.
3. **Choose the smallest pattern:** write one sentence explaining why.
4. **Introduce an interface or abstract base** with domain names.
5. **Move one behavior at a time** and check the output after each move.
6. **Replace old branches** with delegation (calling the interface).
7. **Extend:** add one new algorithm, product, step, or nested node to prove the design works.
8. **Test errors:** unknown type, empty list, bad input, cycle.

### Two-and-a-half-hour lab plan
| Time | Task |
|---|---|
| First 10–15 min | Read the problem, underline what varies, name the roles, draw the diagram |
| Next 30–40 min | Write the interfaces and base classes, and get a tiny flow running |
| Next 55–65 min | Write the concrete classes, factories, nested groups |
| Next 20–25 min | Test normal cases, bad input, empty collections, output order |
| Last part | Clean names, remove duplicates, check for warnings, make sure the required files exist |

### Final check before submitting
> If a new requirement arrives tomorrow, which existing class would have to change?

Each answer should be **one class**, or the new class plus one factory case. If more classes must change, the design needs another look.

---

## 8. Quick Identification Table (for quiz)

| Problem sentence | Pattern | Roles to name |
|---|---|---|
| "Can switch between formulas during combat" | Strategy | `IAttackCalculation`, `CriticalHitCalculation`, `Battle` |
| "Create the right vehicle from the user's choice" | Simple Factory | `IVehicle`, `VehicleFactory.Create`, `Bike`, `Van` |
| "Always header, rows, footer, then save" | Template Method | `ReportBuilder.Build`, `BuildHeader`, `BuildRow`, `BuildFooter` |
| "Bags inside bags; total weight of everything" | Composite | `IInventoryNode`, `LootItem`, `LootBag` |
| "Pick a parser from the file extension" | Simple Factory | `ParserFactory.Create`, `IParser`, `JsonParser` |
| "Pricing rule can change while the order is edited" | Strategy | `IFeeStrategy`, `Checkout` (has-a) |

---

## 9. Diagram Legend (Informal Class Diagram)

| Line | Meaning | Sentence to say |
|---|---|---|
| Solid line, hollow triangle | Inheritance (is-a) | "`BasicWash` is a kind of `CarWash`" |
| Dashed line, hollow triangle | Implements | "`Bike` follows `IVehicle`" |
| Solid line with open arrow | Has-a (holds) | "`Checkout` holds an `IFeeStrategy`" |
| Dashed arrow | Creates | "`VehicleFactory` creates `Bike`" |
| Line with diamond at whole | Contains | "`LootBag` contains `IInventoryNode`" |

**Marks:** meaningful names, the correct interface or abstract class, one or two relevant methods, and correct arrow direction.
