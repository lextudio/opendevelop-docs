# 为什么 OpenDevelop 会询问是否信任文件夹

当你从一个它没见过的文件夹打开解决方案时，OpenDevelop 会询问你是否信任该文件夹。本页解释原因。如何回答见[第一个项目](first-project.md#open-a-project-you-already-have)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[打开已有的项目](walkthroughs/open-existing-project.md)。
<!-- /walkthroughs -->

## 打开项目可能运行其中的代码 {#opening-a-project-can-run-its-code}

解决方案不只是文本。IDE 对它做的好几件事都会执行随解决方案一起来的代码：

| 操作 | 为什么会运行文件夹里的代码 |
|---|---|
| 还原和生成 | MSBuild 会运行项目文件指定的目标和任务 |
| 代码分析 | Roslyn 分析器和源生成器会加载到 IDE 里 |
| 运行、调试和测试 | 程序及其测试会被启动 |
| 设计器 | 设计视图加载项目的程序集，并运行其控件的构造函数 |
| 语言服务 | 代码补全和错误提示需要引用，这会启动语言宿主进程 |
| 终端 | 在该文件夹里启动一个 shell |

因此，来源不明的文件夹在其中任何一项启动时，就可能在你的电脑上做任何事。

## 受限模式 {#restricted-mode}

如果你不信任该文件夹，OpenDevelop 会以受限模式打开解决方案。上面那些操作一概不运行：你可以阅读和编辑文件，但只有语法文件提供的颜色，也不会生成或启动任何东西。终端会在状态栏中说明这一点。**还原包**和**运行（不调试）**也会检查信任。

信任决定覆盖该文件夹及其下的所有内容。OpenDevelop 不允许你信任整个驱动器或你的用户文件夹，因为那样覆盖的范围实在太大。
