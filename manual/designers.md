# Visual designers

A designer shows a window or a form as it looks, next to its code. OpenDevelop has one for XAML files of WPF programs and one
for Windows Forms.

## The design view

When you open a `.xaml` file, or the main file of a form, the editor shows two parts: the design above and the code below.
The tabs under the design switch between the two views. A line above the tabs says which designer drew the picture, such as "Rendered by LibreWPF design host".

![The design view of a window, with its XAML below](images/designer.png)

The toolbar above the design has the zoom of the picture. Choose **Properties** in the **View** menu to see the properties of the selected element. **View > Outline** shows the elements as a tree.

## WPF programs

On Windows, a program that uses Microsoft WPF is drawn by Microsoft's own design host. On macOS and Linux that host does not
exist, so the design view says that the project uses Microsoft WPF, which runs only on Windows. A program that uses LibreWPF is
drawn on every system. See [Migrating a WPF or Windows Forms program](../ui-framework/migrating.md) and
[Your first LibreWPF program](../ui-framework/first-program.md).

## Windows Forms programs

A form is drawn by the LibreWinForms design host. The tabs are **Design** and **Source**. See
[Migrating a WPF or Windows Forms program](../ui-framework/migrating.md#windows-forms) for a form that was made for Microsoft's Windows Forms.

## If the design view is empty

Build the solution first. The designer loads the program that the build made, so a project that has never been built has
nothing to show.
