# Keystone Shell: products built on the OpenDevelop host {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell is an experiment that cuts OpenDevelop down into standalone products. A product is the OpenDevelop window and
add-in loader, with its own name and icon, only the parts of the IDE that it needs, and one or more extensions. Visual Studio
had the same idea in its isolated shell. "Keystone Shell" is a code name, like Keystone itself.

This page explains how it works and why. It does not say how to build a product, because there is no SDK for that yet.

::: warning State
The standard is a draft, and it is experimental during 6.x. Three products exist ([OpenWharf](../tools/openwharf.md),
[OpenDecompile](../tools/opendecompile.md) and [OpenProbe](../tools/openprobe.md)), and I built and tried them only
locally on macOS with Apple silicon. Nothing is downloadable, and Windows and Linux were not tried.
:::

## The idea {#the-idea}

Some of what OpenDevelop does is useful without an IDE around it: managing containers, reading a compiled library, profiling a
program. Instead of writing a second app for each, the extension that does the job is the same one that the IDE loads. The product
adds only a name, an icon and a list.

Four rules follow from that:

- **One extension, two homes.** A product holds no feature code. Its features live in extensions that also load in the IDE
  unchanged, and an extension never asks which product it runs in. It asks whether a capability is there.
- **Keystone only.** Extensions in a product use the [Keystone API](concepts.md) only. The old add-in system exposes the host's internals,
  and a standard built on it would freeze them.
- **Opt-in parts.** A product shows the host windows that it lists and nothing else. A part that a later host adds is off in the
  products that exist, so updating the host never adds a menu to them.
- **No shared state.** A product has its own settings folder, its own single-instance identity, its own temporary folder and its own
  macOS bundle identifier. It never reads or writes the settings of OpenDevelop, so both can run side by side.

## What a product is {#what-a-product-is}

A product is a folder with a `product.json` file in the application's root. The host reads it before anything else, the
splash screen included. Without it, the host is OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` is a reverse-DNS name. The settings folder, the single-instance identity and the bundle identifier derive from it, so it
  never changes.
- `name`, `version`, `publisher` and `icon` are used in the title bar, the macOS menu, message boxes and the About box. There is no
  fallback name: a product without one does not build.
- `extensions` lists exactly the extensions that load. Anything else in the folder is ignored.
- `workspace` is the largest workspace that the product can open: `none`, `folder` or `solution`. The host does not accept
  `solution` yet.
- `updates` is optional. Without it, the product never checks for updates, and it never uses the feed of OpenDevelop.

## Parts {#parts}

A part is a named piece of the host's own windows. A product names parts, never menu paths or class names, so the host may move
its menus and pads freely. The first version has these:

| Part | What it adds |
|---|---|
| (always) | The window, the status bar, and the menus File > Exit, View, Window and Help > About |
| `options` | Tools > Options |
| `themes` | The choice of theme. Without it, the product follows the system |
| `terminal` | The Terminal pad |
| `output` | The Output pad |
| `editor` | Text documents, and the Edit, Format and Search menus |
| `folders` | Open Folder, the Folder View and Workspace Trust. Needs `editor` |
| `decompiler` | The assembly browser and the decompiler of the ILSpy add-in, with ILSpy's own menu items. Needs `editor` |

`properties`, `errors`, `projects` and `debugger` are named in the standard too, but the host does not implement them yet.
A name that the host does not know stops the start with a message.

A menu with no items is not shown. A menu that a listed extension adds items to is shown, even when it is a menu of the host that
the product would not otherwise have, such as Analysis in OpenProbe.

## What the host loads {#what-the-host-loads}

The host loads only the add-ins behind the listed parts and the listed extensions. The three add-ins that belong to the host
itself are filtered by part. What an extension adds is its own business.

An extension may depend on an add-in that belongs to a part that the product leaves out. The Profiler, for example, depends on
the unit testing add-in for its **Profile Selected Tests** command. The host then loads the extension without that add-in and
leaves out the references to it. This is called a waived dependency. The commands that need the missing part have to be hidden.

## Asking for a part {#asking-for-a-part}

An extension that uses a part that is absent gets an `ExtensibilityUnavailableException` that names the part. It is never a silent
nothing. To hide a command in a product that lacks a part, use the activation constraint:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

It reads the context value `Shell.AbsentParts`, which lists the parts a product leaves out. In the IDE every part is there, so the
command shows as before. `ShellPart` is OpenDevelop's own API, with no counterpart in Visual Studio's extensibility model, so
it is experimental and carries the diagnostic `ODEXT003`.

## Why they are big {#why-they-are-big}

A product built so far is 180 to 200 MB unpacked and about 50 MB packed. About 24 MB of that is the .NET runtime that the product
carries. OpenDevelop itself is 922 MB.

| App | Parts | Unpacked | Packed |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes`, and the Profiler | 180 MB | 48 MB |

These are macOS Apple silicon builds from a Debug build of the host. Most of the saving comes from what never loads: .NET loads
an assembly only when a method that uses it is compiled, so a host without projects needs no Roslyn, MSBuild or NuGet, as long
as no startup path touches them. Nothing inside an assembly is trimmed. The host finds types by name from manifests and XAML, so the
IL linker and Native AOT do not apply.

## What is not done {#what-is-not-done}

- Windows and Linux. The packing script is written for them and has not been run there.
- An SDK for products: a project type with build checks, F5, packing and a conformance check. Today a product is packed with a
  script of the OpenDevelop repository.
- The parts that are only named in the standard.
- No release builds a product, and the schema is not frozen. It will be after a second, different product has been built on it.

## See also {#see-also}

- [How extensions work](concepts.md)
- [Standalone tools](../tools/README.md): what the three products do.
- The design note [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) in the
  OpenDevelop repository, which is the authoritative text.
