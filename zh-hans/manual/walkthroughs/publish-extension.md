<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 发布插件

打包你的插件，测试安装包，并让其他人从 GitHub 安装它。

这是 IDE 中的学习导览**发布插件**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 打开你的插件 {#open}

打开一个可以正常工作的插件的解决方案。“编写一个简单的插件”学习导览介绍如何编写。

## 2. 打包 {#pack}

右键单击项目，选择“在终端中打开”，输入这个命令：

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

bin/odaddin 文件夹中现在有一个以项目名称命名、扩展名为 .odaddin 的文件。

然后把这一步标记为已完成。

## 3. 测试安装包 {#test}

打开“工具 > 插件管理器”，选择“从归档安装”并选取该文件。重新启动 OpenDevelop，像用户那样试用你的插件。

然后把这一步标记为已完成。

## 4. 在 GitHub 上发布 {#release}

把代码放进公开的 GitHub 存储库。在网站上或用 GitHub CLI 创建标签为 v1.0.0 的发布，并附上该文件：

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

标签必须与安装包的版本一致。

然后把这一步标记为已完成。

## 5. 告诉别人如何安装 {#users}

用户在“工具 > 选项 > 插件 > 受信任的存储库”中以“所有者/名称”的形式输入你的存储库。之后插件管理器就会提供你的插件及其更新。插件拥有用户的全部权限，所以请说明你是谁。

然后把这一步标记为已完成。

## 6. 继续学习 {#more}

指南列出了版本规则和其他发布方式。

[打开指南](../../extensibility/publishing.md)

## 更多内容 {#read-more}

- [插件](../addins.md)
