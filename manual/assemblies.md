# Browse an assembly

OpenDevelop can open a compiled program or library and show its types and members as C# code. This is a decompiler, built on
ILSpy. Use it to see how a library that you use is written, or to look into the program that your project has built.

These steps were tried on macOS with the file `Notes.dll` that the build of a Windows Forms project made.

If you know ILSpy and want to use OpenDevelop for the same work, see
[Use OpenDevelop as an ILSpy replacement](ilspy.md).

## Open an assembly

Choose **File > Open > Assembly...** and pick a `.dll` or `.exe` file. The IDE changes to the **ILSpy layout**. I did not try this in 6.0 RC1; the **Window > Apply Window Layout**
submenu lists a layout with that name. See [Windows, pads and layouts](windows.md) for layouts.

![The ILSpy layout with the Assemblies pad, the Search pad and the decompiled code of a form](images/assembly-browser.png)

The layout has these parts:

- The **Assemblies** pad on the left lists the assemblies that are open: the one that you chose and the libraries that it
  uses. Open a node to see the namespaces, types and members.
- The **Search** pad above the editor finds types, members and constants. Type a name; the results list shows the name, the
  place and the assembly. The search box says to use `t:TypeName`, `m:Member` or `c:Constant` to narrow the search.
- The editor shows the code of what you select, in a tab named after it, such as `[Module]` for a whole assembly or `[MainForm]`
  for a type. The code is read-only.
- The **Analyze** pad at the bottom lists where a type or member is used. For a type it
  shows four groups. A group that I opened in RC7 stayed at **Loading...**; see [Use OpenDevelop as an ILSpy replacement](ilspy.md).

For `Notes.dll` the search for `MainForm` found the class, its constructor and several members of the Windows Forms classes
that use that name. The tab for the class showed `public class MainForm : Form`, the `using` lines and the first field,
`private IContainer components = null;`.

## The toolbar

A second toolbar row has the controls of the browser. From the labels in the source of OpenDevelop, they are:

- **Back** and **Forward** through the places that you looked at;
- **Open assembly...**, **Reload all assemblies**, **Sort assembly list by name**, **Collapse tree nodes** and **Search
  assemblies**;
- three buttons that show only public types and members, public and internal ones, or all of them;
- a list of assembly lists, and **Manage assembly lists**;
- the language, which shows **C#**, and the language version, which showed a C# 15 entry.

The labels were read from the source and the buttons were not pressed.

## Other ways in

Reading the source, an assembly also opens when you open a file with the extension `.dll`, `.exe`, `.winmd`, `.wasm`,
`.nupkg` or `.pdb`. During debugging, a loaded module in the **Loaded modules** pad has an item that opens it in the browser.
These were not tried.
