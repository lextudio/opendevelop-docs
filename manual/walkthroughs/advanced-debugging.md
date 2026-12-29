<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Advanced debugging

Conditions, logpoints, exceptions, threads, Hot Reload and more.

This is the walkthrough **Advanced debugging** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Prepare a program {#prepare}

Create a C# console program and replace the text of Program.cs with these lines:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Stop only when it matters {#condition}

Click in the margin to the left of the line with total += Square(i) to set a breakpoint, then right-click it. Choose Conditional, enter i == 50 and press F5. The program stops in the 50th round only.

## 3. Examine and change values {#inspect}

Put the caret on total and press Shift+F9. QuickWatch shows its value and also evaluates expressions such as total / i. In the Local variables pad (View > Debug > Local variables) you can give i another value; the program goes on with it.

## 4. Step where you want to go {#step}

F11 goes into Square, Shift+F11 comes back out, F10 goes over a call. Right-click a line and choose Run to cursor to go there at once, or Set current statement to continue from there without running the lines between.

## 5. Write to the output instead of stopping {#log}

Right-click the breakpoint, clear the condition, choose Log and enter this text:

```text
{i}: {total}
```

Press F5. The program does not stop, and the Output pad shows the values of each round.

## 6. Stop at exceptions {#exceptions}

The debugger stops at an exception that nobody handles and shows a card with its type and message. To stop also at handled ones, turn on Pause on handled Exceptions in Tools > Options > Debugging. Use Choose exceptions there to select which ones.

## 7. Look at threads and tasks {#threads}

While a program is paused, View > Debug has pads for this: Parallel Stacks draws the calls of all threads in one picture, Tasks lists the asynchronous work that is not finished, and Threads lets you switch to a thread or freeze it.

## 8. Change code while it runs {#hot-reload}

Stop the program and replace the lines above Square with these:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Press F5. Then change n \* n to n + n and choose Debug > Apply Hot Reload Changes. The running program prints the new result.

## 9. Debug a program that already runs {#attach}

Debug > Attach to Process connects to a running .NET program, and Detach lets it run on. Debug > Save Dump As keeps the state of a paused program in a file, which Debug Memory Dump opens later.

## 10. Go on {#more}

The manual describes all windows and commands of the debugger.

[Open the manual](../debugging.md)
