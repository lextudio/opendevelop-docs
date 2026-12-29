<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 编写 TypeScript 程序

创建、运行并调试一个 Node.js 程序。需要先安装 Node.js。

这是 IDE 中的学习导览**编写 TypeScript 程序**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建程序 {#create}

选择“文件 > 新建 > 解决方案”。在窗口中选择 Node Project，把语言设为 TypeScript，输入名称并创建解决方案。

## 2. 编写程序 {#write}

打开 src 文件夹中的 index.ts，用下面这些行替换其内容：

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

补全名称和标出错误由 TypeScript 语言服务器提供，只需安装一次。保存文件，打开“终端”面板，运行下面这一行，然后重新启动 OpenDevelop：

```bash
npm install -g @typescript/native-preview
```

没有这个服务器时，编辑器只给文本着色，请跳过下一步。

## 3. 让编译器找出错误 {#type}

在 words 列表中加入数字 7。编辑器会在把 words 传给 longest 的地方标出错误，因为这个函数只接受文本。再把这个数字删掉。

然后把这一步标记为已完成。

## 4. 运行程序 {#run}

按 F5。第一次生成时会用 npm 下载 TypeScript 编译器，所以需要更长时间。程序输出 apple。

## 5. 在断点处停下 {#breakpoint}

单击 return 那一行左侧的边距设置断点，然后按 F5。程序会停在那里，“局部变量”面板（视图 > 调试 > 局部变量）显示 list。F5 继续运行。

## 更多内容 {#read-more}

- [项目和解决方案](../projects.md#node-projects)
- [调试](../debugging.md)
