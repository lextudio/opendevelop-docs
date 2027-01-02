# .NET MAUI designer

The .NET MAUI designer shows a MAUI page as a picture that you can change, on macOS, Windows and Linux.

> **New and preview.** The AddIn is part of release `v6.0.2` of [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)
> and works with OpenDevelop 6.0.0 and later. Install it from the **AddIn Manager**, as [Extra AddIns](extra-addins.md) describes.
> The programs that draw the pages are separate programs under the GPL 3.0; the package names their source.

## What you need {#what-you-need}

- **macOS:** nothing more.
- **Windows:** the [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 or later.

Without the Windows App Runtime or GTK you can edit the XAML of a page, but it is not drawn.

## Design a page {#design-a-page}

Open the `.xaml` file of a MAUI page and choose the **Design** view.

- Click an element to select it. The **Properties** pad and the **Document Outline** follow.
- Drag an element from the **Toolbox** into the page.
- Drag an element to move it. Drag a handle to change its size. In a stack layout, moving changes the order.
- Delete, cut, copy, paste and undo work with the keys and the right-click menu.
- Double-click a text to change it in place.
- The list above the picture has the sizes of a phone, a tablet and a desktop, and the light and dark theme.

Every change is written to the XAML of the page.

## Known issues {#known-issues}

- With the picture and the XAML side by side, the XAML shows a change only after you click into it. The change is not lost.
- MAUI XAML has no completion.
- Previews in the Android emulator and the iOS Simulator are not included.
- On two screens with different scale, the picture can look soft on one of them.

## What was tried {#what-was-tried}

The developers installed the AddIn with the AddIn Manager in OpenDevelop 6.0.2 on Ubuntu (ARM64). The page was drawn with GTK, a
button was selected, its text changed, and the file saved. On Windows they used the mouse to select, move and resize a button,
and to undo, with a build from just before the release. On macOS they tried an earlier build in OpenDevelop 6.0.1.
I have not tried this AddIn.
