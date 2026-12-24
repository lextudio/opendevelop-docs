# 第一个 LibreWPF 程序

本页创建一个小窗口并运行它。步骤在 Windows、macOS 和 Linux 上相同。

你需要 OpenDevelop 6.0.0 和 .NET 10 SDK；见[安装 OpenDevelop](../manual/installation.md)。包来自 nuget.org，所以不需要其他设置。想要更新的修复，见 [OpenAvalon](openavalon.md)。

::: tip 从 6.0.0 RC8 起
RC8 是下一个候选版本。届时**文件 > 新建 > 解决方案**中还会有模板 **WPF Application (OpenAvalon)**。它创建面向 Windows、macOS 和 Linux 的项目，不需要像下面那样修改项目文件。我在 macOS 上试过：新项目可以生成、用 F5 启动，也能在设计器中打开。
:::

## 创建项目 {#create-the-project}

1. 选择**文件 > 新建 > 解决方案**。
2. 在搜索框中输入 `wpf`，选择 C# 的 **WPF Application**。
3. 输入项目名称 `HelloWpf` 并选择位置。
4. 把 **Framework** 选项设为 .NET 10。LibreWPF 的 `0.1.0-preview.69` 版本不支持 .NET 11。
5. 选择**创建**。

## 切换到 LibreWPF {#switch-to-librewpf}

该模板创建的是面向微软 WPF 的项目。改一行就能切换。

1. 在**项目**面板中右键单击项目，选择**编辑项目文件**。
2. 把第一行 `<Project Sdk="Microsoft.NET.Sdk">` 改为：

   ```xml
   <Project Sdk="LibreWPF.Sdk/0.1.0-preview.69">
   ```

3. 保存文件。OpenDevelop 会重新加载项目。

斜杠后面的数字是版本号。[nuget.org](https://www.nuget.org/packages/LibreWPF.Sdk)（英文）列出了更新的版本。项目文件中保留 `net10.0-windows`：它在这里代表 WPF API，程序仍然可以在所有系统上运行。

## 添加一些文字 {#add-some-text}

打开 `MainWindow.xaml`，把从 `Title` 开始的最后几行替换为：

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from LibreWPF" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## 生成和运行 {#build-and-run}

1. 选择**生成 > 生成解决方案**。第一次生成会下载包，可能需要几分钟。
2. 选择 `MainWindow.xaml` 的**设计**选项卡。它会显示窗口：

   ![设计视图显示带文字的窗口](images/first-program.png)

3. 选择**调试 > 运行（不调试）**。窗口打开。

在第一次生成之前，编辑器会把 `InitializeComponent` 和 WPF 类型标记为错误。生成过程会下载包并创建缺少的代码，之后这些标记就消失了。

## 下一步 {#next-steps}

- [迁移你已有的程序](migrating.md)。
- [编辑代码](../manual/editor.md)和[调试](../manual/debugging.md)的用法与其他项目相同。
