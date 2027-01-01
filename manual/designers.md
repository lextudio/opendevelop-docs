# Visual designers

A designer shows a window or a form as it looks, next to its code. OpenDevelop has one for XAML files of WPF programs and one
for Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](walkthroughs/first-wpf-program.md), [Show data in a WPF window](walkthroughs/wpf-data-and-styles.md), [Your first Windows Forms program](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## The design view {#the-design-view}

When you open a `.xaml` file, or the main file of a form, the editor shows two parts: the design above and the code below.
The tabs under the design switch between the two views. A line above the tabs says which designer drew the picture, such as "Rendered by OpenAvalon design host".

![The design view of a window, with its XAML below](images/designer.png)

The toolbar above the design has the zoom of the picture. Choose **Properties** in the **View** menu to see the properties of the selected element. **View > Outline** shows the elements as a tree.

### Give one part more room {#split-bar}

The bar with the tabs lies between the design and the code. Drag it to make one of the two parts larger. Its buttons swap the two parts, move the second one to a window of its own,
put them side by side or above each other, and fold the second one away. I have not tried this yet.

### Type XAML beside the design {#live-design}

The design of a WPF window follows the XAML that you type below it, about half a second after the last key. A change in the design shows in the XAML at once.
An open design also shows changed controls after a build.

While the XAML has an error, the last complete design stays, and the status line says what is wrong. You cannot change anything in the design until the XAML is right again. The file
keeps what you typed.

I have not tried this yet.

::: warning Update from 6.0.0
In 6.0.0, text that you type after a click on the **Design** tab can be missing from the saved file. Version 6.0.1 repairs this. See [Updates](installation.md#updates).
:::

## WPF programs {#wpf-programs}

On Windows, a program that uses Microsoft WPF is drawn by Microsoft's own design host. On macOS and Linux that host does not
exist, so the design view says that the project uses Microsoft WPF, which runs only on Windows. A program that uses OpenAvalon is
drawn on every system. See [Migrating a WPF or Windows Forms program](../ui-framework/migrating.md) and
[Your first OpenAvalon program](../ui-framework/first-program.md).

## Windows Forms programs {#windows-forms-programs}

A form is drawn by the design host of OpenAvalon. The tabs are **Design** and **Source**. See
[Migrating a WPF or Windows Forms program](../ui-framework/migrating.md#windows-forms) for a form that was made for Microsoft's Windows Forms.

## Edit a window or a form {#edit-a-window-or-a-form}

OpenDevelop is itself an OpenAvalon program, and OpenAvalon is the designer that works on every system. These steps were tried
with an OpenAvalon window; the Windows Forms differences follow. The designers of Microsoft WPF and Microsoft Windows Forms,
which exist only on Windows, were not tried.

1. Show the **Toolbox** pad. It lists the controls that you can add, in the groups of Visual Studio: **Common WPF Controls** and **All WPF Controls** for a WPF
   window. The controls of your own project and of its references come first. Scroll the list, or type in the box at the top to narrow it.
2. Drag a control from the pad onto the design. The designer adds an element to the XAML and selects it. There are [other ways](#place-a-control).
3. Click an element in the design to select it, or choose it in **View > Outline**. The **Properties** pad shows its
   properties. Change one, such as `Content` of a button, and the XAML changes with it.
   A click on the title bar of the drawn window selects the window itself, and a click beside the design selects nothing.
4. Press the lightning button in the Properties pad to list the events of the element. Double-click the name `Click`, and the designer adds
   `Click="Button_Click"` to the XAML and an empty `Button_Click` method to `MainWindow.xaml.cs`, and opens the method. To choose
   [the name yourself](#event-names), type it beside the event and press Enter.
5. Save the file. The changes are in the source files, so you can read them in the **XAML** tab.

From OpenDevelop 6.0.2, a side of the selected element that is not anchored shows its distance to the edge of the container or
Grid cell, in gray.

![The Toolbox pad next to an OpenAvalon window](images/designer-tools.png)

A new control has a size that fits its type: a button is 75 wide and 23 high, set in the XAML. A label or a check box has no size there and is
as large as its text. I tried this in a test version of 6.0.0 on macOS, also with a text box and a list box, through the IDE's automation.

<a id="place-a-control"></a>**Other ways to add a control.** Select the control in the Toolbox pad, then click in the design to place it with its usual size, or draw its rectangle
with the mouse. Esc gives the choice up. A double click or Enter in the Toolbox pad adds it to the selected container. All of this works for a form too. I have not tried it yet.

**Easier values in the Properties pad.** This is for WPF windows. I tried it on
a test version of 6.0.0 on macOS with Apple silicon, through the IDE's automation.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations`, and properties that can also be empty, such as `IsChecked` of a check box, have a
  drop-down with the known values. You can still type a value, such as `450` for a weight. `TextDecorations` could not be edited before.
- `FontFamily` lists the installed fonts, each written in its own letters. The entries of `TextDecorations` show their lines.
- `RowDefinitions` and `ColumnDefinitions` of a `Grid` show the sizes as text, such as `40, *, Auto`, and you can type there. The button beside it
  opens one line for each row or column, with its number, its unit and its size now, and buttons to insert and delete. When you insert or delete a row
  or column, the controls in the other ones stay where they were. One **Undo** takes back one change. When a size is bound to data, or all sizes are written in one
  attribute such as `RowDefinitions="40,*"`, you can only change them in the XAML. I did not try
  these two cases. This editor was checked only on macOS.

**The Edit menu.** **Cut**, **Copy**, **Paste**, **Delete**, **Undo** and **Redo** work in the design too, from the menu and with their keys.
From 6.0.1, they also work right after a click on the **Design** tab and from the **Outline** pad. Shift+click or Ctrl+click adds an element to
the selection, or takes it out.

### Name an event handler yourself {#event-names}

A name that you type beside an event in the Properties pad gets its method too.

- Press Enter, and the designer adds the method. You stay in the pad. If the class already has a method with this name, the designer uses that one.
- A name that a method cannot have, such as `class`, is refused, and the pad shows the old name again.
- Clear the name to remove the handler from the element. The method stays in your code.
- The arrow beside the name lists the methods that fit the event. Choose one to use it. This works in C# and Visual Basic, not in F#. F4 opens the list from the keyboard.

In a WPF window, one **Undo** takes back the name and the new method together. I tried this in C#, Visual Basic and [F#](vb-fsharp-desktop.md#events-in-an-f-window) windows and in a
C# form. In C#, I also tried the name of a method that already existed, and the list in a window and in a form.

### Move and resize on a raster {#raster}

An element of a WPF window that you move or resize snaps to a raster of 8, and the raster shows in the design until you let go. If you chose something else in an older version, your choice stays.

The toolbar above the design has a button that turns the snapping off, a list with other widths, and a button that hides the raster while you drag.
Another button turns the guides to other elements on and off.

A form snaps to lines at the other controls at first, and shows no raster then. To use a raster, choose **Snap to Grid** for **Align Mode** in the grid options under
**Tools > Options > Windows Forms Designer**. I did not try this setting.

I tried moving and resizing a button in a WPF window, and resizing one in a form with the first settings.

### Set the font in one place {#font-area}

The Properties pad has the family, the size and the styles of the selected element's font together in one place. For a WPF element it is in the category **Text**, and for a Windows Forms control in **Appearance**.

- Choose a family from the list, or type its name.
- Choose or type a size. A number alone is in pixels in WPF. For a Windows Forms control it keeps the unit that the font has, at first points. You can type the unit too, such as `18pt` or `20px`.
  WPF windows store pixels, so `18pt` becomes `24`.
- Buttons turn bold, italic and underline on and off. A Windows Forms control also has one for strikeout.

A text that is not a size changes nothing. One **Undo** takes back one change. You can still show the single properties, such as `FontWeight`, for
values that the buttons do not have. You see only the single properties while you search in the pad or sort it by name.

I tried this with a text block, a button and a label, in WPF and Windows Forms projects with OpenAvalon, with a test version of 6.0.0 on macOS with Apple silicon, through the IDE's
automation. The OpenDevelop developers tried it on Windows. I did not try the list of families, or several elements selected together.

### Set size, position and margins in one place {#layout-area}

The first lines of the category **Layout** set the layout of the selected element, for WPF elements and for Windows Forms controls.

| Line | WPF | Windows Forms |
|---|---|---|
| Size | A box each for the width and the height. An empty box means `Auto` | One box with the width and the height |
| Position | | `Location`, one box with X and Y |
| Alignment | Four buttons each for `HorizontalAlignment` and `VerticalAlignment`. Click the active one to go back to the default | |
| `Margin`, `Padding` | One box with the whole value: left, top, right, bottom | The same |

- Press Enter or leave the line to set a value. Esc brings back the old one. The numbers of a line are set together.
- To set all four sides at once, type them in the box, such as `8,4` for left and right, then top and bottom.
- The button beside a value with several numbers unfolds a box for each side. I have not tried this.
- Windows Forms takes only whole numbers here. What is not a number changes nothing.
- The mark at the end of a line shows that the element itself sets the value. Click it to go back to the default.
- The button **...** in the first line shows the single properties too.

The boxes for a width, a height or a font size in a WPF window have arrows and take a word or a unit, such as `Auto` or `2in`. A wrong value gets a red frame with the reason while you type. I have not tried this yet.

`BorderThickness` and `CornerRadius` in a WPF window have the same box in their own rows. The corners go clockwise from the top left. A value that is not four numbers, such as a binding, is shown as text.

### Choose colors and brushes {#brush-area}

Click the color of a property such as `Background` or `BackColor` in the Properties pad. An editor opens below the row, and every
change shows in the design at once. Click the color again, or the cross, to close it.

For a WPF element the editor has these tabs:

- **No brush** removes the brush.
- **Solid color** has a field to pick from, and boxes for the numbers of the color.
- **Gradient** has a bar with the colors of the gradient, and a small pointer below the bar for each color. Click the bar to add a color. Drag its pointer
  to move it, or drag the pointer down and let go to remove the color. Choose **Linear** or **Radial** above the bar. The buttons beside them
  reverse the gradient or go to the color before or after.
- **Image** fills the property with a picture.
- **Resources** has the brushes of the window's resources and the system colors.

A Windows Forms control has only **Solid color** and **Resources**. The second one lists the colors with a name, such as `Highlight`.

In a box, Esc takes back what you typed, and after Enter you stay in the box.

While you search in the pad, the editor still opens below the row. While you sort the pad by name, it opens in a window of its own. In both cases the lines for layout are single properties again.

One **Undo** takes back one change of either editor. I tried the lines for layout, an earlier design of the boxes for the four sides, the solid color and the gradient with a button and a border in WPF, and the
lines for layout and a color with a button in Windows Forms. This was in projects with OpenAvalon, with a test version of 6.0.0 on macOS with Apple silicon, through the IDE's automation. I did not try the
image, dragging in the gradient bar, or several elements selected together.

### Show sample values in a WPF window {#design-data}

Text that comes from a data binding is empty in the design, because the program is not running. The designer shows the
values that you write with the prefix `d:`. The program ignores them.

```xml
<Window x:Class="Sample.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
        xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:local="clr-namespace:Sample"
        mc:Ignorable="d"
        d:DataContext="{d:DesignInstance Type=local:Person, IsDesignTimeCreatable=True}">
  <StackPanel>
    <TextBlock Text="{Binding Name}" />
    <TextBlock d:Text="A sample text" />
    <ListBox d:ItemsSource="{d:SampleData ItemCount=5}" />
  </StackPanel>
</Window>
```

- `d:DataContext` with `d:DesignInstance` gives the bindings an object. With `IsDesignTimeCreatable=True` the designer creates a `Person` and
  shows its values. Without it, the bound texts stay empty.
- `d:` before another property, such as `d:Text`, sets its value in the design only.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` fills a list with made-up items. They fit the bindings of the item template or of the columns.
- An element such as `<d:Button>` is in the design only.

A `ListBox`, `ListView` or `DataGrid` that you drag from the Toolbox pad gets sample data at once. To turn that off, clear
**Show sample data in new lists** in **Tools > Options > Text Editor > WPF Editor**.

### Change common properties at the element {#suggested-actions}

A selected element in a WPF window has a light bulb beside it. Click it, or press Ctrl+. (the period key).

- **Common Properties** has the properties that you change most, such as `Text`, `FontSize` and `Margin`. For a list, `ShowSampleData` turns the sample
  data on and off.
- **Binding** binds a property to data. Choose the property, type the path, such as `Name`, and choose **Bind**. **Remove** deletes the binding.

I tried the sample values and the light bulb in an OpenAvalon window, in a development build on macOS with Apple silicon, through the IDE's automation,
not with the mouse or the keyboard.

### Move a value to a resource {#convert-to-resource}

You can turn a value of an element into a resource of the page, and then use it for other elements too.

1. Select the element, for example a button with a red `Background`.
2. In the Properties pad, right-click the name of the property and choose **Convert to New Resource...**.
3. Type a name, such as `Accent`.

The designer moves the value to the resources of the window and refers to it:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

The command is there only when the element itself sets the property, and not for a binding or a value that is already a resource. The name must
be new. The resource goes into the file that you edit, not into `App.xaml`.

### Change the template of a control {#copy-template}

A template says how a control is drawn. You can start from the one that the control has now: right-click the control in the
design and choose **Edit Template > Edit a Copy**. The designer writes the template to the resources of the window, with the brushes and styles
that it uses, and sets the `Template` of the control. Then change it in the XAML.

This adds many lines: a button gets nine brushes and one template. The names have a number, such as `ButtonTemplate1`. The designer refuses
templates that come from `App.xaml`, from another resource file or from a control library.

One **Undo** takes back either command. I tried both in an OpenAvalon window, with a test version of 6.0.0 on macOS with Apple silicon, through the
IDE's automation. The templates were those of a button, a check box, an editable combo box and a slider, and the program still built. I did not
try Microsoft WPF, and not the cases that the designer refuses for a template.

### Windows Forms {#windows-forms}

The steps are the same with a form. For a form, the Toolbox pad has the groups that Visual Studio has for Windows Forms, such as **Common Controls** and **Containers**. When you drop
a control of another project of the solution, the designer adds the project reference. I have not tried that. A dropped button becomes a
field `button1` and code that creates it. A changed `Text` becomes a line `button1.Text = "Clear";`, and an event becomes a
line such as `button1.Click += ClearClicked;`. These lines are in the `.Designer.cs` file of the form. In Visual Basic, the method gets
`Handles Button1.Click` instead of such a line; I have not tried that either. A change touches only its own
statements in `InitializeComponent`, and they are in the order that Visual Studio writes. I have not compared the result with Visual Studio.

A `Font` in the Properties pad opens into the list of installed fonts, the size and the styles, which are [always visible](#font-area). When a form names a font that is not installed on your computer,
the designer keeps that name. I did not try this.

You can edit the properties that a `ToolTip` or an `ErrorProvider` gives to the other controls. Select a control, and the Properties
pad shows them with the name of the component, for example **ToolTip on toolTip1**. An empty text removes the tooltip. I tried it for a button in a C#
project, in a development build on macOS with Apple silicon, through the IDE's automation. The OpenDevelop developers say that it also works in Visual
Basic projects.

**Images and texts of the project.** The designer shows an image, a text or a setting that the form takes from the resources or the
settings of the project, such as `Properties.Resources.logo`. You need not build the project first. To choose an image, select a control such as a
`PictureBox` and click **...** beside `Image` in the Properties pad. The menu lists the images of the project's resources. **From file...** puts
another image into the resources of the form, and **(none)** removes the image. If the project has no images, the button opens the file dialog
at once. I tried an image and a text in a C# project, in a test version of 6.0.0 on macOS, through the IDE's automation. I did not
try settings, **From file...** or Visual Basic.

![A form with a new button selected and its properties](images/designer-properties.png)

**Move, copy and paste.**

- Drop a control into any container, such as a cell of a `TableLayoutPanel` or a panel of a `SplitContainer`, or drag it from one container to another. The
  designer marks the place under the mouse.
- A pasted control keeps its size, and a copied container keeps what is in it. You can paste into another form too.
- **Paste** puts the copy into the container that you selected.

**Settings, formats and masks.** The row **(ApplicationSettings)** in the Properties pad binds a property to a setting of the project. The rows
`FormatString` of a list and `Mask` of a `MaskedTextBox` have a button that opens a dialog with the usual choices.

**Code that you changed by hand.** The designer may change or remove code in `InitializeComponent` that no designer writes, such as `#if` or a loop. Its status bar names the first such line. Keep code of your own in the constructor, after the call of `InitializeComponent`, or in another method.

I tried these in a test version of 6.0.0 on macOS with a C# form, through the IDE's automation: a button in a `Panel` and a check box in a `FlowLayoutPanel`, a copied panel with its button in another container,
the two dialogs, and the warning for an `#if`. I did not try dragging with the mouse, the other containers, pasting into another form, or **(ApplicationSettings)**.

**Changes from outside.** From 6.0.1, when another program changes the form, the design shows the change at once. While the code has a syntax
error, the last picture stays, dimmed, and the status bar names the file and the line. The design comes back when the code is right.

### Forms made for .NET Framework {#net-framework-forms}

.NET uses a larger default font than .NET Framework. A program therefore shows an older form larger than its code says, and the designer shows it in that size too. You see it in the code: `AutoScaleDimensions` is `6, 13` instead of `7, 15`.

- Opening the form does not change the file.
- Your first change writes the new sizes and positions of the whole form, and the status bar says so. Expect one large diff for each such form. One **Undo** takes everything back.
- These forms keep their numbers: localizable forms, forms derived from another form, forms with a font of their own, and all forms of a project for .NET Framework or with `ApplicationDefaultFont`.

This comes from the program code and its tests. I have not tried it in the IDE.

### Double-click a control {#double-click}

A double-click on a control in the design makes the handler of its default event, or finds it, and opens the code. In a form, this also works for a component
below the form, such as the `Tick` event of a `Timer`.

In a WPF window, a button gets `Click`, a list box `SelectionChanged`. The text of a `TextBlock`, a `Label`, a `TextBox` and a menu item is
edited in place instead. Change the text of a button in the Properties pad.

This comes from the source of the designers. I did not try it with the mouse.

### What was tried {#what-was-tried}

In both designers the drag and the click that selects were done with real pointer input. The property change and the event
were run through the IDE's automation actions, not with the mouse in the Properties pad.

## If the design view is empty {#if-the-design-view-is-empty}

Build the solution first. The designer loads the program that the build made, so a project that has never been built has
nothing to show.
