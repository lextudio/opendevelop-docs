---
description: Debug a .NET program in OpenDevelop. Breakpoints, stepping, variables, watches, attaching to a process and launch profiles, with the shortcuts.
---

# Debugging

This page uses a small program. To follow along, create a console app as in [Your first project](first-project.md), and
replace the contents of `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Learn C#](walkthroughs/learn-csharp.md), [Your first console program](walkthroughs/first-console-program.md), [Write a TypeScript program](walkthroughs/first-node-program.md), [Advanced debugging](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Stop at a line {#stop-at-a-line}

1. Click in the margin at the left of `total += i;`, or put the caret on the line and press F9. A red mark shows the
   breakpoint.
2. Press F5. The program starts and stops before it runs that line.
3. Look at the **Local variables** pad: `total` is 0 and `i` is 1.
   ![The program is stopped at the breakpoint, and the pad shows the variables](images/debugging.png)

4. Press F10 to run the line. `total` becomes 1.
5. Press F5 to continue until the breakpoint is reached again, or Shift+F5 to end the program.

## Commands {#commands}

| To do this | Command | Shortcut |
|---|---|---|
| Start in the debugger | **Debug > Run** | F5 |
| Start without the debugger | **Debug > Run without debugger** | Ctrl+F5 (Alt+F5 on macOS) |
| Set or remove a breakpoint | **Debug > Toggle Breakpoint** | F9 |
| Run the line | **Debug > Step over** | F10 |
| Go into the method it calls | **Debug > Step into** | F11 |
| Finish the method and stop in its caller | **Debug > Step out** | Shift+F11 |
| Run to the next breakpoint | **Debug > Continue debugging** | F5 |
| Stop a running program where it is | **Debug > Break** | |
| End the program | **Debug > Stop process** | Shift+F5 |
| End debugging and let the program run on | **Debug > Detach** | |

While the program is stopped, the context menu of the editor also has **Run to cursor** and **Set current statement**.

From 6.0.1, Ctrl+F10 (Cmd+F10 on macOS) runs to the line of the caret while you debug. Also from 6.0.1, documents in windows of their own and tab groups stay
where they are when debugging starts or ends, and the keyboard goes back to the document.

## Breakpoints that do more {#breakpoints-that-do-more}

Right-click a breakpoint to change when it stops:

- **Conditional**: only if an expression is true, such as `i == 2`.
- **Hit Count**: only when the line has been reached a number of times. Write `5`, `>=5`, or `%3` for every third time.
- **Log**: do not stop, but write a message to the output.

The **Breakpoints** pad lists all breakpoints. You can disable one there without losing it.

## Look at the program {#look-at-the-program}

These pads are in the **View > Debug** menu:

| Pad | Shows |
|---|---|
| **Local variables** | The variables of the current method |
| **Watch** | Expressions that you enter |
| **Callstack** | The calls that led to the current line; double-click one to go to it |
| **Threads** | The threads of the program |
| **Console** | Evaluates an expression that you type |
| **Loaded modules** | The assemblies that are loaded |

## Choose what F5 starts {#choose-what-f5-starts}

F5 starts the startup project, which you set with **Project > Set as StartUp Project**. The list on the Debug toolbar has the
profiles from its `Properties/launchSettings.json`, which set arguments, environment variables and URLs. For a project that
targets several platforms, it also decides which one runs.

A folder that you [open without a solution](projects.md#open-a-folder) can be debugged through its
`.vscode/launch.json`. I tried one `node` configuration: the toolbar's **Run** button started the program with its `args`
and stopped at a breakpoint. This needs Node.js. Other configuration types were not tried.

## Debug something that already runs {#debug-something-that-already-runs}

**Debug > Attach to Process** connects the debugger to a running .NET program. **Debug > Debug executable** starts a program
that is not part of the solution. You can also attach while you already debug a program.

To end debugging, choose one of these:

| Command | A program that you attached to | A program that OpenDevelop started |
|---|---|---|
| **Debug > Stop process** | Runs on | Ends |
| **Debug > Detach** | Runs on | Runs on |

Both act on all programs that you debug. An attached program also runs on when you close OpenDevelop. I tried the two commands on macOS with
console apps, not on Windows or Linux, and I did not try closing OpenDevelop.

**Debug > Reattach to Process** attaches again to the last program, also when it was started again in the meantime. I tried it with a
console app on macOS.

## Debug several programs {#debug-several-programs}

The debugger can debug more than one program at a time, for example several [startup projects](projects.md#the-startup-project),
the services of an [Aspire](aspire.md) app, or a process that you attach to while you debug. When one program stops, the others are paused as well, and **Continue** runs them all on. To let the others run, clear
**Break all programs when one of them stops** in **Tools > Options > Debugging**. I did not try this pause.

The debugger pads, **Continue** and the step commands follow one program. To choose it, use the list of processes on the
Debug toolbar, or double-click it in the **Processes** window. If another program stops while you look at a stopped one, the
IDE shows it after you continue.

**Stop** ends debugging of all of them. Those that you attached to run on.

I tried two startup projects and two services of an Aspire app on macOS with Apple silicon, through the IDE's automation:
both programs were listed, each could be chosen, and **Stop** ended them. I also attached to a second program: **Stop** ended the started one, and the attached one ran on. I did not try another program stopping while
you look at one.

## Step into a package {#step-into-a-package}

The debugger can open the source of a NuGet package through SourceLink, when the package records where its
source is. The source is downloaded when you step into the package or select one of its frames. I have not tried this.

## Debug code that has no source {#decompiled-code}

You can debug a library without its source code. OpenDevelop decompiles it to C#.

1. Pause the program, for example at a breakpoint.
2. The **Callstack** window leaves out the frames of libraries. Right-click in it and choose **Show External Code**.
   The decompiled frame in which the program stopped is always in the list.
3. Double-click a frame of the library. The decompiled file opens at the statement that runs.
4. Set breakpoints in that file, look at the local variables, or step.

The tab has a lock and **[decompiled]** after the name, and the library appears in the **Projects** pad. You can read the code but not
change it. The breakpoints are also hit when you start the program again. When the debugger finds the original symbols and source of the
library, it shows those and does not decompile.

You can also right-click a library in the **Loaded modules** window and choose **Open Decompiled Code**. See
[Read an assembly without its source](assemblies.md).

**Step Into** goes into the code of a library only when **Use 'Just My Code' feature for stepping** is off in **Tools >
Options > Debugging**. It is on by default, and then **Step Into** stays in your own code. With the option off, the debugger also stops in small helpers of .NET; **Step Out** brings you back.

A large library takes time at the first use: the core library of .NET took 20 to 25 seconds on my computer, and over two minutes in a slow
virtual machine. The status bar shows the progress, and **Cancel** stops it. The code is then not available until you start debugging again.

If no code opens:

- **Decompile code without symbols while debugging** may be off in **Tools > Options > Decompiler**. The status bar then says so.
- Some libraries have no debug directory entry, and OpenDevelop cannot make symbols for them. The **Output** pad says so.

I tried this on macOS and Linux, and the developers tried it on Windows, with libraries of .NET and Newtonsoft.Json.

## Debug C# and C++ together {#native-code}

On Windows x64, one debugging session can cover a C# program and the C++ libraries that it calls.

1. Build the C++ library with debug information, and keep its `.pdb` file.
2. Open the options of the C# project with **Project > Project Options**. On the **Debug** page, select **Debug native code too (C++, on Windows x64)**.
   It is off by default.
3. Set breakpoints in the `.cs` and `.cpp` files, and press F5.

The **Callstack** window then shows the calls of both languages in one list. The local variables and parameters of C++ functions are shown with their structures, and **Step into**,
**Step over** and **Step out** go from C# into C++ and back.

The option is the property `EnableUnmanagedDebugging` of the project. To switch it on for one launch profile only, write this in `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

