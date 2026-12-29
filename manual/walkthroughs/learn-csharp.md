<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Learn C#

Write a small program, run it and watch it step by step.

This is the walkthrough **Learn C#** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Create a console program {#create}

Choose Console App, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Write your first lines {#write}

Open Program.cs from the Projects pad and replace its text with these lines:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Run the program {#run}

Press F5. The program asks for your name in the Terminal pad. Click there, type your name and press Enter.

Button in the IDE: **Start Debugging**

## 4. Repeat something {#loop}

Add a loop at the end and press F5 again:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Change the 3 to another number and see what happens. Then mark this step as done.

## 5. Watch the program at work {#breakpoint}

Click in the margin to the left of the line in the loop to set a breakpoint, and press F5. The program stops there. Point at i or name to see its value, and press F5 to continue.

## 6. Go on learning {#more}

Microsoft's tour of C# explains the language step by step. You can try its examples in this project.

[Open the Tour of C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Read more {#read-more}

- [Your first project](../first-project.md)
- [Debugging](../debugging.md)
- [OpenDevelop in the browser](../web.md#learn-csharp)
