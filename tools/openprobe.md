# OpenProbe {#openprobe}

OpenProbe profiles .NET programs. It is the Profiler add-in of OpenDevelop on its own, without the IDE. Read
[Standalone tools](README.md) first for what state it is in: it was built and tried on macOS with Apple silicon only, and
nothing is downloadable yet.

## What you can do {#what-you-can-do}

- **Profile Program:** start a program, with its arguments and working directory, and record it from its first instruction.
  The program is an executable, an app host or a .NET `.dll`. Choose **CPU** or **allocation** profiling. The IDE has this
  command too now, under **Analysis > Profiler**.
- **Attach to a running process,** for CPU or allocation profiling.
- Use a **diagnostic port** to wait for a program that you start yourself.
- Take a **heap snapshot** or a **memory dump** of a process.
- Open `.nettrace`, `.gcdump` and dump files, and read them with Insights.

## What it does not have {#what-it-does-not-have}

Commands that need a project or the debugger are hidden in OpenProbe. In the IDE, **Profile Selected Tests** is an example.

## Not tried {#not-tried}

- Windows and Linux.
- This page does not say which programs and runtimes it can profile. I did not test that for this page.

## See also {#see-also}

- [Extra AddIns](../manual/extra-addins.md): the Profiler in the IDE, and what works there.
