# GitHub

OpenDevelop 可以列出你在 GitHub 上的仓库，并克隆和打开其中一个。本页介绍桌面版。[网页版](web.md#git)的登录方式不同。

使用 OpenDevelop 不需要 GitHub 账号，它也不会主动要求你登录。

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
想在 IDE 中跟着步骤操作，可以使用学习导览：[使用 GitHub](walkthroughs/use-github.md)。
<!-- /walkthroughs -->

## 登录后增加什么 {#what-a-sign-in-adds}

| 要做什么 | 不登录 | 已登录 |
|---|---|---|
| 创建、编辑、生成和调试项目 | 可以 | 可以 |
| 克隆公开仓库 | 可以 | 可以 |
| 查看和搜索自己的仓库 | 不可以 | 可以 |
| 克隆私有仓库 | Git 自身能登录时可用 | 可以 |
| 把更改推送到 GitHub | Git 自身能登录时可用 | Git 自身能登录时可用 |

登录只用于仓库列表和克隆。之后拉取或推送时，`git` 使用它自己的登录信息，和在终端里一样。

## 克隆并打开仓库 {#clone-and-open-a-repository}

你的电脑上需要有 `git`。

1. 选择**文件 > 打开 GitHub 仓库**，或使用起始页上的按钮。
2. 选中你的一个仓库。用**搜索仓库**和所有者列表可以缩小范围。要打开其他仓库，请在**仓库**里输入 `所有者/名称`，或它在 github.com 上的地址。
3. 如果需要，选择其他**分支**或**文件夹**。
4. 选择**克隆**。

**取消**会停止正在进行的克隆，并删除它新建的文件夹。

OpenDevelop 也会获取子模块，然后打开解决方案；如果没有解决方案，就打开项目或 `README.md`。如果文件夹里已经有这个仓库，按钮会变成**打开**。

对于第一次打开的文件夹，OpenDevelop 可能会先问你是否[信任](workspace-trust.md)它。

## 登录 {#sign-in}

1. 选择菜单行最右边的**登录**。一个表格会说明登录后增加的功能。
2. 在那里选择**登录**。OpenDevelop 会显示一个代码。
3. 选择**复制代码并打开 GitHub**。浏览器会打开。
4. 在 GitHub 上输入代码，并允许 **OpenDevelop Desktop** 这个应用。它只能读取你的仓库。网页版使用另一个应用。

之后，你的头像和名字会代替**登录**。只输入 OpenDevelop 显示给你的代码，不要输入别人发给你的代码。

OpenDevelop 不会得到你的密码。它把登录信息保存在系统存放机密的地方，所以重新启动后仍然保持登录：

| 系统 | 保存位置 |
|---|---|
| Windows | 凭据管理器 |
| macOS | 钥匙串 |
| Linux | 桌面环境的密钥环，通过 `secret-tool` 程序访问。没有这个程序时，关闭 OpenDevelop 后需要重新登录 |

## 看不到私有仓库时 {#if-a-private-repository-is-missing}

OpenDevelop 只能看到你授权这个应用访问的私有仓库：

1. 点击菜单行里你的名字，选择**管理仓库访问权限**。
2. 在 GitHub 上选择账号或组织，再选择仓库。组织可能需要先批准。
3. 回到**打开 GitHub 仓库**，选择**刷新**。

## 退出登录 {#sign-out}

点击你的名字，选择**退出登录**。这会从你的电脑上删除登录信息。如果还要撤销授权，请在 [GitHub 的设置](https://github.com/settings/apps/authorizations)里移除 **OpenDevelop Desktop**。

本页根据源代码写成。还没有人在桌面版里用真实账号登录过，其他步骤我也还没有试过。
