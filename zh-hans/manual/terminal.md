# 终端

**终端**面板是 OpenDevelop 内置的命令行，让你不用离开 IDE 就能运行 `dotnet`、`git` 和其他工具。用**视图 > 终端**（Ctrl 加反引号键）打开。**视图 > 新建终端**（Ctrl+Shift 加反引号键）会再开一个。

![编辑器下方的“终端”面板，从项目文件夹启动](images/git.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[使用终端](walkthroughs/use-the-terminal.md)。
<!-- /walkthroughs -->

## 在某个文件夹里启动终端 {#start-a-terminal-in-a-folder}

在**项目**面板里右键单击解决方案、项目或文件，选择**在终端中打开**。终端会从该文件夹启动。

文件选项卡右键菜单中的**在此处打开命令提示符**也会打开终端面板。我没有试过。

## 使用多个终端 {#work-with-several-terminals}

面板的工具栏提供：

- **新建终端**：添加一个终端，旁边的列表用来在终端之间切换；
- **左右拆分终端**和 **Split Terminal Above and Below**：同时显示两个终端；
- **Kill Terminal**：结束当前终端；
- **清除**、**查找**（Ctrl+Shift+F）和**复制**。

## 把文本发送到终端 {#send-text-to-the-terminal}

在编辑器里选中文本，右键单击，选择**发送到终端**，即可把它发送到终端。

## 在终端程序中使用鼠标 {#use-the-mouse-in-a-terminal-program}

使用鼠标的终端程序还能收到右键和中键，而不只是左键和滚轮。没有试过。
