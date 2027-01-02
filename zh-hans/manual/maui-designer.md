# .NET MAUI 设计器

.NET MAUI 设计器在 macOS、Windows 和 Linux 上把 MAUI 页面显示为一张可以修改的画面。

> **新增，预览版。**此插件包含在 [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 的 `v6.0.2` 版本中，适用于 OpenDevelop 6.0.0 及更高版本。请按照[扩展插件](extra-addins.md)中的说明，从**插件管理器**安装。绘制页面的程序是采用 GPL 3.0 许可证的独立程序；软件包中指明了其源代码。

## 所需条件 {#what-you-need}

- **macOS：**无需其他内容。
- **Windows：**[Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8。
- **Linux：**GTK 4.12 或更高版本。

没有 Windows App Runtime 或 GTK 时，可以编辑页面的 XAML，但不会绘制页面。

## 设计页面 {#design-a-page}

打开 MAUI 页面的 `.xaml` 文件，选择**设计**视图。

- 单击元素以选中它。**属性**面板和**文档大纲**会随之更新。
- 把元素从**工具箱**拖到页面中。
- 拖动元素以移动它。拖动控制点以改变大小。在堆叠布局中，移动会改变顺序。
- 删除、剪切、复制、粘贴和撤消可通过按键和右键菜单完成。
- 双击文本即可就地修改。
- 画面上方的列表提供手机、平板电脑和桌面的尺寸，以及浅色和深色主题。

每项更改都会写入页面的 XAML。

## 已知问题 {#known-issues}

- 画面与 XAML 并排显示时，只有单击进入 XAML 后它才显示更改。更改不会丢失。
- MAUI XAML 没有代码补全。
- 不包括 Android 模拟器和 iOS 模拟器中的预览。
- 在缩放比例不同的两个屏幕上，其中一个屏幕上的画面可能显得模糊。

## 试过什么 {#what-was-tried}

开发者在 Ubuntu (ARM64) 上的 OpenDevelop 6.0.2 中用插件管理器安装了此插件。页面用 GTK 绘制，选中了一个按钮，修改了它的文本，并保存了文件。在 Windows 上，他们使用发布前夕的构建，用鼠标选择、移动和缩放按钮，并执行撤消。在 macOS 上，他们在 OpenDevelop 6.0.1 中试过一个较早的构建。我没有试过此插件。
