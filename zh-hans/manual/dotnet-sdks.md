# .NET 运行时和 .NET SDK

OpenDevelop 在两个不同的角色上使用 .NET。本页解释这两个角色，让你知道问题出自哪一套安装。要选择 SDK，参见[安装 OpenDevelop](installation.md#choose-the-net-sdk)。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[打开已有的项目](walkthroughs/open-existing-project.md)。
<!-- /walkthroughs -->

## 运行时用来运行 IDE {#the-runtime-runs-the-ide}

OpenDevelop 本身是一个 .NET 程序。它需要 .NET 11 运行时，并在启动时选定该运行时。这个选择只决定 IDE 如何运行，不决定你的项目如何生成。

## SDK 用来生成你的项目 {#the-sdk-builds-your-projects}

还原、生成、运行、调试和测试都使用**工具 > 选项 > 常规 > .NET SDK** 里选定的 SDK。如果你没有选择，OpenDevelop 使用它启动时所在的那套 .NET 安装里的 SDK。

生成失败时，OpenDevelop 不会去寻找别的 SDK。如果项目需要更新的 SDK，请在选项里选择；这是唯一做出选择的地方。`DOTNET_ROOT` 之类的环境变量也不会覆盖它。

## 为什么把两者分开 {#why-the-two-are-kept-apart}

一次生成从头到尾只使用一个 SDK。如果两套安装的部件混在同一次生成里，MSBuild 可能失败，报出 `MSB4018` 或 `MSB4216` 之类与真正原因毫不相干的错误。让生成只使用选定的 SDK 可以避免这种情况，并使 OpenDevelop 里的生成与用同一 SDK 执行 `dotnet build` 的表现一致。
