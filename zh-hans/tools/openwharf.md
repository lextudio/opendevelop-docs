# OpenWharf {#openwharf}

OpenWharf 管理容器。它就是 OpenDevelop 的容器管理器插件，单独运行，不带 IDE。请先读[独立工具](README.md)了解它的状态：它只在 Apple 芯片的 macOS 上生成并试过，目前没有可下载的内容。

## 可以做什么 {#what-you-can-do}

- 查看和管理容器、镜像、卷和网络。
- 查看它们占用多少空间，并清理不再需要的内容。
- 打开含有 Dockerfile 和 Compose 文件的文件夹，在代码编辑器中编辑。编辑器接受的文件名与 [IDE](../manual/dockerfile.md#which-files) 相同。
- 从 Dockerfile 或 Compose 文件的行跳到它们所指的镜像和容器。这靠行上方的 CodeLens 完成。

## 没有的功能 {#what-it-does-not-have}

OpenWharf 只显示这些工作需要的窗口：编辑器、文件夹视图、终端、选项和主题。没有项目、没有生成，也没有调试器。

## 没有试过的内容 {#not-tried}

- Windows 和 Linux。
- 换成我用的以外的容器引擎会怎样。本页还没有写明对引擎的要求。

## 另请参阅 {#see-also}

- [Dockerfile 高亮和补全](../manual/dockerfile.md)：IDE 中同样的编辑器支持。
