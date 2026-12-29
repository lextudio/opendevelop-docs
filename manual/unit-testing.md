# Unit testing

The **Unit Tests** pad finds the tests in your solution, runs them and shows which passed. It is on the left, next to the
**Projects** pad. If it is not visible, open it from the **View** menu.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Test your code](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Use Microsoft.Testing.Platform {#microsoft-testing-platform}

The pad runs tests through [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro),
the test runner that is built into the test project itself. The older VSTest runner is not supported. That has a
consequence for the project templates: the **xUnit Test Project**, **MSTest Test Project** and **NUnit Test Project**
templates of the .NET 10 SDK make VSTest projects. The pad lists their tests from the source, but it cannot run them and
says so, with a link to this section.

### A new project {#a-new-project}

Templates of newer .NET SDKs may offer the right runner as an option in the New Project window, such as an xUnit v3 choice
or a test runner option for MSTest and NUnit. Choose it there. The .NET 10 templates have no such option for xUnit and NUnit,
so change the project file after you create the project.

### An existing VSTest project {#an-existing-vstest-project}

Change the project file, as follows, and set `OutputType` to `Exe` in all three cases:

- **xUnit:** reference `xunit.v3` instead of `xunit`, and set `UseMicrosoftTestingPlatformRunner` to `true`. Remove the
  `Microsoft.NET.Test.Sdk` and `xunit.runner.visualstudio` references.
- **MSTest:** set `EnableMSTestRunner` to `true`.
- **NUnit:** set `EnableNUnitRunner` to `true`.

Then build the solution. The pad picks the project up after the build.

In OpenDevelop 6.0.0 and earlier, the pad does not see the change until you close the solution and open it again.

## Run tests {#run-tests}

![The Unit Tests pad after a successful run](images/unit-tests.png)

Build the solution first, because the pad lists the tests of the last build. Then use the menu **Analysis > Test**:

| To do this | Command |
|---|---|
| Run every test in the solution | **Analysis > Test > Run all tests** |
| Run the tests of one project | **Analysis > Test > Run tests in current project** |
| Stop a run | **Analysis > Test > Stop tests** |

The same commands are in the toolbar of the pad. To run only some tests, right-click a project, class or test in the pad
and choose **Run tests**.

A green circle is a test that passed and a red one a test that failed. The line at the bottom of the pad counts them. The
**Output** pad, in its **Unit Tests** category, has the text of the run, with one line for each test.

## Debug a test {#debug-a-test}

Right-click a test in the pad and choose **Run with debugger**. The debugger stops at the breakpoints you have set, as it
does for a program, and at the line of the test where an assertion fails. See [Debugging](debugging.md).

## Go to a test {#go-to-a-test}

Right-click a test in the pad and choose **Goto definition** to open its source.

## Options {#options}

**Tools > Options > Tools > Unit Tests** has the options of the pad.
