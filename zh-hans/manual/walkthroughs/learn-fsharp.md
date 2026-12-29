<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 学习 F#

先马上试一行代码，再写一个小程序，用到联合类型、两个文件和一个断点。

这是 IDE 中的学习导览**学习 F#**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 打开 F# Interactive {#interactive}

F# Interactive 会立即运行你输入的代码，不需要项目。它在“终端”面板中打开。

IDE 中的按钮：**F# Interactive**

## 2. 试几行代码 {#try}

在 F# Interactive 中输入下面两行，每行之后按 Enter：

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

结果是 3 和 55。两个分号表示输入结束，\|> 把一个值传给下一个函数。然后把这一步标记为已完成。

## 3. 创建 F# 程序 {#create}

选择“文件 > 新建 > 解决方案”。在窗口中选择“控制台应用”（Console App），把语言设为 F#，输入名称并创建解决方案。

## 4. 编写程序 {#write}

从“项目”面板打开 Program.fs，用下面这些行替换其内容：

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape 是联合类型：它的值要么是圆，要么是矩形。match 为每种情况写一行。

## 5. 运行程序 {#run}

按 F5。“终端”面板会显示两个图形和它们的面积：3.1 和 6.0。

## 6. 让编译器找出遗漏 {#case}

在含有 Circle of radius 的那一行下面加上这一行：

```fsharp
    | Square of side: float
```

现在 match 处出现警告：缺少 Square 这种情况。在含有 \| Circle radius 的那一行下面加上这一行，警告就会消失：

```fsharp
    | Square side -> side * side
```

然后把这一步标记为已完成。

## 7. 使用两个文件 {#files}

右键单击项目，选择“添加 > 新建项”，创建一个名为 Shapes.fs 的空文件。把 for 那一行以上的内容都移到这个文件，并在开头写上：

```fsharp
module Shapes
```

Program.fs 的第一行改为：

```fsharp
open Shapes
```

F# 按“项目”面板中的顺序编译文件，所以 Shapes.fs 必须在 Program.fs 上面。文件右键菜单中的“上移”和“下移”可以调整顺序。然后把这一步标记为已完成。

## 8. 在断点处停下 {#breakpoint}

单击 \| Circle radius 那一行左侧的边栏设置断点，然后按 F5。程序停下后，把鼠标指向 radius，或查看“局部变量”面板（视图 > 调试 > 局部变量）。F10 转到下一行，F5 继续运行。

## 9. 继续学习 {#more}

手册说明了 F# 项目有哪些功能，以及如何测试和格式化代码。

[打开手册](../fsharp.md)

## 更多内容 {#read-more}

- [C# 和 F# 交互窗口](../interactive.md)
