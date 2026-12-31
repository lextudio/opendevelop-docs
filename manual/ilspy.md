# Use OpenDevelop as an ILSpy replacement

[ILSpy](https://github.com/icsharpcode/ILSpy) is the open source .NET decompiler. OpenDevelop has its engine and most of its functions
inside the IDE, so you can study a compiled library without another program.

Start with [Read an assembly without its source](assemblies.md): it says how to open an assembly, read its code and save it. This page is
about the functions that you know from ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Look into code without its source](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## What moved in 6.0 {#moved}

Before 6.0, the decompiler of OpenDevelop had its own **Assemblies** pad. Now:

| In ILSpy and before 6.0 | From 6.0.0 |
|---|---|
| The tree of assemblies | The **Projects** pad. Each assembly is a read-only project |
| Namespaces, types and members in the tree | [Below the assembly](assemblies.md#find-a-type) in the **Projects** pad |
| Base types and derived types in the tree | Below each type. Also **Find base symbols** and **Find derived symbols** in the editor's menu |
| **Metadata**, **References** and **Resources** | Below the assembly in the **Projects** pad |
| The menu of an assembly | The menu of the assembly in the **Projects** pad |
| The **Search** and **Analyze** pads | The same pads |

The decompiler toolbar has the search, the assembly lists, the language, the C# version and **Options...**. **Window > Apply Window Layout >
Decompiler layout** puts the **Search** pad above the code and the **Analyze** pad below it.

## Search {#search}

Choose the search button of the decompiler toolbar and type a name. A prefix narrows the search:

| Prefix | Finds |
|---|---|
| `t:` | types, for example `t:JsonConvert` |
| `m:` | members |
| `n:` | namespaces |
| `a:` | assemblies |
| `c:` | constants |
| `/.../` | names that match a regular expression |
| `inassembly:` and `innamespace:` | only in that assembly or namespace |

For the last row you need not type: right-click in the code and choose **Scope search to this assembly** or **Scope search to this
namespace**. A double-click on a result opens the file of the project at the right place.

The search covers the assemblies that are open. To include the libraries that an assembly uses, right-click the assembly and choose **Load
Dependencies**.

## Read IL {#read-il}

Right-click a type or method in the code and choose **Show IL**. For a method, **Show IL with C#** also puts the C# statements between the
instructions.

The language list of the decompiler toolbar has **C#**, **IL** and **IL with C#** too. It counts for what the decompiler shows itself; the files of a
project stay C#.

## Find where something is used {#find-where-something-is-used}

Right-click a type or member in the code and choose **Analyze**. The **Analyze** pad shows groups such as **Used By**, **Uses**,
**Implements** and **Implemented By**; which ones depends on what you chose. Open a group to run its search. The group then shows the number
of results and the time, such as **Used By (3 in 57ms)**. A group that finds nothing stays empty and shows no number.

A double-click on a result opens the code. To clear a symbol from the pad, right-click it and choose **Remove**.

## Metadata and resources {#metadata}

Open the assembly in the **Projects** pad. **Metadata** has the headers and tables of the file, and each opens as a grid. **References**
says from which file each library was loaded. **Resources** has the embedded files.

A compiled XAML resource (`.baml`) opens as XAML, also on macOS and Linux. There the .NET SDK supplies Microsoft's reference assemblies
for WPF, and it may download them from NuGet the first time. You need the .NET SDK, but no network: without the reference assemblies the
XAML still opens, only with more words than the original.

To save what one item shows, right-click it and choose **Save Code...**. For several selected references, **Decompile to new tab** shows them
in one document.

**Save Code...** in the menu of a `.baml` resource saves the compiled file, not the XAML. Save the assembly as a project to get `.xaml`
files.

## More in the menu of an assembly {#assembly-menu}

| Menu item | What it does |
|---|---|
| **Compare With...** | Compares the assembly with another file. For two open assemblies, select both and choose **Compare** |
| **Create Diagram...** | Writes a diagram of the types as a web page |
| **Generate portable PDB** | Writes symbols for an assembly that has none |
| **Select PDB...** | Uses the PDB that you pick, and local variables get its names |
| **Set Target Framework...** and **Reset Target Framework** | Says for which framework the assembly's references are looked up |
| **Extract all package entries** | Writes the files inside a single-file program to a folder. **Extract package entry** writes one |
| **Open containing folder in Explorer** and **Open in Terminal** | Go to the folder of the file |
| **Reload** | Reads the file again, for example after a build |

## Assembly lists and options {#toolbar}

An assembly list is a named set of open assemblies. Choose one in the decompiler toolbar, and OpenDevelop closes the assemblies that are not
in it. **Manage assembly lists** adds and removes lists.

**Options...** opens **Tools > Options** at the **Decompiler** page.

## Options of the decompiler {#options}

**Tools > Options > Decompiler** has the C# version and every switch of the decompiler, in groups by the C# version that brought the
feature, followed by further groups. Type in the **Filter** box to find a switch. **Reset to defaults** puts the decompiler's defaults into the
page, and **OK** stores them. After **OK**, assemblies that are open are decompiled again.

**Tools > Options > Decompiler > Display** has:

- **Indentation**: tabs or spaces, the tab size and the indent size;
- **Decompilation view options**: information from debug symbols, the raw offsets and bytes before each instruction, and decoded
  custom attribute blobs;
- **Tree view options**: metadata tokens, empty metadata tables and nested namespaces;
- **Other options**: sorting of search results by fitness.

Line numbers, word wrap and similar settings of ILSpy are not there. Decompiled code opens in the editor of the IDE, which has its own
options.

## Choose the interface language {#language}

OpenDevelop takes its language from your system; you can also choose it in **Tools > Options**. The decompiler's functions follow it. The
translations are machine-made, and no native speaker has reviewed them.

## Not tried {#not-tried}

I tried the functions on macOS and Linux, mostly through the IDE's automation. Not tried: the
buttons for assembly lists, and the metadata tables on Windows.

## See also {#see-also}

- [Read an assembly without its source](assemblies.md)
- [Debug code that has no source](debugging.md#decompiled-code)
