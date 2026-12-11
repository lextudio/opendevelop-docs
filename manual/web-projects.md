# Web projects

This page creates an ASP.NET Core Web API project, runs it and calls it. Other web templates, such as **Blazor Web App**
and the Razor Pages templates, are created the same way. They were not run for this page.

## Create the project

1. Choose **File > New > Solution**.
2. Search for `web api` and select **ASP.NET Core Web API**.
3. Enter a name, check the location, and choose **Create**. See [Project types and languages](templates.md).

The project has a `Program.cs` that maps a `/weatherforecast` endpoint, an `.http` file with a sample request, and
`Properties/launchSettings.json`. In the version used for this page, the template also enables an OpenAPI document at
`/openapi/v1.json` while the app runs in the Development environment.

## Set the ports

`Properties/launchSettings.json` holds the addresses that the app listens on. In the version used for this page, a project
created in OpenDevelop gets the port `0` in every address:

```json
"applicationUrl": "http://localhost:0"
```

The app then stops at start with the message "Dynamic port binding is not supported when binding to localhost". Replace the
ports with fixed numbers in both profiles, for example:

```json
"applicationUrl": "http://localhost:5100"
```

and, in the `https` profile, `"https://localhost:7100;http://localhost:5100"`. Save the file before you run the project.

## Run and call it

1. Choose **Build > Build Solution**.
2. Choose **Debug > Run without debugger**. The app starts with `dotnet` and keeps running.
3. Open `http://localhost:5100/weatherforecast` in a browser, or send the request in the `.http` file. The answer is a JSON
   list of five forecasts. `http://localhost:5100/openapi/v1.json` returns the OpenAPI document.

To stop on a breakpoint, for example in the `/weatherforecast` handler in `Program.cs`, start with **Debug > Run** instead. This was not tried for this page; breakpoints are described in
[Debugging](debugging.md).

## Edit and build

The code of a web project is plain C#. The editor, the Error List and the build work as for a console app; see
[Editing code](editor.md) and [Building](building.md).
