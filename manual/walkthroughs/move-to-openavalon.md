<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Run a WPF or Windows Forms program on every system

Move a program from Microsoft's WPF or Windows Forms to OpenAvalon. For many programs, it is one line.

This is the walkthrough **Run a WPF or Windows Forms program on every system** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Prepare the program {#prepare}

Commit your work, so that you can go back. The project must be SDK-style and target .NET 10 or .NET 11. Upgrade an older program on Windows first, and check that it still works. Then mark this step as done.

## 2. Change one line {#line}

Open the solution. In the Projects pad, right-click the project and choose Edit Project File. Replace the first line with this one, change nothing else, and save the file:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.247">
```

## 3. Build it {#build}

Press Ctrl+Shift+B. The first build downloads OpenAvalon. Your XAML and code stay as they are. If the build reports an error, look it up in the guide of the last step. Then mark this step as done.

## 4. Look at the design {#design}

Open a window or a form. The design view shows it, also on macOS and Linux. Then mark this step as done.

## 5. Run the program {#run}

Press F5 and try each window. If you can, try the program on a second system too.

Button in the IDE: **Start Debugging**

## 6. Go on {#more}

The guide lists what needs more work, such as calls to Windows itself and controls of other companies.

[Open the guide](../../ui-framework/migrating.md)

## Read more {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
