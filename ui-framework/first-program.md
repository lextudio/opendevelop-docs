# Your first LibreWPF program

This page creates a small window and runs it. The steps are the same on Windows, macOS and Linux.

You need OpenDevelop and the .NET 10 SDK; see [Installing OpenDevelop](../manual/installation.md). The packages come from
nuget.org, so there is nothing else to set up.

## Create the project

1. Choose **File > New > Solution**.
2. Type `wpf` in the search box and select the C# **WPF Application**.
3. Enter the project name `HelloWpf` and choose a location.
4. Set the option **Framework** to .NET 10. Version `0.1.0-preview.69` of LibreWPF does not support .NET 11.
5. Choose **Create**.

## Switch to LibreWPF

The template makes a project for Microsoft's WPF. One line changes that.

1. Right-click the project in the **Projects** pad and choose **Edit Project File**.
2. Change the first line from `<Project Sdk="Microsoft.NET.Sdk">` to:

   ```xml
   <Project Sdk="LibreWPF.Sdk/0.1.0-preview.69">
   ```

3. Save the file. OpenDevelop loads the project again.

The number after the slash is the version. [nuget.org](https://www.nuget.org/packages/LibreWPF.Sdk) lists newer ones. Keep
`net10.0-windows` in the project file: it stands for the WPF API here, and the program still runs on every system.

## Add some text

Open `MainWindow.xaml` and replace its last lines, from `Title` on, with these:

```xml
        Title="MainWindow" Height="200" Width="360" Background="White">
    <Grid>
        <TextBlock Text="Hello from LibreWPF" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

`Background` is there because the design view currently shows a window without it as
[almost black](https://github.com/lextudio/OpenDevelop/issues/51).

## Build and run

1. Choose **Build > Build Solution**. The first build downloads the packages, which can take a few minutes.
2. Select the **Design** tab of `MainWindow.xaml`. It shows the window. The text can be
   [missing there](https://github.com/lextudio/OpenDevelop/issues/52), which is a known problem.
3. Choose **Debug > Run without debugger**. The window opens.

If the editor marks `InitializeComponent` as an error although the build succeeds, ignore it. That is a
[known problem](https://github.com/lextudio/OpenDevelop/issues/50).

## Next steps

- [Migrate a program you already have](migrating.md).
- [Editing code](../manual/editor.md) and [Debugging](../manual/debugging.md) work as for every other project.
