<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Look into code without its source

Read how a library works, and step into it with the debugger.

This is the walkthrough **Look into code without its source** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a program {#create}

Create a console program and replace the text of Program.cs (Program.vb) with these lines:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Open the code of a library {#open}

Hold Ctrl and click Join. OpenDevelop turns the compiled library of .NET back into C# and opens the method. The tab has a lock: you can read this code, but not change it. The library is large, so the first time takes a while.

Then mark this step as done.

## 3. Look around in it {#browse}

The Projects pad shows the library as a read-only project, with its namespaces and types. Go to Definition and Find References work in it as in your own code. Right-click a method and choose Show IL to see what the computer runs.

Then mark this step as done.

## 4. Allow steps into libraries {#justmycode}

Open Tools > Options > Debugging and turn off Use 'Just My Code' feature for stepping. It keeps the debugger in your own code, so turn it on again afterwards.

Then mark this step as done.

## 5. Step into the library {#step}

Click in the margin to the left of the line with Join to set a breakpoint and press F5. When the program stops, F11 goes into the library, and Shift+F11 comes back out. The first step into a library can take a minute or more.

## 6. Open any .NET file {#assembly}

Choose a .dll, an .exe or a NuGet package. No solution is needed. Save as C# Project in its context menu writes all of its code to a folder.

Button in the IDE: **Open an assembly**

## Read more {#read-more}

- [Read an assembly without its source](../assemblies.md)
- [Debugging](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../ilspy.md)
