# Python

The Python AddIn adds completion, checks, running, debugging and tests for Python files and projects.

> **New and preview.** The AddIn is part of release `v6.0.2` of [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)
> and works with OpenDevelop 6.0.0 and later. Install it from the **AddIn Manager**, as [Extra AddIns](extra-addins.md) describes.

## What you need {#what-you-need}

The AddIn does not contain Python or its tools. Install them yourself:

- **Python.**
- **ty**, for completion, type checks and navigation: `uv tool install ty`. Without it a Python file is colored, and the
  **Error List** says that ty is needed.
- **Ruff**, for lint fixes and formatting. Without it, ty works alone and nothing says that Ruff is missing.
- **debugpy**, for debugging, installed in the Python that runs your program: `python -m pip install debugpy`.
- **pytest**, for tests.

OpenDevelop uses the virtual environment (`.venv` or `venv`) beside your file or above it, and otherwise `python3` on the
`PATH`. Choose another one in **Tools > Options > Python**.

## Run and debug a file {#run-and-debug-a-file}

Open a `.py` file and choose **Debug > Run Python File** to run it in the terminal, or **Debug > Debug Python File** to debug
it with breakpoints, stepping, **Call Stack**, **Locals** and **Watch**. Both are also in the right-click menu of the editor.

**Debug > Attach to debugpy...** connects to a program that you started with `python -m debugpy --listen 5678 app.py`.

The page **Tools > Options > Python** holds the interpreter, the arguments of your program, **Just My Code**, where the output
goes, and whether the packages of a project are installed when it opens.

## Projects {#projects}

The New Project window has a **Python Application** template. It makes a `.pyproj` project with a `main.py`. **F5** debugs it,
and **Ctrl+F5** runs it. In the **Project** menu, **Create Python Environment** makes a virtual environment, and **Select Python
Interpreter** chooses the interpreter of the project.

## Tests {#tests}

The **Unit Tests** pad lists the pytest tests of Python projects, and of folders that have a pytest or Python project file. See
[Unit testing](unit-testing.md).

## What was tried {#what-was-tried}

The developers installed the AddIn with the AddIn Manager in OpenDevelop 6.0.2 on Ubuntu (ARM64). A `.py` file opened in
colors, and without ty the **Error List** asked for it. Completion, debugging, tests and the `.pyproj` template were not tried
with this release. I have not tried this AddIn.
