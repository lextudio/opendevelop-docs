<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 编写 Web API

用 JSON 回答其他程序的请求，并调试一个请求。

这是 IDE 中的学习导览**编写 Web API**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建 Web API {#create}

选择 ASP.NET Core Web API，输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 添加一个地址 {#write}

从“项目”面板打开 Program.cs，在 app.Run 上方加入这一行：

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

大括号中的部分取自地址，返回的内容会变成 JSON。

## 3. 试一试 {#run}

按 F5。“终端”面板显示服务器的地址，例如 `http://localhost:5241`。在末尾加上 /hello/Ada，然后在浏览器中打开。回答中有问候语和时间。

IDE 中的按钮：**开始调试**

## 4. 调试一个请求 {#breakpoint}

按 Shift+F5 停止程序。单击你那一行中的 new，按 F9 在那里设置断点，然后按 F5。在浏览器中重新加载该地址：程序会停下来，“局部变量”面板显示 name。F5 会发出回答。

## 5. 向他人描述 API {#openapi}

程序运行时，在浏览器中打开 /openapi/v1.json。这个文档列出所有地址及其参数，其他工具可以读取它。扩展名为 .http 的文件中有示例请求。

然后把这一步标记为已完成。

## 更多内容 {#read-more}

- [Web 项目](../web-projects.md)
