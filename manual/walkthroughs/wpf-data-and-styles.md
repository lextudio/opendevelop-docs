<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Show data in a WPF window

Bind controls to data, give them a common look, and show a list.

This is the walkthrough **Show data in a WPF window** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a WPF project {#create}

Choose a WPF application, enter a name and create the solution. OpenAvalon WPF Application runs on Windows, macOS and Linux.

Button in the IDE: **New Solution**

## 2. Bind one control to another {#bind}

Open MainWindow.xaml and write these lines between \<Grid> and \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

A binding connects a property with data; here, the text follows what somebody types in the box above.

## 3. Give all texts the same look {#style}

Add these lines above \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

A style without a name counts for every TextBlock you put in the window. The list you add later has a template of its own, and the style does not reach into it. The design view shows the change at once.

Then mark this step as done.

## 4. Give the window some data {#data}

Open the code of the window. In C#, add the lines below InitializeComponent; in Visual Basic, add them inside the class.

C#:

```csharp
DataContext = new[] {
    new { Name = "Basil", Height = 40 },
    new { Name = "Mint", Height = 60 }
};
```

Visual Basic:

```vb
Public Sub New()
    InitializeComponent()
    DataContext = {
        New With {.Name = "Basil", .Height = 40},
        New With {.Name = "Mint", .Height = 60}
    }
End Sub
```

The controls of a window look for their data in its DataContext.

Then mark this step as done.

## 5. Show it in a list {#list}

In MainWindow.xaml, add these lines above \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

The template says how one item looks. The list is empty in the designer, because the program is not running.

Then mark this step as done.

## 6. Turn on the XAML source generator {#generator}

The next two steps need C# and the XAML source generator of OpenAvalon, which compiles XAML to C# when you build. In a Visual Basic project, or a project for Microsoft's WPF, skip them.

In the Projects pad, right-click the project and choose Edit Project File. Add this line inside \<PropertyGroup>, and save the file:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

The generator is a preview.

## 7. Write C# in the XAML {#expression}

In MainWindow.xaml, add this line above \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

What follows \{= is a C# expression. It is computed once, when the window is created; use a binding for a value that changes.

Then mark this step as done.

## 8. Bind with x:Bind {#xbind}

Add these lines to the class of the window, in its code:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

In MainWindow.xaml, add these lines above \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind reads from the window itself, not from its DataContext, and can call a method for an event. The build checks it: misspell UserName, and the build stops and names the line. By default the value is read once; add Mode=OneWay for a value that changes.

Then mark this step as done.

## 9. Run the program {#run}

Press F5. Type in the box, and the text below follows. The list shows Basil and Mint. With the last three steps, you also see the day and your user name, and the button empties the box.

Button in the IDE: **Start Debugging**

## Read more {#read-more}

- [Visual designers](../designers.md)
- [Your first OpenAvalon program](../../ui-framework/first-program.md)
