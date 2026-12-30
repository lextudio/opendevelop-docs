# Your first OpenAvalon program {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

This page creates a small window and runs it. The steps are the same on Windows, macOS and Linux.

You need OpenDevelop 6.0.0 or newer and the .NET 10 SDK or a later one; see [Installing OpenDevelop](../manual/installation.md). The packages come from
nuget.org, so there is nothing else to set up. [OpenAvalon](openavalon.md) says what the framework is.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](../manual/walkthroughs/first-wpf-program.md), [Show data in a WPF window](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Create the project {#create-the-project}

1. Choose **File > New > Solution**.
2. Type `openavalon` in the search box and select the C# **WPF Application** of OpenAvalon.
3. Enter the project name `HelloWpf` and choose a location.
4. Set the option **Framework** to the .NET version that you have.
5. Choose **Create**.

## Use a Microsoft WPF project instead {#switch-to-librewpf}

The other **WPF Application** template makes a project for Microsoft's WPF, which runs only on Windows. One line changes that:
right-click the project in the **Projects** pad, choose **Edit Project File**, and change the first line from `<Project Sdk="Microsoft.NET.Sdk">` to:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

The number after the slash is the version. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) lists newer ones.
[Migrating a program](migrating.md) has more about this.

## Add some text {#add-some-text}

Open `MainWindow.xaml` and replace its last lines, from `Title` on, with these:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Build and run {#build-and-run}

1. Choose **Build > Build Solution**. The first build downloads the packages, which can take a few minutes.
2. Select the **Design** tab of `MainWindow.xaml`. It shows the window with your text:

   ![The design view shows the window with its text](images/first-program.png)

3. Choose **Debug > Run without debugger**. The window opens.

Until the first build, the editor can mark WPF types and other names as errors. The build downloads the packages
and creates the missing code, and then the marks disappear.

## Next steps {#next-steps}

- [Migrate a program you already have](migrating.md).
- [Editing code](../manual/editor.md) and [Debugging](../manual/debugging.md) work as for every other project.

I tried a project of this template in a test version of 6.0.0 on macOS with Apple silicon and .NET 11, through the IDE's automation: it opened in the
designer and started. I made the project on the command line, not in the dialog. With OpenAvalon 12.0.0-preview.242 I only built it on macOS. On Windows, a new project was built and started with 12.0.0-preview.225. I did not try Linux.
