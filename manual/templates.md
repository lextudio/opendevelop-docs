# Project types and languages

**File > New > Solution** opens the New Project window. Its templates come from the .NET SDK that is selected in
**Tools > Options > General > .NET SDK**, so the list is the one `dotnet new list` shows for that SDK. Templates that you
add with `dotnet new install` appear too. On the build used for this page, the window listed 238 templates.

![The New Project window with the Console App template selected](images/new-project.png)

## Find a template

- **Search box.** Type part of a name, such as `console` or `blazor`. The line below the list says how many templates match.
- **Project type.** The tree on the left narrows the list to one group, such as **Console**, **Blazor**, **WPF**,
  **WinForms**, **MAUI**, **Test** or **Web API**. **All project types** shows everything.
- **Language box.** The box next to the search field lists the languages in which the selected template exists. C# is
  listed first. Console App, for example, also offers F# and VB. The box is empty until you select a template. A project
  in F# or VB was not created for this page.

Select a template to see its description, its short name (the name you would give to `dotnet new`) and its group.

## Set it up

1. Enter the project name and check the location, especially the first time you open the window. The line at the bottom,
   **Create in**, shows the folder that will be created.
2. Leave **Create directory for solution** selected to put the solution file in a folder of its own.
3. Set the **Template options** if you need to. They are the options of the template itself. A console app, for example,
   offers the framework, the language version, and whether to use top-level statements. The box **Additional template
   options (advanced)** takes any other options as you would type them after `dotnet new`.
4. Choose **Create**. The button stays disabled until the name and location are valid.

## Which template for which job

| You want | Look for |
|---|---|
| A command-line program | **Console App** |
| A library to share code | **Class Library** |
| A Windows desktop app | **WPF Application** or **Windows Forms App**; see [UI frameworks](../ui-framework/README.md) |
| A web site or service | **ASP.NET Core** templates, **Blazor Web App**, **Web API**, **Worker Service** |
| Tests | **xUnit**, **MSTest** or **NUnit** test projects; see [Unit testing](unit-testing.md) |
| A phone or cross-platform app | **.NET MAUI**, **Avalonia**, **Uno Platform** |

The designers for WPF and Windows Forms are described in [Visual designers](designers.md).
