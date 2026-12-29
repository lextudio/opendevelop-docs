<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Learn Visual Basic

Write a small program, watch it at work, and give the next one a window.

This is the walkthrough **Learn Visual Basic** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Create a console program {#create}

Choose Console App, set the language to VB, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Write your first lines {#write}

Open Program.vb from the Projects pad and replace its text with these lines:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Run the program {#run}

Press F5. The program asks for your name in the Terminal pad. Click there, type your name and press Enter.

Button in the IDE: **Start Debugging**

## 4. Repeat something {#loop}

Add a loop above End Sub and press F5 again:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Change the 3 to another number and see what happens. Then mark this step as done.

## 5. Watch the program at work {#breakpoint}

Click in the margin to the left of the line in the loop to set a breakpoint, and press F5. The program stops there. Point at i or name to see its value, and press F5 to continue.

## 6. Create a program with a window {#window}

Stop the program with Shift+F5. Then create another solution: choose OpenAvalon Windows Forms App and the language VB. It runs on Windows, macOS and Linux.

Button in the IDE: **New Solution**

## 7. Let a button do something {#button}

Open Form1.vb and drag a Button from the Toolbox pad to the form. Double-click it: the editor opens the method for its click. Write this line above End Sub, press F5 and click your button:

```vb
        MessageBox.Show("Hello!")
```

## 8. Go on learning {#more}

The manual says more about Visual Basic with WPF and Windows Forms.

[Open the manual](../vb-fsharp-desktop.md)

## Read more {#read-more}

- [Your first project](../first-project.md)
