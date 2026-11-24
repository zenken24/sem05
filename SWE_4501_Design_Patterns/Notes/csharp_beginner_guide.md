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

## 16. Build Your First Pattern Program: Checklist

Before you say a program is finished:

- [ ] `dotnet build` shows 0 errors.
- [ ] Every `{` has a `}`.
- [ ] Each method that returns something has a `return` on every path.
- [ ] You never write `new` on an interface.
- [ ] `Main` runs every case you were asked to show.
