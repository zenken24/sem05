# C# Beginner Guide for the Design Patterns Lab

This guide covers only the C# you need for the lab. Each section has a short explanation, a small example, and common mistakes.

---

## 1. Setup and Commands

| Command | What it does |
|---|---|
| `dotnet --version` | Shows the installed .NET SDK version |
| `dotnet new console -o MyApp` | Creates a new console project in a folder called `MyApp` |
| `cd MyApp` | Moves into the project folder |
| `dotnet build` | Compiles the project and reports errors, without running it |
| `dotnet run` | Compiles and runs the project |
| `dotnet clean` | Deletes compiled output (use it if the build behaves strangely) |

A new project has a `Program.cs` file. This is where you write code.

### Reading compiler errors

```
Program.cs(12,5): error CS1002: ; expected
```

- `Program.cs(12,5)` is the file, line 12, column 5.
- `CS1002` is the error code. Search for it if you're stuck.
- The message tells you what is wrong. Fix the first error first. One error often causes others below it.

---

## 2. Program Basics

```csharp
using System;                       // lets you write Console instead of System.Console

class Program                       // a class is a container for code
{
    static void Main()              // the program starts here
    {
        Console.WriteLine("Hello");  // prints text and moves to a new line
        Console.Write("No newline"); // prints text, stays on the same line
        string name = Console.ReadLine(); // reads a line typed by the user
    }
}
```

**Rules:**
- Every statement ends with `;`.
- Code blocks use `{` and `}`. Every `{` needs a matching `}`.
- C# is **case-sensitive**: `Console` and `console` are different.

---

## 3. Variables and Types

```csharp
int count = 5;                  // whole number
double average = 3.5;           // decimal number, less precise
decimal price = 99.99m;         // money: note the m suffix
bool isStudent = true;          // true or false
char grade = 'A';               // single character, single quotes
string title = "Pen";           // text, double quotes
var total = 10;                 // compiler works out the type (int here)
const double TaxRate = 0.15;    // a value that never changes
```

**Naming rules:**

| Thing | Style | Example |
|---|---|---|
| Class, method, property | PascalCase | `CheckoutService`, `CalculateFee()` |
| Local variable, parameter | camelCase | `totalPrice`, `customerName` |
| Private field | `_camelCase` or `camelCase` | `_strategy` |
| Interface | `I` + PascalCase | `IFeeStrategy` |
| Constant | PascalCase | `TaxRate` |

**Common mistake:** `int x = 3.5;` fails. A `double` cannot go into an `int` without a cast: `int x = (int)3.5;` (which gives 3).

---

## 4. Operators

```csharp
int a = 10, b = 3;

Console.WriteLine(a + b);   // 13
Console.WriteLine(a - b);   // 7
Console.WriteLine(a * b);   // 30
Console.WriteLine(a / b);   // 3   (int division drops the decimal part)
Console.WriteLine(a % b);   // 1   (remainder)

a++;                        // add 1 to a (a is now 11)

Console.WriteLine(a == b);  // false  (equal?)
Console.WriteLine(a != b);  // true   (not equal?)
Console.WriteLine(a > b && b > 0);  // true  (AND)
Console.WriteLine(a < 0 || b > 0);  // true  (OR)
Console.WriteLine(!(a > b));        // false (NOT)

string full = "Hello " + "World";        // concatenation
string msg = $"Total is {a + b}";        // interpolation: {} holds a value
```

**Common mistake:** `=` assigns a value, `==` compares. `if (x = 5)` is an error. Use `if (x == 5)`.

---

## 5. Decisions

```csharp
int score = 75;

if (score >= 80)
{
    Console.WriteLine("A");
}
else if (score >= 60)
{
    Console.WriteLine("B");
}
else
{
    Console.WriteLine("C");
}
```

`switch` is useful when you compare one value against many fixed options:

```csharp
string mode = "rain";

switch (mode)
{
    case "normal":
        Console.WriteLine("Fee 50");
        break;                  // break is required at the end of each case
    case "rain":
        Console.WriteLine("Fee 80");
        break;
    default:                    // runs when nothing else matched
        Console.WriteLine("Unknown");
        break;
}
```

---

## 6. Loops

