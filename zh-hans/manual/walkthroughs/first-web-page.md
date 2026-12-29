<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 第一个网页

写一个小型 Web 服务器，并在浏览器中打开它的页面。

这是 IDE 中的学习导览**第一个网页**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 新建 Web 项目 {#create}

选择 ASP.NET Core Empty，输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 编写页面 {#write}

从“项目”面板打开 Program.cs，把 app.MapGet 那一行换成这一行：

```csharp
app.MapGet("/", () => Results.Content("<h1>你好！</h1>", "text/html; charset=utf-8"));
```

## 3. 运行程序 {#run}

按 F5。Web 服务器会启动，你的页面会在浏览器中打开。

IDE 中的按钮：**开始调试**

## 4. 添加第二个地址 {#address}

按 Shift+F5 停止程序，在 app.Run 上方加入这一行：

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

再按 F5，并在浏览器的地址末尾加上 /time。每次加载页面，都会显示新的时间。然后把这一步标记为已完成。

## 更多内容 {#read-more}

- [Web 项目](../web-projects.md)
