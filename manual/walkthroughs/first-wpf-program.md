<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Your first WPF program

Design a window, let a button do something, and debug it.

This is the walkthrough **Your first WPF program** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Create a WPF project {#create}

Choose a WPF application, enter a name and create the solution. OpenAvalon WPF Application runs on Windows, macOS and Linux.

Button in the IDE: **New Solution**

## 2. Design the window {#design}

Open MainWindow.xaml. Drag a Button from the Toolbox pad to the window, and change its Content in the Properties pad.

## 3. Let the button do something {#code}

Double-click the button in the designer. The editor opens its Click handler. Write this line into it:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Run the program {#run}

Press F5, and click your button in the window that opens.

Button in the IDE: **Start Debugging**

## 5. Stop at a breakpoint {#breakpoint}

Click in the margin to the left of the line with MessageBox.Show to set a breakpoint. Press F5 and click the button again: the program stops at this line. F5 continues, F10 goes to the next line.

## Read more {#read-more}

- [Visual designers](../designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../ui-framework/first-program.md)
