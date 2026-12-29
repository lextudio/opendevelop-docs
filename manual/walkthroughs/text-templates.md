<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Generate code with a template

Let a T4 template write code that would be tedious to write by hand.

This is the walkthrough **Generate code with a template** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a program {#create}

Choose File > New > Solution. In the window, choose Console App, enter a name and create the solution.

## 2. Write the template {#template}

Right-click the project in the Projects pad and choose Add > New Item. Select Text Template (.tt), name it Planets.tt, and replace the text of the file with these lines:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Text between \<# and #> is C# code that runs. Everything else goes into the result.

Save the file, then mark this step as done.

## 3. Run the template {#process}

The command runs all templates of the solution, and writes Planets.cs beside Planets.tt. Saving the template does the same.

Button in the IDE: **Process T4 Templates**

## 4. Use the generated code {#use}

Replace the text of Program.cs with this line and press F5. The program prints Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Add a planet to the template and save it, and the class has it too. Never change Planets.cs by hand.

## Read more {#read-more}

- [Text templates (T4)](../text-templates.md)