What it does not do:

- It works on Windows x64 only. On other systems, only the C# code is debugged.
- It is for programs that you start with F5, not for **Attach to Process**.
- You can look at the values of C++ variables, but not change them. A watch can only name variables, members and elements, such as `a.b->c[1]`.
- A breakpoint in C++ code cannot have a condition.
- Hot Reload is off. The **Debug** output says so.
- The program ends when you stop debugging. You cannot detach from it.
- C++ code without symbols has no source to stop in.

C++/CLI libraries, which are built with `/clr`, do not need the option: their managed code is debugged like C#.

The developers tried this in the IDE on Windows x64, with a test version of 6.0.0 and the debugger that comes with it. I have not tried it.

To open and build the C++ library in OpenDevelop too, see [C++ projects](cpp-projects.md).

## Change code while it runs {#change-code-while-it-runs}

**Debug > Start Hot Reload** starts the program with Hot Reload, if the kind of project supports it. Edit the code, then
choose **Debug > Apply Hot Reload Changes**. **Tools > Options > Debugging > General** can apply changes each time you save.
Hot Reload is off while you [debug C++ code too](#native-code).

C# Hot Reload also works after **Debug > Attach to Process** if the program was started with the environment variable
`DOTNET_MODIFIABLE_ASSEMBLIES=debug` and is the build in the output folder of your project. I tried it
on macOS with a console app: a change that was not saved was applied. It has not run on Linux. When the program cannot take edits, for example because
the variable is missing, the **Debug** output has a line that starts with "No Hot Reload:" and gives the reason. For containers, see [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## More windows and commands {#more-debugger-windows}

I tried this part on a test version of 6.0.0 on macOS with Apple silicon, with a small console
app, through the IDE's automation. What I did not try is marked. The project's own tests of these features run on Windows and macOS. On Linux, only basic
debugging is checked.

**More windows.** **Autos**, **Parallel Stacks**, **Memory**, **Registers** and **Disassembly** are new. **QuickWatch**
(Shift+F9) evaluates an expression and follows it while you step. In the **Threads** window you can freeze and switch
threads, and flag the ones that you want to find again; I did not try flags.

- **Tasks** lists the unfinished tasks of the program: the `async` methods that wait at an `await`, and the tasks that a thread runs. The list at the top of
  **Parallel Stacks** switches between threads and tasks.
- **Parallel Watch** shows the values of your expressions in every call of the current method, on all threads.
- **Stack Trace Explorer** takes a stack trace that you paste, for example from a log. Double-click a line to go to its code in the
  open solution. A path from another computer is matched by the name of the file.
- **Live Visual Tree** and **Live Property Explorer** show the elements of a running WPF program and their properties. Start the program with
  Hot Reload. **Select Element** lets you click an element in the program to find it in the tree, and you can change a local value there. While the
  program is paused, they show nothing new. I did not try these two.

  From 6.0.1, when you point at the Hot Reload badge in the title bar of the running program, it shows two buttons for them.
  **Live Visual Tree** brings the IDE to the front with that window, and **Select Element** starts or ends picking an element.

The **Registers** window also has the vector and floating point control registers: `V0` to `V31` on ARM64, and `XMM0` to `XMM15` on
x64. A 32-bit x86 program has none. They show only while the top frame of the call stack is selected. The tooltip of a vector register reads it as
doubles, floats and integers. I saw `V0` to `V31` on macOS with Apple silicon; x64 was not tried.

**Console programs in the Terminal.** A console program that you debug runs in the **Terminal** pad, where you can type its input. The pad stays in
front while you debug and after the program ends. To have the output in the **Debug** output instead, turn off **Run console programs in the Terminal window, which
takes their input** in **Tools > Options > Debugging**. If the program
could not be started, the **Debug** output comes to the front instead, with the reason. I did not try a program
that cannot be started.

On macOS and Linux, a console program that you start without the debugger (Ctrl+F5, on macOS Alt+F5) runs in the **Terminal** pad too, under the same
option. On Windows it keeps a console window of its own. **Stop process** (Shift+F5) is not available for such a
program: press Ctrl+C in its tab, or close the tab.

**Change a value.** In the **Local variables** window, give a local a new value. You can also change the members and array
elements of an expanded value there. Changing them in **Watch**, **QuickWatch** and the tooltip was not tried.

**Find a value.** **Local variables**, **Autos** and **Watch** have a search bar that looks for a name, a value or a type, also inside expanded values.
It is hidden until you want it: press Ctrl+F (Cmd+F on macOS) in the pad, or choose **Find** in the menu of a right-click beside the rows. Escape closes it and shows all values again.
**Show values in hexadecimal** in the context menu of a value changes how all numbers are shown.

**Collections.** The visualizer of a list or an array shows one row for each item and one column for each of its members. You can filter
and sort the rows and export them to a CSV file. I did not try this.

**Breakpoints that do more.** Right-click a breakpoint to make it **Temporary**, so that it is removed once it stops the program, to limit it to a thread
or process with **Filter**, or to let it **Wait for** another breakpoint. Give breakpoints **Labels** to group them in the **Breakpoints** window.
The check box of a group turns all of its breakpoints on or off. **Export Breakpoints** and **Import Breakpoints** save them to a file and
read them back. I did not try **Filter** and **Wait for**.

**Move through the program.** **Force Run to Cursor** goes to the line of the caret and ignores breakpoints on the way. **Show Next Statement** goes back to the
statement that runs next, after you looked at other code. The **Debug** toolbar lists the threads and the stack frames while the program is paused. I tried only the first of these three.

**A second instance.** **Debug > Start New Instance** in the context menu of a project starts it again beside the programs that you already debug.

**Source generators.** A generator or analyzer project with a `DebugRoslynComponent` launch profile starts with F5, and
breakpoints in it are hit. I did not try this.

**Breakpoints and stepping.** A function breakpoint stops in a method by its name: **Debug > New Function Breakpoint**. A
snapshot point records the variables without stopping the program, in the **Snapshots** window. **Debug > Step Into Specific**
lists the calls on the line, and you choose the one to step into. **Run to Click** shows an arrow beside a line while the
program is paused, and a click runs to it. The option that keeps the other threads suspended while you step was not tried.

**In the editor.** While the program is paused, the values of the variables appear in small coloured bubbles after the lines that use
them: blue-grey for a value, orange for one that changed since the last stop, and light green for the time a step took. A value that
does not fit into the editor's width is shortened or left out, so a wider editor shows more. To turn the values off, clear **Show the
variables' values at the end of each line while debugging** in **Tools > Options > Debugging**.

PerfTips show how long a step took, and a data tip can be pinned to its line. JSON strings have a visualizer
that shows them as a tree. The ones for HTML and images were not tried.

**Exceptions.** When an exception stops the program, a card under the line shows its type and message, instead of a prompt.

**Libraries.** The debugger looks for the original symbols of a library in your symbol folders and, when you turn it on,
on symbol servers. It shows the original source before it falls back to [decompiling](#decompiled-code). I tried this
with Newtonsoft.Json. Source that a PDB embeds is shown too; that was not tried.

**Memory dumps.** **Debug > Debug Memory Dump** opens a dump file, so that you can read its threads, stacks and variables.
The dump must come from the same operating system and architecture as the IDE. I opened a dump that the .NET runtime wrote when a
program crashed (`DOTNET_DbgEnableMiniDump=1`), and one that I saved at a breakpoint with **Debug > Save Dump As**.

**Just My Code.** The option in **Tools > Options > Debugging** is on at first. With
the option off, **Step Into** goes [into libraries](#decompiled-code).

## If a breakpoint is not hit {#if-a-breakpoint-is-not-hit}

- Build the Debug configuration. Release code is optimized, so a line may no longer exist on its own.
- Build again if the code changed since the last build.
