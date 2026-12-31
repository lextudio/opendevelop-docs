# Read an assembly without its source {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop shows a compiled .NET program or library as C# code. Use it to see how a library that you use works, or to look into a
program that you built. The decompiler is the engine of [ILSpy](https://github.com/icsharpcode/ILSpy).

An assembly opens as a read-only project in the **Projects** pad. The **Assemblies** pad of earlier versions is gone. For more functions of the decompiler, such as **Analyze**, metadata tables and comparing, see
[Use OpenDevelop as an ILSpy replacement](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Look into code without its source](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Open an assembly {#open-an-assembly}

1. Choose **File > Open > Assembly...**.
2. Pick one or more `.dll` or `.exe` files, a NuGet package (`.nupkg`), or a program that was published as a single file.

You need no solution for this. If one is open, the assembly appears beside its projects.

A package can hold the same library for several versions of .NET. OpenDevelop then asks which **Assemblies to open**, and the one for the
newest .NET is already selected. If you open two of them, both have the same name in the **Projects** pad; the first lines of each file say
which one it comes from.

### Other ways in {#other-ways-in}

- **File > Open > Open from Running Process...** lists the .NET programs that run under your account. Select one to see its assemblies, then
  add the ones you want, or choose **Add Entry Assembly**.
- **File > Open > Open assembly from GAC...** is there on Windows only.
- **Go To Definition** on a type or member of a library opens its code when there is no source.
- While you debug, open a frame that has no source. See [Debug code that has no source](debugging.md#decompiled-code).

The assemblies that you opened yourself open again at the next start. Those that OpenDevelop opened for a definition do not. To close
one, right-click it in the **Projects** pad and choose **Close**.

## Find a type or a member {#find-a-type}

Expand the assembly in the **Projects** pad to see its namespaces. Expand a namespace to see its types, and a type to
see its members. A type also has **Base Types** and, if other types can derive from it, **Derived Types**.

- Click a type or member once to see which file has its code. The folder **Source** opens, and a frame marks the file. What you clicked
  stays selected, and no file opens.
- Double-click a type or member to open its code at the right line.
- Right-click it and choose **Show in Source** to go to the file in the pad. The same menu has **Analyze**, **Decompile to new tab** and
  **Save Code...**.

The folder **Source** has all C# files of the assembly, one for each type, and is closed at first. The file that you have in the editor is
marked there too.

<a id="the-toolbar"></a>

## Read the code {#read-the-code}

Open a type, or a file in **Source**. Its tab has a lock and **[decompiled]** after the name. You can read and copy the code, but not change it.

The first lines say where the code comes from: the assembly and its version, the file or the package, and the versions of the decompiler engine
and of OpenDevelop. When the assembly has a PDB, local variables keep the names from its source.

- **Go To Definition** and **Find References** work as in your own code. **Find References** also goes between your code and an open
  assembly, in both directions.
- **Find base symbols** and **Find derived symbols** list the types above and below a type.
- **Search Microsoft Docs...** opens the documentation of a .NET type or member in your web browser.
- **Show IL** opens the [IL](ilspy.md#read-il) of a type or method.

These items are in the menu that a right-click on a name opens. The first time, the menu can lack **Go To Definition**, **Find References**
and the two after them, because OpenDevelop still looks the name up. Open the menu again.

## Save it as a project {#save-as-a-project}

Right-click the assembly in the **Projects** pad and choose **Save as C# Project...**, then pick a folder. OpenDevelop makes a folder with
the name of the assembly in it. If that folder exists and is not empty, nothing is saved. To save several assemblies together, select them
and choose **Save as Solution...**.

A message says how many parts could not be decompiled. Resources are saved too, and compiled XAML becomes `.xaml` files again.

The saved code is a start, and it may not build without changes. The project of a .NET Standard library can refer to files of the .NET
runtime on your computer. If it does not build, replace these references with the NuGet packages that the library uses.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Options {#options}

**Tools > Options > Decompiler** sets the C# version and the style of the code. After **OK**, assemblies that are open are decompiled
again. See [the options of the decompiler](ilspy.md#options).

Clear **Decompile code without symbols while debugging** if you do not want decompiled code during a debugging session.

## Tried and not tried {#tried-and-not-tried}

I tried these steps on macOS and Linux with Newtonsoft.Json, Serilog, the libraries of .NET and programs of my own, mostly through the IDE's
automation. On Windows the developers tried opening from the GAC and from a running process.

I tried the types and members in the **Projects** pad with Newtonsoft.Json in a test version of 6.0.0 on macOS, through the automation,
not with a real mouse.
