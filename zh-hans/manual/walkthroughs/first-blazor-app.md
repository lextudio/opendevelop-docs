<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 用 Blazor 编写 Web 应用

用 C# 编写一个能响应用户操作的页面，不需要 JavaScript。

这是 IDE 中的学习导览**用 Blazor 编写 Web 应用**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建 Blazor 应用 {#create}

选择“Blazor Web 应用”（Blazor Web App），输入名称并创建解决方案。

IDE 中的按钮：**新建解决方案**

## 2. 查看示例页面 {#run}

按 F5，应用会在浏览器中打开。Counter 页面上的按钮会运行 Components/Pages/Counter.razor 中的 C# 方法。

IDE 中的按钮：**开始调试**

## 3. 添加页面 {#page}

按 Shift+F5 停止程序。在 Components/Pages 文件夹中创建一个名为 Greeting.razor 的空文件，写入下面这些行：

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind 把文本框和变量双向连接起来。

## 4. 添加指向它的链接 {#link}

打开 Components/Layout/NavMenu.razor，在 \</nav> 上方加入下面这些行：

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

按 F5，选择 Greeting 并输入一个名字。下面的文字会随着每次按键改变。

然后把这一步标记为已完成。

## 5. 在断点处停下 {#breakpoint}

在 Counter.razor 中，单击 currentCount++ 那一行左侧的边距设置断点。按 F5，再单击 Counter 页面上的按钮：程序会停在这一行。F5 继续运行。

## 更多内容 {#read-more}

- [Web 项目](../web-projects.md)