```csharp
// for: when you know how many times
for (int i = 1; i <= 3; i++)
{
    Console.WriteLine("Turn " + i);
}

// foreach: visit every item in a collection
string[] fruits = { "Apple", "Mango" };
foreach (string f in fruits)
{
    Console.WriteLine(f);
}

// while: repeat while a condition is true
int n = 3;
while (n > 0)
{
    Console.WriteLine(n);
    n--;
}
```

- `break` exits the loop immediately.
- `continue` skips to the next loop round.

---

## 7. Methods

```csharp
// returns an int: the method must return one
static int Add(int x, int y)
{
    return x + y;
}

// returns nothing: void
static void Greet(string name)
{
    Console.WriteLine("Hello " + name);
}

// default value: the caller may skip the argument
static int Discount(int price, int percent = 10)
{
    return price * percent / 100;
}
```

**Rules:**
- The return type must match what you `return`.
- A `void` method never returns a value.
- `static` means you can call the method without creating an object (used in `Main` and in factory classes).

**Common mistake:** writing `public int Fee() return 50;` (no braces). Always write `{ return 50; }`.

---

## 8. Arrays and Lists

### Arrays: fixed size

```csharp
int[] marks = { 80, 65, 90 };
Console.WriteLine(marks[0]);       // 80 (indexes start at 0)
Console.WriteLine(marks.Length);   // 3
```

### Lists: can grow and shrink

You need `using System.Collections.Generic;` at the top of the file.

```csharp
using System.Collections.Generic;

List<string> songs = new List<string>();
songs.Add("Zebra");                // add to the end
songs.Add("Apple");
songs.Remove("Zebra");             // remove the first match
Console.WriteLine(songs.Count);    // 1
Console.WriteLine(songs.Contains("Apple"));  // true

foreach (string s in songs)
{
    Console.WriteLine(s);
}
```

---

## 9. Classes and Objects

A **class** is a blueprint. An **object** is one thing made from that blueprint.

```csharp
class Song
{
    // fields: data stored in the object
    private string title;
    private int length;

    // constructor: runs when you write `new Song(...)`
    public Song(string title, int length)
    {
        this.title = title;    // this.title is the field; title is the parameter
        this.length = length;
    }

    // method: an action the object can do
    public void Print()
    {
        Console.WriteLine(title + " (" + length + "s)");
    }
}

// using the class
Song s = new Song("Apple", 200);
s.Print();
```

### Properties (shortcut for fields with access)

```csharp
class Song
{
    public string Title { get; set; }    // get = read, set = write
    public int Length { get; set; }
}

Song s = new Song();
s.Title = "Apple";
Console.WriteLine(s.Title);
```

---

## 10. Access Modifiers

| Keyword | Who can use it |
|---|---|
| `public` | Anyone |
| `private` | Only this class |
| `protected` | This class and classes that inherit from it |

**Rule of thumb:** make fields `private`, and expose only what other code needs as `public` methods.

---

## 11. Inheritance

Inheritance means a child class **is a kind of** parent class.

```csharp
class Animal
{
    public virtual void Speak()        // virtual: children MAY change it
    {
        Console.WriteLine("...");
    }

    public void Sleep()                // plain: children cannot change it
    {
        Console.WriteLine("Zzz");
    }
}

class Dog : Animal                     // Dog inherits from Animal
{
    public override void Speak()       // override: replaces the parent's version
    {
        Console.WriteLine("Woof");
    }
}
```

### abstract
An `abstract` class cannot be created with `new`. It exists only as a parent. Its `abstract` methods have no body, and every child **must** write them.

```csharp
abstract class Shape
{
    public abstract double Area();     // child must write this
}

class Square : Shape
{
    private double side;
    public Square(double side) { this.side = side; }
    public override double Area() { return side * side; }
}
```

### base

`base` calls the parent's version of a method or constructor.

```csharp
class Puppy : Dog
{
    public override void Speak()
    {
        base.Speak();                  // runs Dog's Speak, then...
        Console.WriteLine("Yip!");     // ...this line
    }
}
```

---

## 12. Interfaces

An interface is a **list of rules**. It has no code, only method signatures. A class that follows the rules says so with `:`.

```csharp
interface IFeeStrategy
{
    int GetFee();                      // no body, no braces
}

class FeeNormal : IFeeStrategy
{
    public int GetFee()
    {
        return 50;
    }
}

// You can hold a class through its interface:
IFeeStrategy s = new FeeNormal();
Console.WriteLine(s.GetFee());         // 50
```

