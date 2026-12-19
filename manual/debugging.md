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

## Stop at a line

1. Click in the margin at the left of `total += i;`, or put the caret on the line and press F7. A red mark shows the
   breakpoint.
2. Press F5. The program starts and stops before it runs that line.
3. Look at the **Local variables** pad: `total` is 0 and `i` is 1.
   ![The program is stopped at the breakpoint, and the pad shows the variables](images/debugging.png)

4. Press F10 to run the line. `total` becomes 1.
5. Press F5 to continue until the breakpoint is reached again, or Shift+F5 to end the program.

## Commands

| To do this | Command | Shortcut |
|---|---|---|
| Start in the debugger | **Debug > Run** | F5 |
| Start without the debugger | **Debug > Run without debugger** | Ctrl+F5 |
| Set or remove a breakpoint | **Debug > Toggle Breakpoint** | F7 |
| Run the line | **Debug > Step over** | F10 |
| Go into the method it calls | **Debug > Step into** | F11 |
| Finish the method and stop in its caller | **Debug > Step out** | Shift+F11 |
| Run to the next breakpoint | **Debug > Continue debugging** | F5 |
| Stop a running program where it is | **Debug > Break** | |
| End the program | **Debug > Stop process** | Shift+F5 |

While the program is stopped, the context menu of the editor also has **Run to cursor** and **Set current statement**.

## Breakpoints that do more

Right-click a breakpoint to change when it stops:

- **Conditional**: only if an expression is true, such as `i == 2`.
- **Hit Count**: only when the line has been reached a number of times. Write `5`, `>=5`, or `%3` for every third time.
- **Log**: do not stop, but write a message to the output.

The **Breakpoints** pad lists all breakpoints. You can disable one there without losing it.

## Look at the program

These pads are in the **View > Debug** menu:

| Pad | Shows |
|---|---|
| **Local variables** | The variables of the current method |
| **Watch** | Expressions that you enter |
| **Callstack** | The calls that led to the current line; double-click one to go to it |
| **Threads** | The threads of the program |
| **Console** | Evaluates an expression that you type |
| **Loaded modules** | The assemblies that are loaded |

## Choose what F5 starts

F5 starts the startup project, which you set with **Project > Set as StartUp Project**. The list on the Debug toolbar has the
profiles from its `Properties/launchSettings.json`, which set arguments, environment variables and URLs. For a project that
targets several platforms, it also decides which one runs.

From 6.0.0 RC6 a folder that you [open without a solution](projects.md#open-a-folder) can be debugged through its
`.vscode/launch.json`. I tried one `node` configuration: the toolbar's **Run** button started the program with its `args`
and stopped at a breakpoint. This needs Node.js. Other configuration types were not tried.

## Debug something that already runs

**Debug > Attach to Process** connects the debugger to a running .NET program. **Debug > Debug executable** starts a program
that is not part of the solution. From 6.0.0 RC5 you can also attach while you already debug a program.

## Debug several programs

From 6.0.0 RC5.

The debugger can debug more than one program at a time, for example several [startup projects](projects.md#the-startup-project),
the services of an [Aspire](aspire.md) app, or a process that you attach to while you debug. When one program stops, the others keep running.

The debugger pads, **Continue** and the step commands follow one program. To choose it, use the list of processes on the
Debug toolbar, or double-click it in the **Processes** window. If another program stops while you look at a stopped one, the
IDE shows it after you continue.

**Stop** ends all of them.

I tried two startup projects and two services of an Aspire app on macOS with Apple silicon, through the IDE's automation:
both programs were listed, each could be chosen, and **Stop** ended them. I did not try attaching a second program or
another program stopping while you look at one.

## Step into a package

From 6.0.0 RC3 the debugger can open the source of a NuGet package through SourceLink, when the package records where its
source is. The source is downloaded when you step into the package or select one of its frames. I have not tried this.

## Change code while it runs

**Debug > Start Hot Reload** starts the program with Hot Reload, if the kind of project supports it. Edit the code, then
choose **Debug > Apply Hot Reload Changes**. **Tools > Options > Debugging > General** can apply changes each time you save.

## If a breakpoint is not hit

- Build the Debug configuration. Release code is optimized, so a line may no longer exist on its own.
- Build again if the code changed since the last build.
