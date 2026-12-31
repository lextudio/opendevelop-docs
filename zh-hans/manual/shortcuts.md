# 键盘快捷键

从 6.0.1 起，可以在 **工具 > 选项 > 常规 > 键盘** 的 **方案** 中选择按键方案：

- **Visual Studio** 是默认方案，更新之后也是如此。它的按键列在从[文件](#files)开始的前几个表格中。
- **[SharpDevelop](#sharpdevelop)** 使用 6.0.0 的按键。选择它即可恢复原来的按键。
- **[Rider](#rider)** 使用该程序的按键。

您自己修改过的快捷键保持不变。您可以在同一页面上修改任意快捷键，并把自己的按键保存为自定义方案。

逗号表示按键依次按下，分号分隔功能相同的两个按键，`/` 分隔同一行中的多个命令。短横线表示没有按键。键盘和桌面环境可能会占用某些按键：参见 [macOS](#macos)、[Linux](#linux) 和 [Windows](#windows)。

## 文件 {#files}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 创建文件 | **文件 > 新建 > 文件** | Ctrl+N | Cmd+N |
| 创建解决方案 | **文件 > 新建 > 解决方案** | Ctrl+Shift+N | Cmd+Shift+N |
| 向项目添加新项 | **添加 > 新建项** | Ctrl+Shift+A | Cmd+Shift+A |
| 向项目添加现有文件 | **添加 > 现有项** | Alt+Shift+A | Cmd+Option+A |
| 打开文件 | **文件 > 打开 > 文件** | Ctrl+O | Cmd+O |
| 打开项目或解决方案 | **文件 > 打开 > 项目/解决方案** | Ctrl+Shift+O | Cmd+Shift+O |
| 保存 | **文件 > 保存** | Ctrl+S | Cmd+S |
| 全部保存 | **文件 > 全部保存** | Ctrl+Shift+S | Cmd+Shift+S |
| 关闭文件 | **文件 > 关闭 > 文件** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| 关闭解决方案 | **文件 > 关闭 > 解决方案** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 从磁盘重新加载文件 | **文件 > 重读文件** | – | – |
| 打印 | **文件 > 打印** | Ctrl+P | Cmd+P |

## 编辑 {#editing}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 撤销、重做 | **编辑 > 撤消**、**编辑 > 重做** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 剪切、复制、粘贴 | **编辑 > 剪切**、**复制**、**粘贴** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 从剪贴板历史粘贴 | **编辑 > 插入 > 从剪贴板环粘贴** | Ctrl+Shift+V | Cmd+Shift+V |
| 插入新的 GUID | **编辑 > 插入 > 插入新 GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| 全选 | **编辑 > 全选** | Ctrl+A | Cmd+A |
| 删除行 | **删除行** | Ctrl+Shift+L | Cmd+Shift+L |
| 用代码包围选中内容 | **编辑 > 格式化 > 用…包围** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| 注释选中内容 | **编辑 > 格式化 > 设为注释区** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| 缩进 | **编辑 > 格式化 > 缩进** | Ctrl+I | Cmd+I |
| 重新格式化 | **编辑 > 格式化 > 重新格式化** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| 删除并排序 using | **删除并对 using 排序** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| 显示快速修复 | 灯泡图标 | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| 折叠或展开光标处的代码块 | **编辑 > 折叠 > 展开文件夹** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| 折叠或展开所有代码块 | **编辑 > 折叠 > 展开所有文件夹** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| 折叠方法体 | **编辑 > 折叠 > 只显示定义** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## 搜索和导航 {#search-and-navigation}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 查找 | **搜索 > 查找** | Ctrl+Shift+F | Cmd+Shift+F |
| 查找下一个匹配项 | **搜索 > 查找下一个** | F3 | F3 |
| 替换 | **搜索 > 替换** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| 转到某行、类型或文件 | **搜索 > 转到** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| 转到定义 | **搜索 > 转到定义** | F12 | F12 |
| 转到类型的定义 | **转到类型定义** | – | – |
| 查找所有用法 | **搜索 > 查找引用** | Shift+F12 | Shift+F12 |
| 查找调用方 | **查找调用方** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| 转到实现 | **搜索 > 转到实现** | Ctrl+F12 | Cmd+F12 |
| 查找派生符号 | **搜索 > 查找派生符号** | F6 | F6 |
| 查找基符号 | **搜索 > 查找基符号** | Alt+Home | Option+Home |
| 转到匹配的括号 | **搜索 > 转到匹配的括号** | Ctrl+] | Cmd+] |
| 后退、前进 | **回退**、**向前** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| 重命名符号 | **搜索 > 重命名** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| 设置或取消书签 | **搜索 > 设置/取消书签** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| 转到下一个或前一个书签 | **搜索 > 下一书签**、**前一书签** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| 删除所有书签 | **搜索 > 清除所有书签** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## 生成和调试 {#building-and-debugging}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 生成解决方案 | **生成 > 生成解决方案** | Ctrl+Shift+B | Cmd+Shift+B |
| 重新生成解决方案 | **生成 > 重新生成解决方案** | Alt+F8 | Option+F8 |
| 生成或重新生成选中的项目 | **生成**菜单里针对项目的命令 | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| 停止正在进行的生成 | **生成 > 放弃生成** | Ctrl+Break; Pause | Cmd+Break; Pause |
| 运行，或在暂停后继续 | **调试 > 运行**、**继续调试** | F5 / F5 | F5 / F5 |
| 不带调试器运行 | **调试 > 运行（不调试）** | Ctrl+F5 | Option+F5 |
| 运行上次生成的结果 | **调试 > 运行最后一次成功生成** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 停止程序 | **调试 > 终止进程** | Shift+F5 | Shift+F5 |
| 暂停程序 | **调试 > 中断** | Ctrl+Alt+Break | Cmd+Option+Break |
| 附加到正在运行的程序 | **调试 > 附加进程** | Ctrl+Alt+P | Cmd+Option+P |
| 把代码更改应用到正在运行的程序 | **应用热重载更改** | Alt+F10 | Option+F10 |
| 逐过程、逐语句、跳出 | **调试 > 逐过程**、**逐语句**、**跳出** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| 单步进入该行中的某一个调用 | **逐语句执行特定函数** | Shift+Alt+F11 | Shift+Option+F11 |
| 设置或取消断点 | **调试 > 设置断点** | F9 | F9 |
| 调试时运行到插入符号所在的行（从 6.0.1 起） | **运行到光标处** | Ctrl+F10 | Cmd+F10 |
| 运行到插入符号所在的行并忽略断点 | **强制运行到光标处** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| 下一步执行另一行的语句 | **设置当前语句** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| 回到接下来要执行的行 | **显示下一语句** | Alt+Num * | Option+Num * |
| 在程序停止时查看某个值 | **快速监视** | Shift+F9 | Shift+F9 |
| 把代码发送到 [C# 或 F# 交互窗口](interactive.md) | **编辑 > 发送到 C# 交互窗口**、**发送到 F# 交互窗口** | Alt+Enter | Option+Enter |
| 监视表达式 | **调试 > 添加监视表达式** | Ctrl+F7 | Cmd+F7 |

从 6.0.1 起，在**项目**面板和调试器面板中，按 Shift+F10 或菜单键会打开上下文菜单。在编辑器中，菜单在插入符号处打开。

## 窗口和面板 {#windows-and-pads}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 显示“属性”面板 | **视图 > 属性** | F4 | F4 |
| 显示“项目”面板 | **视图 > 项目** | Ctrl+Alt+L | Cmd+Option+L |
| 显示“工具”面板 | **视图 > 工具** | Ctrl+Alt+X | Cmd+Option+X |
| 显示“输出”面板 | **视图 > 输出** | Ctrl+Alt+O | Cmd+Option+O |
| 显示“大纲”面板 | **视图 > 大纲** | Ctrl+Alt+T | Cmd+Option+T |
| 显示错误列表 | **视图 > 错误列表** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| 显示任务列表 | **视图 > 任务列表** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| 显示“搜索结果”面板 | **视图 > 工具 > 搜索结果** | – | – |
| 显示“书签”面板 | **视图 > 工具 > 书签** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| 显示“单元测试”面板 | **视图 > 工具 > 单元测试** | – | – |
| 显示“Git 更改”面板 | **视图 > Git 更改** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| 打开 Git Workbench | **Git Workbench** | – | – |
| 显示调试器面板：断点、调用堆栈、线程 | **视图 > 调试** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| 显示调试器面板：已装载的模块、寄存器、反汇编 | **视图 > 调试** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| 显示调试器面板：进程、控制台 | **视图 > 调试** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| 显示终端 | **视图 > 终端** | `` Ctrl+` `` | `` Control+` `` |
| 再开一个终端 | **视图 > 新建终端** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 转到下一个或前一个选项卡 | **窗口 > 下一个窗口**、**前一个窗口** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| 让预览选项卡保持打开 | **窗口 > 保持选项卡打开** | Ctrl+Alt+Home | Cmd+Option+Home |
| 全屏 | **全屏模式** | Alt+Shift+Enter | Option+Shift+Enter |
| 显示 Windows 窗体设计的代码 | **查看代码** | F7 | F7 |
| 打开选项 | **工具 > 选项** | – | – |
| 上下文帮助 | **帮助 > 上下文帮助** | F1 | F1 |
| 帮助主题 | **帮助 > 帮助主题** | Alt+F1 | Option+F1 |

## SharpDevelop 方案 {#sharpdevelop}

这些是 6.0.0 的按键。

### 文件 {#sd-files}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 创建文件 | **文件 > 新建 > 文件** | Ctrl+N | Cmd+N |
| 创建解决方案 | **文件 > 新建 > 解决方案** | Ctrl+Shift+N | Cmd+Shift+N |
| 打开文件 | **文件 > 打开 > 文件** | Ctrl+O | Cmd+O |
| 打开项目或解决方案 | **文件 > 打开 > 项目/解决方案** | Ctrl+Shift+O | Cmd+Shift+O |
| 保存 | **文件 > 保存** | Ctrl+S | Cmd+S |
| 全部保存 | **文件 > 全部保存** | Ctrl+Shift+S | Cmd+Shift+S |
| 关闭文件 | **文件 > 关闭 > 文件** | Ctrl+F4 | Cmd+F4 |
| 关闭解决方案 | **文件 > 关闭 > 解决方案** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 从磁盘重新加载文件 | **文件 > 重读文件** | Ctrl+Shift+U | Cmd+Shift+U |
| 打印 | **文件 > 打印** | Ctrl+P | Cmd+P |

### 编辑 {#sd-editing}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 撤销、重做 | **编辑 > 撤消**、**编辑 > 重做** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 剪切、复制、粘贴 | **编辑 > 剪切**、**复制**、**粘贴** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 从剪贴板历史粘贴 | **编辑 > 插入 > 从剪贴板环粘贴** | Ctrl+Shift+V | Cmd+Shift+V |
| 插入新的 GUID | **编辑 > 插入 > 插入新 GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| 全选 | **编辑 > 全选** | Ctrl+A | Cmd+A |
| 删除行 | **删除行** | Ctrl+D | Cmd+D |
| 用代码包围选中内容 | **编辑 > 格式化 > 用…包围** | Ctrl+J | Cmd+J |
| 注释选中内容 | **编辑 > 格式化 > 设为注释区** | Ctrl+/ | Cmd+/ |
| 缩进 | **编辑 > 格式化 > 缩进** | Ctrl+I | Cmd+I |
| 重新格式化 | **编辑 > 格式化 > 重新格式化** | Ctrl+Shift+I | Cmd+Shift+I |
| 显示快速修复 | 灯泡图标 | Ctrl+T | Cmd+T |
| 折叠或展开光标处的代码块 | **编辑 > 折叠 > 展开文件夹** | Ctrl+Shift+M | Cmd+Shift+M |
| 折叠或展开所有代码块 | **编辑 > 折叠 > 展开所有文件夹** | Ctrl+Shift+L | Cmd+Shift+L |
| 折叠方法体 | **编辑 > 折叠 > 只显示定义** | Ctrl+Shift+P | Cmd+Shift+P |

### 搜索和导航 {#sd-search-and-navigation}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 查找 | **搜索 > 查找** | Ctrl+Shift+F | Cmd+Shift+F |
| 查找下一个匹配项 | **搜索 > 查找下一个** | F3 | F3 |
| 替换 | **搜索 > 替换** | Ctrl+H | Control+H |
| 转到某行、类型或文件 | **搜索 > 转到** | Ctrl+G | Cmd+G |
| 转到定义 | **搜索 > 转到定义** | Ctrl+Enter | Cmd+Enter |
| 查找所有用法 | **搜索 > 查找引用** | F12 | F12 |
| 转到实现 | **搜索 > 转到实现** | Ctrl+F12 | Cmd+F12 |
| 查找派生符号 | **搜索 > 查找派生符号** | F6 | F6 |
| 查找基符号 | **搜索 > 查找基符号** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| 转到匹配的括号 | **搜索 > 转到匹配的括号** | Ctrl+B | Cmd+B |
| 重命名符号 | **搜索 > 重命名** | Ctrl+R | Cmd+R |
| 设置或取消书签 | **搜索 > 设置/取消书签** | Ctrl+M | Control+M |
| 转到下一个或前一个书签 | **搜索 > 下一书签**、**前一书签** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### 生成和调试 {#sd-building-and-debugging}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 生成解决方案 | **生成 > 生成解决方案** | F8 | F8 |
| 重新生成解决方案 | **生成 > 重新生成解决方案** | Alt+F8 | Option+F8 |
| 生成或重新生成选中的项目 | **生成**菜单里针对项目的命令 | F9 / Alt+F9 | F9 / Option+F9 |
| 停止正在进行的生成 | **生成 > 放弃生成** | Pause | Pause |
| 运行，或在暂停后继续 | **调试 > 运行**、**继续调试** | F5 / F5 | F5 / F5 |
| 不带调试器运行 | **调试 > 运行（不调试）** | Ctrl+F5 | Control+F5 |
| 运行上次生成的结果 | **调试 > 运行最后一次成功生成** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 停止程序 | **调试 > 终止进程** | Shift+F5 | Shift+F5 |
| 逐过程、逐语句、跳出 | **调试 > 逐过程**、**逐语句**、**跳出** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| 单步进入该行中的某一个调用 | **逐语句执行特定函数** | Shift+Alt+F11 | Shift+Option+F11 |
| 设置或取消断点 | **调试 > 设置断点** | F7 | F7 |
| 调试时运行到插入符号所在的行（从 6.0.1 起） | **运行到光标处** | Ctrl+F10 | Cmd+F10 |
| 运行到插入符号所在的行并忽略断点 | **强制运行到光标处** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| 在程序停止时查看某个值 | **快速监视** | Shift+F9 | Shift+F9 |
| 把代码发送到 [C# 或 F# 交互窗口](interactive.md) | **编辑 > 发送到 C# 交互窗口**、**发送到 F# 交互窗口** | Alt+Enter | Option+Enter |
| 监视表达式 | **调试 > 添加监视表达式** | Ctrl+F7 | Cmd+F7 |

### 窗口和面板 {#sd-windows-and-pads}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 显示“属性”面板 | **视图 > 属性** | F4 | F4 |
| 显示终端 | **视图 > 终端** | `` Ctrl+` `` | `` Control+` `` |
| 再开一个终端 | **视图 > 新建终端** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 转到下一个或前一个选项卡 | **窗口 > 下一个窗口**、**前一个窗口** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| 让预览选项卡保持打开 | **窗口 > 保持选项卡打开** | Ctrl+Alt+Home | Cmd+Option+Home |
| 上下文帮助 | **帮助 > 上下文帮助** | F1 | F1 |
| 帮助主题 | **帮助 > 帮助主题** | Alt+F1 | Option+F1 |

## Rider 方案 {#rider}

这里只列出在该方案中设有按键的命令。

### 文件 {#rider-files}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 创建文件 | **文件 > 新建 > 文件** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| 打开文件 | **文件 > 打开 > 文件** | Ctrl+O | Cmd+O |
| 打开项目或解决方案 | **文件 > 打开 > 项目/解决方案** | Ctrl+Shift+O | Cmd+Shift+O |
| 保存 | **文件 > 保存** | Ctrl+S | Cmd+S |
| 全部保存 | **文件 > 全部保存** | Ctrl+Shift+S | Cmd+Shift+S |
| 关闭文件 | **文件 > 关闭 > 文件** | Ctrl+F4 | Cmd+F4 |
| 关闭解决方案 | **文件 > 关闭 > 解决方案** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| 打印 | **文件 > 打印** | Ctrl+P | Cmd+P |

### 编辑 {#rider-editing}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 撤销、重做 | **编辑 > 撤消**、**编辑 > 重做** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| 剪切、复制、粘贴 | **编辑 > 剪切**、**复制**、**粘贴** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| 从剪贴板历史粘贴 | **编辑 > 插入 > 从剪贴板环粘贴** | Ctrl+Shift+V | Cmd+Shift+V |
| 插入新的 GUID | **编辑 > 插入 > 插入新 GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| 全选 | **编辑 > 全选** | Ctrl+A | Cmd+A |
| 用代码包围选中内容 | **编辑 > 格式化 > 用…包围** | Ctrl+Alt+T | Cmd+Option+T |
| 注释选中内容 | **编辑 > 格式化 > 设为注释区** | Ctrl+/ | Cmd+/ |
| 缩进 | **编辑 > 格式化 > 缩进** | Ctrl+Alt+I | Cmd+Option+I |
| 重新格式化 | **编辑 > 格式化 > 重新格式化** | Ctrl+Alt+L | Cmd+Option+L |
| 显示快速修复 | 灯泡图标 | Alt+Enter | Option+Enter |
| 折叠或展开光标处的代码块 | **编辑 > 折叠 > 展开文件夹** | Ctrl+. | Cmd+. |
| 折叠或展开所有代码块 | **编辑 > 折叠 > 展开所有文件夹** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| 折叠方法体 | **编辑 > 折叠 > 只显示定义** | Ctrl+Shift+P | Cmd+Shift+P |

### 搜索和导航 {#rider-search-and-navigation}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 查找 | **搜索 > 查找** | Ctrl+Shift+F | Cmd+Shift+F |
| 查找下一个匹配项 | **搜索 > 查找下一个** | F3 | F3 |
| 替换 | **搜索 > 替换** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| 转到某行、类型或文件 | **搜索 > 转到** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| 转到定义 | **搜索 > 转到定义** | Ctrl+B | Cmd+B |
| 转到类型的定义 | **转到类型定义** | Ctrl+Shift+B | Cmd+Shift+B |
| 查找所有用法 | **搜索 > 查找引用** | Alt+F7 | Option+F7 |
| 转到实现 | **搜索 > 转到实现** | Ctrl+Alt+B | Cmd+Option+B |
| 查找派生符号 | **搜索 > 查找派生符号** | F6 | F6 |
| 查找基符号 | **搜索 > 查找基符号** | Ctrl+U | Cmd+U |
| 转到匹配的括号 | **搜索 > 转到匹配的括号** | Ctrl+Shift+M | Cmd+Shift+M |
| 后退、前进 | **回退**、**向前** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| 重命名符号 | **搜索 > 重命名** | Shift+F6 | Shift+F6 |
| 设置或取消书签 | **搜索 > 设置/取消书签** | F11 | F11 |

### 生成和调试 {#rider-building-and-debugging}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 生成解决方案 | **生成 > 生成解决方案** | Ctrl+F9 | Cmd+F9 |
| 停止正在进行的生成 | **生成 > 放弃生成** | Pause | Pause |
| 运行，或在暂停后继续 | **调试 > 运行**、**继续调试** | Shift+F9 / F9 | Shift+F9 / F9 |
| 不带调试器运行 | **调试 > 运行（不调试）** | Shift+F10 | Shift+F10 |
| 运行上次生成的结果 | **调试 > 运行最后一次成功生成** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| 停止程序 | **调试 > 终止进程** | Ctrl+F2 | Cmd+F2 |
| 附加到正在运行的程序 | **调试 > 附加进程** | Ctrl+Alt+F5 | – |
| 逐过程、逐语句、跳出 | **调试 > 逐过程**、**逐语句**、**跳出** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| 单步进入该行中的某一个调用 | **逐语句执行特定函数** | Shift+F7 | Shift+F7 |
| 设置或取消断点 | **调试 > 设置断点** | Ctrl+F8 | Cmd+F8 |
| 调试时运行到插入符号所在的行（从 6.0.1 起） | **运行到光标处** | Alt+F9 | Option+F9 |
| 运行到插入符号所在的行并忽略断点 | **强制运行到光标处** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| 在程序停止时查看某个值 | **快速监视** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| 把代码发送到 [C# 或 F# 交互窗口](interactive.md) | **编辑 > 发送到 C# 交互窗口**、**发送到 F# 交互窗口** | Ctrl+\\ | Cmd+\\ |
| 监视表达式 | **调试 > 添加监视表达式** | Ctrl+F7 | Cmd+F7 |

### 窗口和面板 {#rider-windows-and-pads}

| 要做什么 | 命令 | Windows, Linux | macOS |
|---|---|---|---|
| 显示“属性”面板 | **视图 > 属性** | F4 | F4 |
| 显示“项目”面板 | **视图 > 项目** | Alt+1 | Cmd+1 |
| 显示“输出”面板 | **视图 > 输出** | Alt+4 | Cmd+4 |
| 显示“大纲”面板 | **视图 > 大纲** | Alt+7 | Cmd+7 |
| 显示错误列表 | **视图 > 错误列表** | Alt+6 | Cmd+6 |
| 显示“搜索结果”面板 | **视图 > 工具 > 搜索结果** | Alt+3 | Cmd+3 |
| 显示“书签”面板 | **视图 > 工具 > 书签** | Shift+F11 | Shift+F11 |
| 显示“单元测试”面板 | **视图 > 工具 > 单元测试** | Alt+Shift+8 | Cmd+Shift+8 |
| 显示“Git 更改”面板 | **视图 > Git 更改** | Alt+0 | Cmd+0 |
| 打开 Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| 显示调试器面板：断点、调用堆栈、线程 | **视图 > 调试** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| 显示终端 | **视图 > 终端** | Alt+F12 | Option+F12 |
| 再开一个终端 | **视图 > 新建终端** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| 转到下一个或前一个选项卡 | **窗口 > 下一个窗口**、**前一个窗口** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| 让预览选项卡保持打开 | **窗口 > 保持选项卡打开** | Ctrl+Alt+Home | Cmd+Option+Home |
| 打开选项 | **工具 > 选项** | Ctrl+Alt+S | Cmd+Option+S |
| 上下文帮助 | **帮助 > 上下文帮助** | F1 | F1 |
| 帮助主题 | **帮助 > 帮助主题** | Alt+F1 | Option+F1 |

## macOS {#macos}

在表格中，macOS 列按 Mac 上的名称列出按键。凡是 Command 键起作用的地方，Control 键同样起作用，因此 macOS 为自己保留 Command 组合的按键用 Control 书写。

- 在按住 Fn 之前，或者在 macOS 的键盘设置中打开**将 F1、F2 等键用作标准功能键**之前，F 键控制的是 Mac 本身。
- macOS 按 F11 显示桌面。请在键盘设置中更改该按键，或给命令分配其他按键。
- Mac 键盘没有 Pause 或 Break 键。

## Linux {#linux}

Linux 的按键与 Windows 相同。桌面环境可能在 OpenDevelop 收到之前就占用某个按键。例如在 Ubuntu 上，Ctrl+Alt+T 打开终端，Ctrl+Alt+L 可能锁定屏幕，Ctrl+Alt+F10 不会传到程序，Ctrl+Alt+Left 和 Ctrl+Alt+Right 可能切换工作区，Alt+F7、Alt+F8 和 Alt+F10 用于移动、调整大小和最大化窗口。请在**工具 > 选项 > 常规 > 键盘**中给命令分配其他按键，或更改桌面的快捷键。

## Windows {#windows}

AltGr 加字母始终输入对应的字符。需要使用 Ctrl+Alt 快捷键时，请按左侧的 Alt 键。
