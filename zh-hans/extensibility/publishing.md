# 打包和发布

扩展以 `.odaddin` 文件的形式发布在 GitHub Releases 上。无需注册，也没有集中审批。

扩展需要 OpenDevelop 6.0.0 或更高版本，请在 README 和发布说明里写明这一点。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[发布插件](../manual/walkthroughs/publish-extension.md)。
<!-- /walkthroughs -->

## 创建包 {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

生成结果是 `bin/odaddin/<project name>.odaddin`。版本号会自动写入清单。它必须是[语义化版本](https://semver.org/)（英文），例如 `1.2.3` 或 `1.2.3-rc.1`。

要测试这个包，请在插件管理器中选择**从归档安装...**。

## 发布 {#publish-it}

在**公共** GitHub 存储库中创建一个发布。其标签为 `v` 后接包的版本号：

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- 标签和包里的版本必须一致，否则 OpenDevelop 不会安装它。
- 每次发布都要保持文件名不变。OpenDevelop 靠它识别扩展。
- 一个发布可以包含多个扩展，它们共用该发布的版本号。
- 把测试版本标记为预发布。OpenDevelop 的正式版只有在插件管理器中勾选**显示预发行版**后才会列出它们。

## 用户如何安装 {#how-users-install-it}

用户在**工具 > 选项 > 插件 > 受信任的存储库**中添加你的存储库（格式为 `owner/repo`）。之后，插件管理器就会提供你的扩展及其更新。请告诉用户为什么可以信任你，因为扩展即使运行在自己的进程中，也拥有用户的全部权限。

## 其他发布方式 {#other-ways-to-publish}

使用 MIT 许可证的实用扩展可以提议收录到 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)，该存储库默认受信任。要提议收录，请在 [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) 提交 "New add-in proposal" issue。不保证一定通过。[OpenDevelop 贡献指南](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md)（英文）比较了各种方式。
