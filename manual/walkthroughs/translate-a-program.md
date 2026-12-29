<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Translate a program

Keep the texts of a program in a file of their own and translate them in the Translator.

This is the walkthrough **Translate a program** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a program {#create}

Choose File > New > Solution. In the window, choose Console App, enter a name and create the solution.

## 2. Put the texts into a file {#texts}

Right-click the project, choose Add > New Item, and create an empty resource file named Text.resx. Open it as text and add these lines above \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Then mark this step as done.

## 3. Add a language {#language}

Create a second empty resource file named Text.fr.resx. The letters before .resx name the language; fr is French.

Then mark this step as done.

## 4. Translate {#translate}

Open Text.fr.resx and choose its tab Translator. Greeting is listed as Untranslated. Select it, write the translation, and save the file:

```text
Bonjour, {0} !
```

If you leave out the part in braces, the Translator reports a problem.

Then mark this step as done.

## 5. Use the translation {#run}

Replace the text of Program.cs (Program.vb) with these lines and press F5. The program greets in French:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Without the line with CurrentUICulture, a program follows the language of the system.

## 6. Go on learning {#more}

A translation project shows the texts of many files in one list, keeps terms the same and records who checked a text.

[Open the manual](../translation-projects.md)

## Read more {#read-more}

- [Translate .resx files](../translator.md)
