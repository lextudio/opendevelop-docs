<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Write a web API

Answer requests of other programs with JSON, and debug a request.

This is the walkthrough **Write a web API** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a web API {#create}

Choose ASP.NET Core Web API, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Add an address {#write}

Open Program.cs from the Projects pad and add this line above app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

The part in braces is taken from the address, and what you return becomes JSON.

## 3. Try it {#run}

Press F5. The Terminal pad shows the address of the server, such as `http://localhost:5241`. Open it in the browser with /hello/Ada at its end. The answer has a greeting and the time.

Button in the IDE: **Start Debugging**

## 4. Debug a request {#breakpoint}

Stop the program with Shift+F5. Click new in your line, press F9 to set a breakpoint there, and press F5. Load the address in the browser again: the program stops, and the Local variables pad shows the name. F5 sends the answer.

## 5. Describe the API to others {#openapi}

While the program runs, open /openapi/v1.json in the browser. This document lists all addresses with their parameters, and other tools can read it. The file that ends in .http has sample requests.

Then mark this step as done.

## Read more {#read-more}

- [Web projects](../web-projects.md)
