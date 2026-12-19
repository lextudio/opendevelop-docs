# Use OpenDevelop as an ILSpy replacement

[ILSpy](https://github.com/icsharpcode/ILSpy) is the open source .NET decompiler. OpenDevelop has its decompiler and its
browser inside the IDE, so you can read a compiled library without another program. This page says what works for that
job in 6.0.0 RC6 and what does not yet.

![OpenDevelop with a Chinese interface: the assembly tree, search results, the decompiled code of LinkedList and the Analyze pad](images/ilspy-chinese.png)

I tried the steps on macOS with Apple silicon, with the .NET runtime's `System.Collections.dll`, through the IDE's
automation. Windows and Linux were not tried.

## Open an assembly

Choose **File > Open > Assembly...** and pick a `.dll` or `.exe` file. The IDE changes to the **ILSpy layout**: the
**Assemblies** pad on the left, the **Search** pad above the code, and the **Analyze** pad below it. The assemblies that
the file refers to are listed too, as they are needed.

## Read the code

Open a node of the **Assemblies** pad and select a type. It opens as C# in a tab, with the XML documentation comments
where the library has them. Besides the namespaces, an assembly node has **Metadata**, **References** and **Resources**.

## Search

Type in the **Search** pad. `t:` searches types and `m:` searches members, for example `t:LinkedList` or `m:AddFirst`.
Choose a result to go to it. **Back** in the second toolbar row returns to where you were.

## Find where something is used

With a type selected, **Analyze** shows **Instantiated By**, **Used By**, **Exposed By** and **Extension Methods** in the
**Analyze** pad. I did not open these groups.

## Choose the interface language {#language}

OpenDevelop takes its language from your system; you can also choose it in **Tools > Options**. With Simplified Chinese,
the pad titles, the search box and the column headings of the assembly browser are Chinese, as in the picture, and so are
the menus of OpenDevelop. The group names in the **Analyze** pad stay English.

The pads of the assembly browser are translated into Simplified and Traditional Chinese only. In the other interface
languages of OpenDevelop, expect them in English; I did not check each language.

## What does not work yet

- **IL.** The language list of the second toolbar row offers **IL** and **IL with C#**, but in my test the page of a type
  stayed C# after choosing **IL**. Use ILSpy when you need to read IL.
- **NuGet packages.** Opening a `.nupkg` file adds it to the tree, but the page that opens with it shows a
  decompiling error.

I did not try saving the code to files, generating a PDB, managing assembly lists or the decompiler's options, so this page
says nothing about them.

The browser keeps its own settings, such as the open assemblies, apart from the other settings of OpenDevelop.

## See also

- [Browse an assembly](assemblies.md): the parts of the layout and its toolbar.
- [Debugging](debugging.md#step-into-a-package): stepping into code that you have no source for.
