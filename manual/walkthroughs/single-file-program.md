<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# C# in a single file

Write, run and debug a program that has no project.

This is the walkthrough **C# in a single file** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create the file {#create}

Choose C# File-Based App and save the file as hello.cs in an empty folder.

Button in the IDE: **New File**

## 2. Write the program {#write}

Replace the text of the file with these lines and save it:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Run it {#run}

Right-click in the editor and choose Run File-Based App, or use this button. The output is in the Terminal pad.

Button in the IDE: **Run File-Based App**

## 4. Stop at a breakpoint {#breakpoint}

Click in the margin to the left of the line with Console.WriteLine to set a breakpoint, then start the debugger with this button. When the program stops, look at i and name in the Local variables pad (View > Debug > Local variables). F10 goes to the next line, F5 continues.

Button in the IDE: **Debug File-Based App**

## 5. Give it an argument {#arguments}

Choose Debug > File-Based App Launch Settings. In the file that opens, set the arguments, save it and run the program again:

```json
"commandLineArgs": "Ada"
```

## 6. Use a NuGet package {#package}

Put these two lines at the top of hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Add this line at the end and run the program again:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Turn it into a project {#convert}

When the program outgrows one file, this button writes a project into a folder beside it. Your file stays as it is.

Button in the IDE: **Convert File-Based App to Project**

## Read more {#read-more}

- [C# files without a project](../../features/csharp-scripts.md)
- [Projects and solutions](../projects.md#file-based-apps)
