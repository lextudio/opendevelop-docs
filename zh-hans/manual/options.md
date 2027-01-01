# “选项”窗口

**工具 > 选项**打开 OpenDevelop 的设置窗口。左侧的树按类别列出各个页面，选中的页面显示在右侧。在本手册里，**工具 > 选项 > 文本编辑器 > 常规**的意思是：打开窗口，选择**文本编辑器**，再选**常规**。

你能看到哪些页面取决于你的系统和安装的[插件](addins.md)。例如 **macOS Window** 只在 macOS 上出现。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[认识 OpenDevelop](walkthroughs/know-the-ide.md)。
<!-- /walkthroughs -->

## 常规 {#general}

| 页面 | 设置内容 |
|---|---|
| **用户界面语言(UI)** | 菜单和窗口的语言。从 6.0.1 起，列表中的每种语言都用自己的名称显示。从 6.0.2 起，[菜单行中的按钮](installation.md#language-of-the-ide) 提供同样的选择。 |
| **外观** | 视觉样式、状态栏和工具栏，以及文档选项卡的位置。 |
| **IDE 主题** | 窗口的浅色、深色或蓝色主题。参见[字体、颜色和主题](appearance.md)。 |
| **键盘** | 快捷键，以及从 6.0.1 起的键盘方案。参见[键盘快捷键](shortcuts.md)。 |
| **项目和解决方案** | 项目的生成方式。参见[生成](building.md#build-options)。 |
| **.NET SDK** | 用来生成、调试和测试项目的 SDK。参见[安装 OpenDevelop](installation.md#choose-the-net-sdk)。 |
| **读取/保存** | 加载用户数据、检测在 IDE 之外所做的改动、默认文件编码，以及删除的文件是否放入[回收站](projects.md#delete)。 |
| **输出窗口** | **输出**面板的格式、自动换行和字体。 |
| **任务列表** | **任务列表**面板收集的注释标记。 |
| **更新** | 检查新版本。参见[安装 OpenDevelop](installation.md#updates)。 |

新的**用户界面语言(UI)**无需重启即可应用到菜单栏、面板标题、状态栏、程序集浏览器和**聊天**面板。我在 macOS 上在英语、简体中文和日语之间切换过。少数文字在重启前仍保持旧语言，例如状态栏里已经显示出来的受限模式消息，以及**单元测试**面板里的总数。

**macOS Window** 和**终端**见[字体、颜色和主题](appearance.md)。该类别还有**预览功能**。

## 代码编写 {#coding}

**代码生成**、**编辑标准头文件**和**代码模板**。代码模板见[编辑代码](editor.md#code-templates)。

## 文本编辑器 {#text-editor}

**代码补全**、**常规**、**标记和标尺**和**行为**见[编辑代码](editor.md#display-options)。**语法主题**和**高亮**见[字体、颜色和主题](appearance.md)。该类别还有**字体和颜色**、**XML选项**、**XML 架构**和 **WPF 编辑器**。

## 工具 {#tools}

**iOS 签名**、**Android 签名**和 **Windows 签名**保存你的团队、密钥和证书。参见[发布程序](publishing.md#signing)和[为 iOS 应用签名](ios-apps.md#sign-the-app)。

**外部工具**列出你从 OpenDevelop 启动的程序。**服务引用**设置创建服务引用的工具路径。**单元测试**是[“单元测试”面板](unit-testing.md)的选项。

## 包管理 {#package-management}

**常规**和**包源**。参见[生成](building.md#packages)。

## 插件 {#addins}

**常规**和**受信任的存储库**。参见[插件](addins.md)。

## 调试 {#debugging}

**常规**可以设置每次保存时应用热重载更改；参见[调试](debugging.md#change-code-while-it-runs)。该类别还有**符号**。

## 设计器和版本控制 {#designers-and-version-control}

**Windows窗体设计器**包含**常规**、**网格选项**和**本地化模型**页面。**设计器画布**是 WPF 设计器的选项，**Git AddIn** 是 Git 命令的选项。参见[可视化设计器](designers.md)和 [Git](git.md)。
