# 自动化操作 OpenDevelop

OpenDevelop 内置一个 DevFlow 代理。脚本可以启动 IDE、打开项目、生成并读取结果。OpenDevelop 的文档就用它来截图，并检查手册里提到的每个菜单命令和快捷键是否存在。脚本在[文档仓库](https://github.com/lextudio/opendevelop-docs)的 `tests` 文件夹里。

## 为脚本启动 IDE {#start-the-ide-for-a-script}

用以下设置启动程序：

| 设置 | 原因 |
|---|---|
| 环境变量 `DEVFLOW_AGENT_PORT=<port>` | 代理的端口。默认是 9299。 |
| 环境变量 `OD_TEST_MODE=1` | 跳过启动画面和首次运行时的提问。 |
| 参数 `-configdir:<folder>` | 为设置指定一个新文件夹，这样你自己的设置既不会被读取也不会被改动。 |
| 参数 `-addindir:<folder>` | 从某个文件夹多加载一个插件。可选。 |

选一个空闲端口，等到代理响应 `GET /api/v1/agent/status`，然后再多等几秒：启动过程中发请求可能阻塞 IDE。

## IDE 的动作 {#actions-of-the-ide}

IDE 提供 500 多个自定义动作。`GET /api/v1/invoke/actions` 列出它们。名称都以 `od.` 开头。这些页面用到过的一部分：

| 动作 | 作用 |
|---|---|
| `od.new-solution-dialog`、`od.new-solution-dialog.create` | 打开“新建项目”窗口，填写并提交。 |
| `od.open-solution`、`od.open-file` | 打开解决方案和文件。 |
| `od.build-solution` | 生成并返回错误。 |
| `od.run-project`、`od.run-output` | 运行启动项目并读取其控制台输出。 |
| `od.debug.set-breakpoint`、`od.debug.start`、`od.debug.locals` | 调试。 |
| `od.menu.describe-path` | 列出某个插件树路径下的菜单项，例如 `/SharpDevelop/Workbench/MainMenu/Build`。 |
| `od.unit-test.tree`、`od.unit-test.run` | “单元测试”面板。 |
| `od.forms-designer.*`、`od.wpf-designer.*` | 操作可视化设计器。 |

用 `POST /api/v1/invoke/actions/<name>` 调用动作，请求体为 `{"args":[...]}`。在返回结果里检查 `success` 和 `returnValue`；没有任何反应并不代表成功。

IDE 的窗口和控件树在 `GET /api/v1/ui/tree`。其中的边界坐标相对于窗口内容区。菜单和其他弹出窗口是类型为 `PopupRoot` 的独立节点。`GET /api/v1/ui/screenshot?id=<id>` 按 id 给窗口截图。在 macOS 上它只显示程序自己的窗口，屏幕锁定时得到的是空白图片。

## IDE 里的租约 {#the-lease-in-the-ide}

IDE 和其他代理一样要求租约：没有持有租约就发改动请求，会得到 "Another DevFlow session is driving this app" 的回应，即使根本没人持有租约。参见 [HTTP API](http-api.md#lease)。IDE 只有在以 `OD_TEST_MODE=1` 启动时才关闭这项检查，文档脚本用的就是这种方式，所以它们从不申领租约。没有该变量时，请先申领租约。
