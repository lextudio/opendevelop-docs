<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 第一个控制台程序

写一个猜数字游戏，玩一玩，再看看它的内部。

这是 IDE 中的学习导览**第一个控制台程序**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。

## 1. 新建控制台程序 {#create}

选择“控制台应用”（Console App），输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 编写游戏 {#write}

从“项目”面板打开 Program.cs，把其中的内容换成这几行：

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("1 到 10 之间的数字：");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "太小了" : guess > secret ? "太大了" : "猜对了！");
}
```

## 3. 运行程序 {#run}

按 F5。程序会在“终端”面板中让你输入一个数字。单击那里，输入数字并按 Enter，直到猜对为止。

IDE 中的按钮：**开始调试**

## 4. 在断点处停下 {#breakpoint}

单击 int.TryParse 那一行左侧的边栏设置断点，然后按 F5。程序会停在这一行。把鼠标指向 secret，还没猜就能知道答案。F5 继续运行，F10 执行到下一行。

## 更多内容 {#read-more}

- [你的第一个项目](../first-project.md)
- [调试](../debugging.md)
