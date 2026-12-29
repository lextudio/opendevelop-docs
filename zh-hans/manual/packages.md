# NuGet 包

NuGet 包是可以添加到项目中的库。OpenDevelop 在**管理包**窗口中添加、更新和移除包，并把结果写入项目文件。

这些步骤在 macOS 上用一个 Windows 窗体项目和包源 nuget.org 试过。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[使用 NuGet 包](walkthroughs/use-a-package.md)。
<!-- /walkthroughs -->

## 添加包 {#add-a-package}

1. 在**项目**面板中选中项目。
2. 选择**项目 > 管理包...**。窗口打开后显示**可用**选项卡和一个热门包列表。
3. 在搜索框中输入名称并按 Enter，或者从列表中选择一个包。右侧窗格显示所选包的详细信息，例如作者、版本、许可证和依赖项。
4. 在该包所在的行上按**添加**。

![管理包窗口的可用选项卡](images/manage-packages.png)

OpenDevelop 会在项目文件中添加一行，例如：

```xml
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

下次生成时会还原这个包。**项目 > 还原包**只下载项目引用的包，不进行生成。在此之前，**已安装**选项卡会显示该包 “Not restored yet”。

**还原包**使用你在**工具 > 选项 > 常规 > .NET SDK** 中选择的 SDK。它不会在[受限模式](workspace-trust.md)下运行。这两点我在 macOS 上用开发版试过。

## 移除或更新包 {#remove-or-update-a-package}

**已安装**选项卡列出项目中的包。在某一行上按**移除**即可去掉该包，对应的行会从项目文件中删除。**更新**选项卡列出有更新版本的包。测试时它是空的，所以没有试过更新。

这个窗口还有其他选项卡：**最近**、**依赖项**、**Consolidate** 和 **Central packages**。它们没有试过。

## 包源 {#package-sources}

搜索框上方的下拉列表用来选择在哪里搜索。这个列表就是**工具 > 选项 > 包管理 > 包源**中的列表。勾选**包括预发行版**可以看到预览版本；这一项没有试过。

## 签名检查 {#signatures}

安装包之前，NuGet 会检查它的签名。如果包没有问题，但检查在你的计算机上失败，可以在 macOS 和 Linux 上关闭检查：在**工具 > 选项 > 包管理 > 常规**中勾选**不检查 NuGet 包的签名**。关闭后，就无法发现伪造或被篡改的包，所以没有必要时请不要关闭。在 Windows 上，NuGet 始终会检查。这个选项我没有试过。

## 包管理控制台 {#the-package-manager-console}

**视图 > 包管理控制台**会在**终端**面板中打开一个名为 “Package Manager Console” 的选项卡，名称中带有项目名。它打开后显示一个空的提示符。它接受哪些命令没有试过。
