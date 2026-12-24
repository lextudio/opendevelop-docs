# Use OpenDevelop as an ILSpy replacement

[ILSpy](https://github.com/icsharpcode/ILSpy) is the open source .NET decompiler. OpenDevelop has its decompiler and its
browser inside the IDE, so you can read a compiled library without another program. This page says what works for that
job in 6.0.0 RC7.

![OpenDevelop with a Chinese interface: the assembly tree, search results, the decompiled code of LinkedList and the Analyze pad](images/ilspy-chinese.png)

I tried the steps on macOS with Apple silicon, with the .NET runtime's `System.Collections.dll`, through the IDE's
automation. Windows and Linux were not tried.

## Open an assembly

Choose **File > Open > Assembly...** and pick a `.dll` or `.exe` file. The IDE changes to the **ILSpy layout**: the
**Assemblies** pad on the left, the **Search** pad above the code, and the **Analyze** pad below it. The assemblies that
the file refers to are listed too, as they are needed.

From 6.0.0 RC7 the browser also opens a NuGet package (`.nupkg`). The page of the package lists its files, and you can read
and search the types of the assemblies inside it. The decompiler is that of ILSpy 11.3.

## Read the code

Open a node of the **Assemblies** pad and select a type. It opens as C# in a tab, with the XML documentation comments
where the library has them. Besides the namespaces, an assembly node has **Metadata**, **References** and **Resources**.

A whole module can take minutes. From 6.0.0 RC9, its tab shows a moving bar while the decompiler works. **Cancel** stops it. Open the module again to
start over. I tried this in RC9.

## Search

Type in the **Search** pad. `t:` searches types and `m:` searches members, for example `t:LinkedList` or `m:AddFirst`.
Choose a result to go to it. **Back** in the second toolbar row returns to where you were.

## Read IL

The language list of the second toolbar row offers **C#**, **IL** and **IL with C#**. From 6.0.0 RC7 the page of a type
follows your choice; in RC6 it stayed C#.

## Find where something is used

With a type selected, **Analyze** shows **Instantiated By**, **Used By**, **Exposed By** and **Extension Methods** in the
**Analyze** pad. A method has **Uses**, **Used By** and **Implements**. Open a group to run the search; when it finds
something, the group's name shows the number of results and the time, such as **Uses (5 in 23ms)**. In the first RC7
builds an opened group stayed at **Loading...**. I checked the groups of methods on macOS.

## Choose the interface language {#language}

OpenDevelop takes its language from your system; you can also choose it in **Tools > Options**. With Simplified Chinese,
the pad titles, the search box, the column headings and the groups of the **Analyze** pad are Chinese, as in the picture,
and so are the menus of OpenDevelop.

From RC7, OpenDevelop also translates these into German, Japanese, Finnish, Hungarian, Brazilian Portuguese and Mexican
Spanish, which I checked besides Simplified Chinese. I did not check the other languages. The translations are
machine-made and no native speaker has reviewed them.

## Not tried

I did not try saving the code to files, generating a PDB, managing assembly lists or the decompiler's options, so this page
says nothing about them.

The browser keeps its own settings, such as the open assemblies, apart from the other settings of OpenDevelop.

## See also

- [Browse an assembly](assemblies.md): the parts of the layout and its toolbar.
- [Debugging](debugging.md#step-into-a-package): stepping into code that you have no source for.
