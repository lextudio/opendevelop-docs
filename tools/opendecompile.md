# OpenDecompile {#opendecompile}

OpenDecompile opens .NET assemblies and shows them as C#. It is the decompiler add-in of OpenDevelop on its own, without the IDE.
Read [Standalone tools](README.md) first for what state it is in: it was built and tried on macOS with Apple silicon only, and
nothing is downloadable yet. The icon comes from [Project Roma](https://github.com/lextudio/project-roma), which is MIT licensed.

## What you can do {#what-you-can-do}

- Open an assembly and walk through it in the **Assemblies** pad.
- Search it in the **Search** pad, and find where something is used in the **Analyze** pad.
- Read the decompiled code in the editor.
- Use the **File**, **View** and **Window** menus of the decompiler.
- Choose the language of the interface. It follows the system, as in the IDE, and has the same languages.

It works like ILSpy: the assemblies are a tree in a pad of their own. In the IDE, they are projects instead, but the functions are the same.
[Use OpenDevelop as an ILSpy replacement](../manual/ilspy.md) describes them.

## What it does not have {#what-it-does-not-have}

There are no projects, no builds and no debugger. The text editor is there only to show code.

## Not tried {#not-tried}

- Windows and Linux.
- Everything that [that page](../manual/ilspy.md#not-tried) lists as not tried.
