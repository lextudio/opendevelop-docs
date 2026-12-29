<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 第一个 WPF 程序

设计一个窗口，让按钮做点事情，再调试它。

这是 IDE 中的学习导览**第一个 WPF 程序**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。

## 1. 新建 WPF 项目 {#create}

选择一个 WPF 应用程序模板，输入名称并创建解决方案。OpenAvalon WPF Application 可在 Windows、macOS 和 Linux 上运行。

IDE 中的按钮：**新建解决方案**

## 2. 设计窗口 {#design}

打开 MainWindow.xaml。从“工具箱”面板把一个 Button 拖到窗口上，并在“属性”面板中修改它的 Content。

## 3. 让按钮做点事情 {#code}

在设计器中双击该按钮，编辑器会打开它的 Click 处理程序。在其中写入这一行：

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. 运行程序 {#run}

按 F5，然后在打开的窗口中单击你的按钮。

IDE 中的按钮：**开始调试**

## 5. 在断点处停下 {#breakpoint}

单击 MessageBox.Show 那一行左侧的边栏设置断点。按 F5 并再次单击按钮：程序会停在这一行。F5 继续运行，F10 执行到下一行。

## 更多内容 {#read-more}

- [可视化设计器](../designers.md)
- [用 Visual Basic 和 F# 开发 WPF 与 Windows 窗体](../vb-fsharp-desktop.md)
- [第一个 OpenAvalon 程序](../../ui-framework/first-program.md)
