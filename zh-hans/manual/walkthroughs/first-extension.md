<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 编写一个简单的插件

在 OpenDevelop 的“工具”菜单中添加你自己的命令。

这是 IDE 中的学习导览**编写一个简单的插件**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建插件项目 {#create}

选择 OpenDevelop Extension，输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 查看命令 {#look}

从“项目”面板打开 HelloCommand.cs。\[Contribution\] 告诉生成过程：这个类向 IDE 添加内容。CommandConfiguration 包含命令的名称及其菜单。用户选择该命令时会运行 ExecuteCommandAsync。

## 3. 修改消息 {#change}

在 ExecuteCommandAsync 中，把 "Hello from" 换成你自己的文字。

## 4. 试用插件 {#run}

按 F5。会启动第二个 OpenDevelop，它带有你的插件并使用独立的设置。在它的“工具”菜单中选择你的命令。

IDE 中的按钮：**开始调试**

## 5. 调试插件 {#breakpoint}

单击以 "string document" 开头那一行左侧的边栏设置断点，然后在第二个 OpenDevelop 中再次选择你的命令。第一个会显示停下的位置。

## 6. 继续深入 {#more}

指南介绍如何添加工具窗口、选项、编辑器功能和多语言文本，以及如何发布你的插件。

[打开指南](../../extensibility/getting-started.md)
