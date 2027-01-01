<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 让 WPF 或 Windows Forms 程序在各个系统上运行

把使用微软 WPF 或 Windows Forms 的程序迁移到 OpenAvalon。许多程序只需改一行。

这是 IDE 中的学习导览**让 WPF 或 Windows Forms 程序在各个系统上运行**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 准备程序 {#prepare}

先提交你的工作，以便可以退回。项目必须是 SDK 样式，并以 .NET 10 或 .NET 11 为目标。较旧的程序要先在 Windows 上升级，并确认它仍能正常运行。然后把这一步标记为已完成。

## 2. 改一行 {#line}

打开解决方案。在“项目”面板中右键单击项目，选择“编辑项目文件”。把第一行换成下面这一行，其他内容不变，然后保存文件：

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.245">
```

## 3. 生成项目 {#build}

按 Ctrl+Shift+B。第一次生成会下载 OpenAvalon。你的 XAML 和代码保持不变。如果生成时报错，请查阅最后一步中的指南。然后把这一步标记为已完成。

## 4. 查看设计 {#design}

打开一个窗口或窗体。设计视图会显示它，在 macOS 和 Linux 上也一样。然后把这一步标记为已完成。

## 5. 运行程序 {#run}

按 F5，逐一试用每个窗口。如果可以，也在另一个系统上试一试。

IDE 中的按钮：**开始调试**

## 6. 继续深入 {#more}

指南列出了需要更多工作的部分，例如直接调用 Windows 的代码和其他公司的控件。

[打开指南](../../ui-framework/migrating.md)

## 更多内容 {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
