<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Work with several projects

Put code into a library of its own and use it from your program.

This is the walkthrough **Work with several projects** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a program {#create}

Choose Console App, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Add a class library {#library}

Right-click the solution in the Projects pad and choose Add > New Project. Choose Class Library and name it Greetings. Its .NET version must not be newer than the one of the program.

Then mark this step as done.

## 3. Write a class in it {#class}

Open the file Class1.cs (Class1.vb) of Greetings and replace its text with these lines:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public makes it visible to other projects.

Then mark this step as done.

## 4. Add a reference {#reference}

Right-click the project of your program and choose Add Reference. On the tab Projects, select the check box of Greetings and choose Add.

Then mark this step as done.

## 5. Use the library {#use}

Replace the text of Program.cs (Program.vb) with these lines:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Then mark this step as done.

## 6. Run the program {#run}

Press F5. OpenDevelop builds Greetings first, because the program refers to it, and then starts the program. To start another project, right-click it and choose Set as StartUp Project.

Button in the IDE: **Start Debugging**

## Read more {#read-more}

- [Several projects in one solution](../several-projects.md)
- [Projects and solutions](../projects.md)