**Rules:**
- You **cannot** write `new IFeeStrategy()`. Interfaces are not objects.
- Every method in the interface must be implemented by the class that follows it.
- A class can follow several interfaces: `class X : IA, IB`.

---

## 13. Exceptions

An exception is an error that stops normal flow. Use `throw` to signal a problem and `try` / `catch` to handle it.

```csharp
static int Divide(int a, int b)
{
    if (b == 0)
    {
        throw new ArgumentException("b cannot be zero");
    }
    return a / b;
}

try
{
    Console.WriteLine(Divide(10, 0));
}
catch (ArgumentException e)
{
    Console.WriteLine("Error: " + e.Message);   // prints: Error: b cannot be zero
}
```

Common exception types: `ArgumentException` (bad input), `ArgumentNullException` (null input), `InvalidOperationException` (action not allowed right now).

---

## 14. Useful Built-In Helpers

```csharp
"apple".CompareTo("mango");   // negative number: "apple" comes first
"Hello".Length;               // 5
"Hello".Contains("ell");      // true
Math.Max(3, 7);               // 7
int.Parse("42");              // text to int: 42
new string(' ', 4);           // four spaces (useful for indenting output)
```

`CompareTo` is what sorting uses to decide the order of two items.

---

## 15. Checklist of Common Compile Errors

| Error message (short) | Usual cause | Fix |
|---|---|---|
| `; expected` | Missing semicolon | Add `;` at the end of the line |
| `} expected` | Missing closing brace | Count `{` and `}` |
| `The name 'X' does not exist` | Typo or missing `using` | Check spelling and `using System.Collections.Generic;` |
| `Cannot implicitly convert type` | Wrong type assignment | Check the variable type, or cast |
| `'X' does not implement interface member` | Class missing an interface method | Add the method with the same return type |
| `Cannot create an instance of the interface` | `new` used on an interface | `new` a class that implements it |
| `Not all code paths return a value` | A method with a return type misses a `return` | Add `return` on every path |
| `Member 'X' cannot be accessed` | Private field used from outside | Use a `public` method or property |
| `'void' is not a type` (or unexpected `void`) | Return type written as `string void` or `void string` | Write `void Name()` or `string Name()`, one return type only |

---

# 🧪 How to Write Unit Tests in C# (Beginner Guide)

A step-by-step guide to writing clean, reliable unit tests in C# with **xUnit**, tailored for CS students and Lab Exams.

## 1. What is a Unit Test?

A **unit test** is a small piece of code that automatically checks whether a single class or method ("a unit") behaves the way you expect.

Instead of manually running your program, typing inputs into the console, and reading the output every time you make a change, you run `dotnet test` and get an instant pass/fail report in seconds.

## 2. Setting Up a Test Project (xUnit)

Assuming you already have your main project folder (e.g., `DojoApp`), open your terminal in the parent folder and run:

```
# 1. Create the xUnit test project
dotnet new xunit -n DojoApp.Tests

# 2. Go into the test folder
cd DojoApp.Tests

# 3. Link your main project so the tests can see your classes
dotnet add reference ../DojoApp/DojoApp.csproj

# 4. Run the tests
dotnet test
```

> ⚠️ **Important Rule:** Any class or method in your main project that you want to test **must be marked `public`**. If you leave off `public`, C# defaults to `internal` and your test project won't be able to see it!

## 3. Anatomy of a Unit Test: The AAA Pattern

Almost every good unit test follows the **AAA** structure:

1. **Arrange:** Set up the objects, variables, and test inputs.
    
2. **Act:** Call the single method you want to test and store the result.
    
3. **Assert:** Check that the actual result matches your expected result.
    

### Example

Suppose we have a simple `Calculator` class in our main project:

```
public class Calculator
{
    public int Add(int a, int b)
    {
        return a + b;
    }

    public double Divide(double a, double b)
    {
        if (b == 0)
        {
            throw new DivideByZeroException("Cannot divide by zero.");
        }
        return a / b;
    }
}
```

Here is how we test it in `CalculatorTests.cs`:

```
using System;
using Xunit;

public class CalculatorTests
{
    [Fact]
    public void Add_TwoPositiveNumbers_ReturnsSum()
    {
        // Arrange
        Calculator calc = new Calculator();

        // Act
        int result = calc.Add(3, 4);

        // Assert
        Assert.Equal(7, result);
    }
}
```

## 4. `[Fact]` vs. `[Theory]`

xUnit gives you two main attributes for marking test methods:

### `[Fact]` — For a single test case

Use `[Fact]` when you are testing one specific scenario with fixed inputs.

```
[Fact]
public void Divide_TenByTwo_ReturnsFive()
{
    Calculator calc = new Calculator();
    double result = calc.Divide(10, 2);
    Assert.Equal(5, result);
}
```

### `[Theory]` — For testing multiple inputs with the same logic

Use `[Theory]` along with `[InlineData(...)]` when you want to run the exact same test with several different inputs without copy-pasting code.

```
[Theory]
[InlineData(2, 3, 5)]
[InlineData(0, 0, 0)]
[InlineData(-4, 4, 0)]
public void Add_VariousNumbers_ReturnsExpectedSum(int a, int b, int expected)
{
    // Arrange
    Calculator calc = new Calculator();

    // Act
    int actual = calc.Add(a, b);

    // Assert
    Assert.Equal(expected, actual);
}
```

## 5. Essential xUnit Assertions Cheat Sheet

|Assertion|What it checks|Example|
|---|---|---|
|`Assert.Equal(expected, actual)`|Two values are equal|`Assert.Equal(10, result);`|
|`Assert.NotEqual(expected, actual)`|Two values are not equal|`Assert.NotEqual(0, result);`|
|`Assert.True(condition)`|A boolean condition is `true`|`Assert.True(list.Count > 0);`|
|`Assert.False(condition)`|A boolean condition is `false`|`Assert.False(user.IsAdmin);`|
|`Assert.Throws<T>(() => code)`|Calling the code throws exception `T`|`Assert.Throws<DivideByZeroException>(() => calc.Divide(5, 0));`|
|`Assert.IsType<T>(obj)`|Object is of exact type `T`|`Assert.IsType<EmailNotification>(notif);`|
|`Assert.Contains(item, collection)`|List/string contains a specific item|`Assert.Contains("Error", logMessage);`|
|`Assert.Single(collection)`|Collection has strictly 1 item|`Assert.Single(cart.Items);`|
|`Assert.Empty(collection)`|Collection has 0 items|`Assert.Empty(errors);`|
|`Assert.Null(obj)` / `Assert.NotNull(obj)`|Object is or isn't `null`|`Assert.NotNull(result);`|

### Testing Exceptions Properly

Notice that when testing an exception, you wrap the method call inside `() => ...` (a lambda expression) so xUnit can catch and verify it:

```
[Fact]
public void Divide_ByZero_ThrowsDivideByZeroException()
{
    // Arrange
    Calculator calc = new Calculator();

    // Act & Assert
    Assert.Throws<DivideByZeroException>(() =>
    {
        calc.Divide(10, 0);
    });
}
```

## 6. How to Make Your Code Easy to Test (Exam Tips!)

Beginners often struggle to write tests because their classes are hard to inspect. Follow these three rules:

### Rule 1: Return values instead of just using `Console.WriteLine`

A unit test cannot easily read text printed to the console.

- ❌ **Hard to test:** `public void PrintTotal() { Console.WriteLine(_total); }`
    
- ✅ **Easy to test:** `public decimal GetTotal() { return _total; }`
    

### Rule 2: Use "Fake" or "Spy" objects for Interfaces (Great for Observer/Strategy)

If a class notifies an interface (like `IInvestor` or `IObserver`) instead of returning a value, create a simple helper class inside your test file that records what happened:

```
public class FakeObserver : IObserver
{
    public int TimesCalled { get; private set; }
    public string LastMessage { get; private set; }

    public void Update(string message)
    {
        TimesCalled += 1;
        LastMessage = message;
    }
}
```

Now your test can simply check `Assert.Equal(1, fakeObserver.TimesCalled);`!

### Rule 3: Name your tests clearly

Use the **`MethodName_Scenario_ExpectedResult`** naming pattern:

- ✅ `Withdraw_InsufficientFunds_ThrowsException`
    
- ✅ `CheckOut_NoDiscountCode_ReturnsFullPrice`
    
- ❌ `Test1` or `TestCart`
    
