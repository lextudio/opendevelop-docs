<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Your first web page

Write a small web server and open its page in the browser.

This is the walkthrough **Your first web page** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a web project {#create}

Choose ASP.NET Core Empty, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Write the page {#write}

Open Program.cs from the Projects pad. Replace the line with app.MapGet with this one:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Run the program {#run}

Press F5. The web server starts, and your page opens in the browser.

Button in the IDE: **Start Debugging**

## 4. Add a second address {#address}

Stop the program with Shift+F5 and add this line above app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Press F5 again and add /time to the address in the browser. Each time you load the page, it shows the new time. Then mark this step as done.

## Read more {#read-more}

- [Web projects](../web-projects.md)
