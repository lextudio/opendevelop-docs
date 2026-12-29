<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Write a simple add-in

Add a command of your own to the Tools menu of OpenDevelop.

This is the walkthrough **Write a simple add-in** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create the add-in project {#create}

Choose OpenDevelop Extension, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Look at the command {#look}

Open HelloCommand.cs from the Projects pad. \[Contribution\] tells the build that the class adds something to the IDE. CommandConfiguration has the name of the command and its menu. ExecuteCommandAsync runs when the user chooses it.

## 3. Change the message {#change}

In ExecuteCommandAsync, replace "Hello from" with a text of your own.

## 4. Try the add-in {#run}

Press F5. A second OpenDevelop starts with your add-in and with settings of its own. Choose your command in its Tools menu.

Button in the IDE: **Start Debugging**

## 5. Debug the add-in {#breakpoint}

Click in the margin to the left of the line that begins with "string document" to set a breakpoint, and choose your command in the second OpenDevelop again. The first one shows where it stopped.

## 6. Go on {#more}

The guide shows how to add tool windows, options, editor functions and texts in several languages, and how to publish your add-in.

[Open the guide](../../extensibility/getting-started.md)
