<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 发布 OpenAvalon 应用

把程序做成别人可以安装的包。

这是 IDE 中的学习导览**发布 OpenAvalon 应用**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 打开或创建程序 {#create}

打开你的 OpenAvalon 项目，或选择“文件 > 新建 > 解决方案”，然后选择 OpenAvalon WPF Application。

## 2. 确认能正常运行 {#run}

按 F5 试用程序，然后关闭它。

## 3. 启动向导 {#wizard}

在“项目”面板中选中项目并按此按钮，或右键单击项目并选择“发布”。选择交给别人的形式：.msix 包在 Windows 上制作，.app 或 .dmg 在 macOS 上制作，.deb 包在 Linux 和 macOS 上制作。

IDE 中的按钮：**发布**

## 4. 描述应用程序 {#about}

输入名称、应用程序 ID 和版本。ID 在所有版本中保持不变，例如 com.example.myapp。这些值保存在项目文件中。如果是 Linux 包，还要输入维护者。

## 5. 决定是否签名 {#sign}

经过签名的包安装时不会出现警告。为此，Windows 需要证书，macOS 需要 Apple 的 Developer ID。试用向导时可以不签名。

## 6. 获取安装包 {#result}

最后一页生成安装包。“在文件夹中显示”可找到该文件。该页面还会显示命令，你可以在自己的脚本中使用。

## 7. 在另一台计算机上试用 {#try}

在没有 .NET SDK 的计算机上安装这个包。再次发布前，请提高版本号。

## 更多内容 {#read-more}

- [发布程序](../publishing.md)
