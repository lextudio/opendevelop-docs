<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Try C# at once

Run single lines of C# without a project, and send code from a file.

This is the walkthrough **Try C# at once** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Open C# Interactive {#open}

C# Interactive opens in the Terminal pad and runs each line as you enter it.

Button in the IDE: **C# Interactive**

## 2. Look at values {#values}

Enter these lines and press Enter after each one:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

The second line shows 55. Without a semicolon at the end, C# Interactive shows the value of the line.

Then mark this step as done.

## 3. Write a function {#function}

Enter these lines. An entry that is not complete goes on in the next line:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

The last line shows "cba". What you define stays there for the next lines.

Then mark this step as done.

## 4. Send code from a file {#send}

Open a C# file, select some lines and press Alt+Enter. C# Interactive runs them. It does not know the other files of the project, nor its packages.

Then mark this step as done.

## 5. Know the commands {#commands}

\#help lists the commands, #reset forgets everything, Tab completes a name, Alt+Up brings back an earlier entry, and Ctrl+C stops code that runs too long.

Then mark this step as done.

## Read more {#read-more}

- [C# and F# Interactive](../interactive.md)
