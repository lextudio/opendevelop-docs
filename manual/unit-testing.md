# Unit testing

The **Unit Tests** pad finds the tests in your solution, runs them and shows which passed. It is on the left, next to the
**Projects** pad. If it is not visible, open it from the **View** menu.

## What the pad can run

The pad runs tests through [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro),
the test runner that is built into the test project itself. The older VSTest runner is not supported. That has a
consequence for the project templates: the **xUnit Test Project**, **MSTest Test Project** and **NUnit Test Project**
templates make VSTest projects, and the pad shows no tests for them.

Templates of newer .NET SDKs may offer the right runner as an option in the New Project window, such as an xUnit v3 choice or a
test runner option. The .NET 10 templates have no such option for xUnit and NUnit, so edit the project file:

- **xUnit:** reference `xunit.v3` instead of `xunit`, and set `OutputType` to `Exe` and `UseMicrosoftTestingPlatformRunner`
  to `true` in the project file. Remove the `Microsoft.NET.Test.Sdk` and `xunit.runner.visualstudio` references.
- **MSTest:** set `EnableMSTestRunner` to `true` and `OutputType` to `Exe`.

After you change the project file, close the solution and open it again. The pad does not see the change until then. This is
a known limitation of the pad.

## Run tests

![The Unit Tests pad after a successful run](images/unit-tests.png)

Build the solution first, because the pad lists the tests of the last build. Then use the **Test** menu:

| To do this | Command |
|---|---|
| Run every test in the solution | **Test > Run all tests** |
| Run the tests of one project | **Test > Run tests in current project** |
| Stop a run | **Test > Stop tests** |

The same commands are in the toolbar of the pad. To run only some tests, right-click a project, class or test in the pad
and choose **Run tests**.

A green circle is a test that passed and a red one a test that failed. The line at the bottom of the pad counts them. The
**Output** pad, in its **Unit Tests** category, has the text of the run, with one line for each test.

## Debug a test

Right-click a test in the pad and choose **Run with debugger**. The debugger stops at the breakpoints you have set, as it
does for a program. See [Debugging](debugging.md).

## Go to a test

Right-click a test in the pad and choose **Goto definition** to open its source.

## Options

**Tools > Options > Tools > Unit Tests** has the options of the pad.
