# 插件

插件为 OpenDevelop 增加功能，例如设计器或某种语言支持。OpenDevelop 自带很多插件。**插件管理器**可以安装更多插件，也能更新和移除它们。

用**工具 > 插件管理器**打开它。

![插件管理器](images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[发布插件](walkthroughs/publish-extension.md)。
<!-- /walkthroughs -->

## 列表 {#the-lists}

管理器有三个列表：

- **已安装**显示你安装的插件。勾选**显示预安装插件**还能看到随 OpenDevelop 提供的插件。
- **可用**显示你可以安装的插件。
- **更新**显示你已有插件的新版本。

在**搜索**框中输入可缩小列表范围。

## 安装插件 {#install-an-addin}

在**可用**中选择插件并选择**安装**。要从文件安装插件，选择**从归档安装**，然后选择其 `.odaddin` 或 `.addin` 文件。直接在 OpenDevelop 中打开 `.odaddin` 文件时，也会询问是否安装；这一点我没有试过。更改在重新启动 OpenDevelop 后生效。用**禁用**关闭插件，用**卸载**移除插件。

## 插件从哪里来 {#where-addins-come-from}

管理器列出由你信任的仓库在 GitHub 上发布的插件。OpenDevelop 6.0 一开始信任 `lextudio/opendevelop-addins`。在**工具 > 选项 > 插件 > 受信任的存储库**中按 `owner/repository` 格式添加其他仓库。**工具 > 选项 > 插件 > 常规**中有自动检查更新的选项。

插件在 OpenDevelop 内部以你的全部权限运行，所以你能做的事它都能做。只信任你了解其作者的仓库。

不支持你所用系统的插件在安装时会被拒绝，提示信息中会列出它支持的系统。

## 来自 opendevelop-addins 仓库的插件 {#addins-from-the-opendevelop-addins-repository}

仓库 `lextudio/opendevelop-addins` 发布不随 OpenDevelop 安装包提供的插件，例如 HTTP 客户端、性能探查器、代码覆盖率、C++ 项目和工作流设计器。与 OpenDevelop 自带的插件相比，它们不够稳定，获得的支持也较少。[扩展插件（预览）](extra-addins.md)列出了它们以及试用时看到的情况。

## 编写自己的插件 {#write-your-own}

参阅[扩展开发指南](../extensibility/README.md)。
