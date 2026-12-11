# Text templates (T4)

A T4 template is a file with the extension `.tt` that writes another file: a class, a list of constants, a text file. The
**Text Templating** AddIn runs such templates in OpenDevelop. Run all templates of the solution with **Tools > Process T4 Templates...**

These steps were tried on macOS (Apple silicon) with a Console App project and a local build of OpenDevelop that is newer than
5.9.8. In an earlier local build the command failed because the file `System.CodeDom.dll` was missing from the AddIn folder; the
build used here has it. I did not check whether the released 5.9.8 has this problem.

## Set up a template

The command only runs templates whose project item names a generator. Visual Studio writes this into the project file, and so did I:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Without the `Generator` element the command does nothing, and it does not say so. The generators are `TextTemplatingFileGenerator`, which
runs the template, and `TextTemplatingFilePreprocessor`, which writes a class (see below).

I did not try the **Add > New File** window to see whether it adds the generator for a `.tt` file. In the test the `.tt` and `.ttinclude`
files were not listed in the Projects pad, so open them with **File > Open**.

## Run a template

The template `Hello.tt` was:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

I built the project once, and then chose **Tools > Process T4 Templates...** The file `Hello.txt` appeared next to the template with
the lines `Line 1`, `Line 2` and `Line 3`. The log text that OpenDevelop writes to its console had no error. The output file starts with a byte order mark.

Notes from the test:

- The output file takes the extension from the `output` directive. A template without that directive wrote a `.cs` file, the
  code file extension of the C# project.
- When the template wrote a `.cs` file, OpenDevelop added it to the project file as a `Compile` item with `DependentUpon` the template and
  `AutoGen` set to `True`, and the file showed in the Projects pad.
- A `.ttinclude` file was read with `<#@ include file="Common.ttinclude" #>`, and a class feature block (`<#+ ... #>`) in it worked: a
  value from the include file appeared in the output.
- The text `$(ProjectName)` inside the body of the template was written as it is. According to the program code, the project and solution
  placeholders such as `$(ProjectDir)` are replaced in paths of directives; I only tried the text case.

## Generate a class that runs at run time

With the generator `TextTemplatingFilePreprocessor` the output is not the text but a C# class. For a template `Pre.tt` it wrote
`Pre.cs` with the namespace `T4Demo` and a class `Pre`, with a method `TransformText()` and a base class `PreBase`. I did not compile a
program that calls it.

## Errors in a template

A template with a syntax error (`<# int x = ; #>`) wrote no output file. The message with the file, the line and the column
(`Broken.tt(2,10): error: Invalid expression term ';'`) appeared only in the log text that OpenDevelop writes to its console (I read it from the console output of the program; I did not look for a log file). The Error List, the Build output and the Custom Tool
category of the Output pad stayed empty, and no window opened. If a template does nothing, start OpenDevelop from a terminal and read its output.

## Not tried

- Windows and Linux.
- Whether saving a template runs it, and the right-click commands of the Projects pad for a template.
- Templates in Visual Basic, and the directives `assembly` and `parameter`.
- A template in a project other than a Console App.
