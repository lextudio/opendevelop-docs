<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Write a web app with Blazor

Build a page that reacts to the user, in C# and without JavaScript.

This is the walkthrough **Write a web app with Blazor** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a Blazor app {#create}

Choose Blazor Web App, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Look at the sample pages {#run}

Press F5. The app opens in the browser. The button on the page Counter runs the C# method in Components/Pages/Counter.razor.

Button in the IDE: **Start Debugging**

## 3. Add a page {#page}

Stop the program with Shift+F5. In the folder Components/Pages, create an empty file named Greeting.razor and write these lines into it:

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

@bind connects the text box with the variable in both directions.

## 4. Add a link to it {#link}

Open Components/Layout/NavMenu.razor and add these lines above \</nav>:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Press F5, choose Greeting and type a name. The text below changes with every key.

Then mark this step as done.

## 5. Stop at a breakpoint {#breakpoint}

In Counter.razor, click in the margin to the left of the line with currentCount++ to set a breakpoint. Press F5 and click the button of the page Counter: the program stops at this line. F5 continues.

## Read more {#read-more}

- [Web projects](../web-projects.md)
