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

## Edit a form or window

These steps were tried with LibreWinForms and LibreWPF on macOS. The steps for Microsoft's designers on Windows were not tried.

1. Show the **Tools** pad. It lists the controls that you can add. Both WPF and Windows Forms controls are listed, in two
   groups. Type in the box at the top to narrow the list.
2. Drag a control from the pad onto the design. The control appears where you drop it and is selected. In a form, the
   designer adds a field and the code that creates the control. In a WPF window, it adds an element to the XAML.
3. Click a control in the design to select it. The **Properties** pad shows its properties. Change a value, such as `Text` of a
   button in a form or `Content` of a button in a window, and the code changes with it.
4. Press the lightning button in the Properties pad to list the events of the control. Choose an event, such as `Click`, and
   the designer adds a handler and connects it. In a WPF window it adds `Click="Button_Click"` to the XAML and an empty
   `Button_Click` method to `MainWindow.xaml.cs`. In a form it adds a line such as `button1.Click += ClearClicked;`.
5. Save the file. The changes are in the source files, so you can read them in the **Source** or **XAML** tab.

![A form with a new button selected and its properties](images/designer-properties.png)

A button that you drop in a WPF window gets a width and a height of 75, set in the XAML. Change them in the Properties pad
or delete them in the XAML.

## If the design view is empty

Build the solution first. The designer loads the program that the build made, so a project that has never been built has
nothing to show.
