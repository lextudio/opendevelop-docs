<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Use a NuGet package

Find a library that others wrote, add it to your program and use it.

This is the walkthrough **Use a NuGet package** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Create a program {#create}

Choose File > New > Solution. In the window, choose Console App, enter a name and create the solution.

## 2. Add a package {#add}

Search for Humanizer.Core on the tab Available and select the row "Humanizer Locale (en)". The right side shows the ID Humanizer.Core, who wrote the package and its license. Choose Add on the row.

Button in the IDE: **Manage Packages**

## 3. See what changed {#look}

Right-click the project and choose Edit Project File. A line with PackageReference names the package and its version. Everybody who builds the project gets the same package.

Then mark this step as done.

## 4. Use it {#use}

Replace the text of Program.cs (Program.vb) with these lines:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Then mark this step as done.

## 5. Run the program {#run}

Press F5. The program prints "3 hours ago" and "5 cases".

## 6. Keep it up to date {#update}

Manage Packages lists the packages of the project on the tab Installed, where you can remove one. The tab Updates shows newer versions.

Then mark this step as done.

## Read more {#read-more}

- [NuGet packages](../packages.md)
