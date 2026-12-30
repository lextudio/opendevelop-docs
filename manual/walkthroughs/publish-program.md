<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Publish an OpenAvalon app

Make a package of your program that others can install.

This is the walkthrough **Publish an OpenAvalon app** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Open or create the program {#create}

Open your OpenAvalon project, or choose File > New > Solution and then OpenAvalon WPF Application.

## 2. See that it works {#run}

Press F5 and try the program. Then close it.

## 3. Start the wizard {#wizard}

Select the project in the Projects pad and press this button, or right-click the project and choose Publish. Choose what others get: a .msix package is made on Windows, an .app or .dmg on macOS, a .deb package on Linux and macOS.

Button in the IDE: **Publish**

## 4. Describe the application {#about}

Enter the name, the application ID and the version. The ID stays the same for all versions, for example com.example.myapp. These values are saved in the project file. For a Linux package, enter the maintainer too.

## 5. Decide on the signature {#sign}

A signed package installs without a warning. For that you need a certificate for Windows, or a Developer ID of Apple for macOS. You can leave the signature out while you try the wizard.

## 6. Get the package {#result}

The last page builds the package. Show in Folder leads to the file. The page also shows the command, which you can use in your own scripts.

## 7. Try it on another computer {#try}

Install the package on a computer that has no .NET SDK. Before you publish again, raise the version.

## Read more {#read-more}

- [Publish a program](../publishing.md)
