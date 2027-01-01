---
description: 在 Windows 上用 OpenDevelop 打开和生成 C++ 与 C++/CLI 项目：需要安装什么，怎样检查，以及各条错误信息的含义。
---

# C++ 项目

在 Windows 上，**C++ Binding** 插件可以打开和生成 C++ 项目（`.vcxproj`）。本页说明需要安装什么、OpenDevelop 怎样找到它，以及项目无法加载或生成时怎样自己查找原因。

需要 OpenDevelop 6.0.0 或更高版本，以及这个[插件](extra-addins.md)。在 macOS 和 Linux 上不能打开 C++ 项目。

## 需要什么 {#what-you-need}

| 解决方案中有 | 用 Visual Studio 安装程序安装 |
|---|---|
| 只有 C#、Visual Basic 或 F# 项目 | 什么都不用装，有 .NET SDK 就够了 |
| C++ 项目 | **使用 C++ 的桌面开发**工作负荷 |
| C++/CLI 项目（用 `/clr` 生成） | 同一个工作负荷，以及与 C++ 生成工具版本对应的单个组件 **C++/CLI 支持** |

Visual Studio 和较小的 **Visual Studio 生成工具**都包含这些内容。OpenDevelop 本身不附带它们。两者都可以从微软的[下载页面](https://visualstudio.microsoft.com/downloads/)获得，各有自己的[许可条款](https://visualstudio.microsoft.com/license-terms/)。只安装生成工具就够了，使用 C++/CLI 库的 .NET 11 C# 项目也一样。以后要添加内容，请参阅[修改 Visual Studio](https://learn.microsoft.com/zh-cn/visualstudio/install/modify-visual-studio)。

然后选择**文件 > 新建 > 解决方案**，搜索 `C++`。模板有 **C++ Console Program**（控制台程序）、**C++ Static Library**（静态库）和 **C++/CLI Class Library**（类库）。新项目会直接打开源文件 `main.cpp` 或 `MyClass.cpp`。

C 和 C++ 文件的着色由插件提供。如果还想要补全和键入时的问题提示，请再安装单个组件**适用于 Windows 的 C++ Clang 工具**，或者安装 LLVM，插件会使用其中的语言服务器 `clangd`。安装后请重启 OpenDevelop。没有 `clangd` 时没有补全，错误要到生成之后才显示，OpenDevelop 也不会提示原因。

## 工作方式 {#how-it-works}

`.vcxproj` 文件会导入一些规则文件，只有 C++ 生成工具才带有它们。没有这些文件，OpenDevelop 连项目都读不了。所以即使还没有开始生成，项目也打不开。

| 项目 | 由什么生成 |
|---|---|
| C++ 项目 | C++ 生成工具的 `MSBuild.exe` |
| 直接或间接引用了 C++ 项目的 .NET 项目 | 同一个 `MSBuild.exe`，因为生成时也要读取那个 C++ 项目 |
| 其他所有 .NET 项目，包括同一解决方案中的 | 在**工具 > 选项 > .NET SDK** 中选择的 .NET SDK；如果[选择了 Visual Studio 的 MSBuild](installation.md#build-tools)，则用它 |

所以，引用了 C++ 项目的 C# 项目，不一定用选项中的 .NET SDK 生成。
出于同样的原因，对它使用 `dotnet build` 会失败。

OpenDevelop 通过 Visual Studio 安装程序自带的 `vswhere` 查找计算机上的安装。默认使用内容齐全的最新一个，正式版优先于预览版。也可以在**工具 > 选项 > .NET SDK** 中指定其中一个或某个文件夹，见 [Windows 上的生成工具](installation.md#build-tools)。使用 OpenDevelop 6.0.1 或更高版本时，此插件遵循这一选择。

## 查找原因 {#find-the-fault}

请按顺序检查。下面的命令用于 PowerShell。

### 1. 有没有安装？ {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

这会列出所有安装的文件夹。如果列表是空的，或者没有 `vswhere.exe`，说明没有用 Visual Studio 安装程序安装过。从别的计算机复制来的文件夹不会被找到。

### 2. 有没有 C++ 生成工具？ {#check-the-tools}

把列表中的一个文件夹写到第一行：

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

至少要有一个安装的三行结果都是 `True`。如果没有，请在 Visual Studio 安装程序中添加**使用 C++ 的桌面开发**工作负荷。

### 3. 有没有 C++/CLI？ {#check-cpp-cli}

只有用 `/clr` 生成的项目需要检查：

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

对于其他平台，请把 `x64` 换成 `x86` 或 `arm64`。路径中有 C++ 生成工具的版本。如果装了多个版本，生成项目所用的那个版本必须有这个文件。

### 4. 在 OpenDevelop 之外能不能生成？ {#build-outside}

用同一个程序生成同一个项目：

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

第二行用于引用了 C++ 项目的 C# 项目。

- **在这里也失败：** 问题在项目或已安装的工具中。错误信息与其他工具中的相同，可以直接搜索。
- **在这里成功，在 OpenDevelop 中失败：** 请[报告问题](https://github.com/lextudio/OpenDevelop/issues)，并附上**输出**面板中的文字。

### 5. 安装之后 {#after-an-installation}

关闭解决方案，再重新打开。如果之前没有找到这些工具，OpenDevelop 会重新查找，不需要重启。如果之前已经找到一个安装，它会继续使用那一个；后来又安装了更新的 Visual Studio 时，请重启 OpenDevelop，或[在选项中选中它](installation.md#build-tools)。

## 错误信息 {#messages}

### “C++ 项目需要 C++ 生成工具，但未找到” {#build-tools-not-found}

项目没有加载。OpenDevelop 没有找到同时带有 C++ 编译器、规则文件和 `MSBuild.exe` 的安装。

1. 用 Visual Studio 安装程序安装**使用 C++ 的桌面开发**工作负荷。
2. 重新打开解决方案。
3. 如果还有这条信息，请做[第一项](#check-the-installation)和[第二项检查](#check-the-tools)。

### “项目使用 C++/CLI，但未找到对它的支持” {#cli-support-not-found}

C++ 生成工具已经安装，但缺少当前生成平台所需的 `/clr` 部分。

1. 在 Visual Studio 安装程序中选择**修改**，再选择**单个组件**。
2. 搜索 `C++/CLI`，选择与 C++ 生成工具版本对应的支持。
3. 再次生成。如果还有这条信息，请做[第三项检查](#check-cpp-cli)，并留意路径中的版本。

### MSB4278 {#msb4278}

这条信息表示，某个要导入的文件不存在，它看起来属于 Visual Studio 的组件。这是 .NET SDK 试图读取 C++ 项目造成的。对 C++ 项目，或对引用了 C++ 项目的项目使用 `dotnet build` 时，就会出现。请像[第四项检查](#build-outside)那样使用 `MSBuild.exe`。

如果它出现在 OpenDevelop 中，请确认版本是 6.0.0 或更高。

### NETSDK1145 {#netsdk1145}

这条信息表示缺少 .NET SDK 的某个包。在有 C++ 项目时，原因通常是平台：没有指定平台时，C++ 项目会被当作 Win32 项目，而 .NET SDK 没有对应的包。请指定平台，例如 `-p:Platform=x64`。

OpenDevelop 会自己指定平台。如果在 OpenDevelop 中看到这条信息，或者指定平台后仍然出现，请检查另一个原因：微软说明，在 C++/CLI 项目中，它常常是因为 .NET SDK 比 Visual Studio 自带的更新。解决办法见微软的 [NETSDK1145 说明](https://learn.microsoft.com/zh-cn/dotnet/core/tools/sdk-errors/netsdk1145)。

## 不支持的功能 {#limits}

- C++ 项目只能在 Windows 上使用。
- 不能用 F5 调试单独的 C++ 程序，请用 Ctrl+F5 运行它。能调试的是 [C# 程序调用的 C++ 库](debugging.md#native-code)。
- 新建 C++ 解决方案时，可能会打开一个选项卡，说它是用旧版本创建的。没有什么需要升级，关闭这个选项卡即可。
- C++/CLI 只用于库。.NET 不支持 C++/CLI 程序。
- 第一次生成 C++/CLI 库之后，C# 编辑器才能补全其中的类型。

开发者在 Windows 上试过一个引用 C++/CLI 项目的 .NET 11 C# 项目，使用生成工具 2026 18.11 和 .NET SDK 11.0.100，没有安装 Visual Studio。项目可以生成和运行，用 F5 启动后也能在 C# 代码的断点处停下，C# 编辑器也能补全库中的类型。没有试过更早的版本。开发者还用调试和发布配置生成过控制台程序和静态库，运行过这个程序，也试过在**错误列表**中双击编译错误。用 `v6.0.0-rc12` 版本的插件，他们在没有 `clangd` 的计算机上生成过控制台程序，着色和**错误列表**都正常。本页其他内容（包括 `clangd` 本身）来自插件的源代码，我自己没有试过。
