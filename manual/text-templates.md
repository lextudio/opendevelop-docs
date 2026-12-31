# Text templates (T4)

A T4 template is a file with the extension `.tt` that writes another file: a class, a list of constants, a text file. The
**Text Templating** AddIn runs such templates in OpenDevelop. Run all templates of the solution with **Tools > Process T4 Templates...**

These steps were tried on macOS (Apple silicon) with a Console App project in a test version of 6.0.0. I did not try 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Generate code with a template](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Set up a template {#set-up-a-template}

The command only runs templates whose project item names a generator. To get such a template, right-click the project in the **Projects** pad, choose **Add > New Item** and
select **Text Template (.tt)**. OpenDevelop then writes the generator into the project file. According to the program code, **Add > New File** does not. I have not tried either.

I wrote the lines myself, as Visual Studio writes them:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Without the `Generator` element the command skips the template, and the **Output** pad says that it has no custom tool. The generators are `TextTemplatingFileGenerator`, which
runs the template, and `TextTemplatingFilePreprocessor`, which writes a class (see below).

In the test the `.tt` and `.ttinclude`
files were not listed in the Projects pad, so open them with **File > Open**.

From 6.0.1, `$(TargetDir)` and `$(TargetPath)` in a template point to the build output of the project.

## Run a template {#run-a-template}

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

## Saving a template {#saving-a-template}

I opened `Hello.tt`, changed `v1` to `v2` and saved the file. `Hello.txt` then held `v2` without my running the command again.

## Generate a class that runs at run time {#generate-a-class-that-runs-at-run-time}

With the generator `TextTemplatingFilePreprocessor` the output is not the text but a C# class. For a template `Pre.tt` it wrote
`Pre.cs` with the namespace `T4Demo` and a class `Pre`, with a method `TransformText()` and a base class `PreBase`. I did not compile a
program that calls it.

## Errors in a template {#errors-in-a-template}

A template with a syntax error (`<# int x = ; #>` on line 2) writes no output file. Saving the template put an entry into
the **Error List**: "Invalid expression term ';'", with the file `Broken.tt`, line 2 and column 10. The **Custom Tool** category of the
**Output** pad had the same message, after the line "Custom tool 'TextTemplatingFileGenerator' failed for" and the path of the template.

When the error was in an included file (`<#@ include file="Common.ttinclude" #>`), the entry named `Common.ttinclude` and the line in that
file. After I fixed the error and saved the template again, the entry went away and the output file was written.

## Not tried {#not-tried}

- Windows and Linux.
- The template **Text Template (.tt)** of the New Item window, and the right-click commands of the Projects pad for a template.
- Templates in Visual Basic, and the directives `assembly` and `parameter`.
- A template in a project other than a Console App.
