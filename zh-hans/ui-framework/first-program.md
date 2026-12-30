# 第一个 OpenAvalon 程序 {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

本页创建一个小窗口并运行它。步骤在 Windows、macOS 和 Linux 上相同。

你需要 OpenDevelop 6.0.0 或更高版本，以及 .NET 10 或更高版本的 SDK；见[安装 OpenDevelop](../manual/installation.md)。包来自 nuget.org，所以不需要其他设置。这个框架是什么，见 [OpenAvalon](openavalon.md)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[第一个 WPF 程序](../manual/walkthroughs/first-wpf-program.md)、[在 WPF 窗口中显示数据](../manual/walkthroughs/wpf-data-and-styles.md)。
<!-- /walkthroughs -->

## 创建项目 {#create-the-project}

1. 选择**文件 > 新建 > 解决方案**。
2. 在搜索框中输入 `openavalon`，选择 OpenAvalon 的 C# **WPF Application**。
3. 输入项目名称 `HelloWpf` 并选择位置。
4. 把 **Framework** 选项设为你已安装的 .NET 版本。
5. 选择**创建**。

## 改用已有的微软 WPF 项目 {#switch-to-librewpf}

另一个 **WPF 应用程序**（WPF Application）模板创建的是微软 WPF 项目，只能在 Windows 上运行。改一行就能切换：在**项目**面板中右键单击项目，选择**编辑项目文件**，把第一行 `<Project Sdk="Microsoft.NET.Sdk">` 改为：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

斜杠后面的数字是版本号。[nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk)（英文）列出了更新的版本。更多说明见[迁移程序](migrating.md)。

## 添加一些文字 {#add-some-text}

打开 `MainWindow.xaml`，把从 `Title` 开始的最后几行替换为：

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## 生成和运行 {#build-and-run}

1. 选择**生成 > 生成解决方案**。第一次生成会下载包，可能需要几分钟。
2. 选择 `MainWindow.xaml` 的**设计**选项卡。它会显示带有这段文字的窗口：

   ![设计视图显示带文字的窗口](images/first-program.png)

3. 选择**调试 > 运行（不调试）**。窗口打开。

在第一次生成之前，编辑器可能会把 WPF 类型和其他名称标记为错误。生成过程会下载包并创建缺少的代码，之后这些标记就消失了。

## 下一步 {#next-steps}

- [迁移你已有的程序](migrating.md)。
- [编辑代码](../manual/editor.md)和[调试](../manual/debugging.md)的用法与其他项目相同。

我在搭载 Apple 芯片的 macOS 上，用 OpenDevelop 6.0.0 的测试版和 .NET 11，通过 IDE 的自动化功能试过这个模板的项目：可以在设计器中打开，也能启动。项目是用命令行创建的，没有使用对话框。使用 OpenAvalon 12.0.0-preview.242 时，我在 macOS 上只生成过它。在 Windows 上，使用 12.0.0-preview.225 新建的项目可以生成并启动。没有试过 Linux。
