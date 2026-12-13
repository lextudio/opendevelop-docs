# How code gets its colors

This page explains where the colors in the editor come from. To change them, see
[Fonts, colors and themes](appearance.md#colors-of-the-code).

## Two layers

The colors of a file come from two layers, one on top of the other.

**The grammar.** Every language that has colors, C# included, is colored by a TextMate grammar: the same kind of grammar
that VS Code uses. The grammar reads the text and gives keywords, strings, comments and other parts their kinds. The
selected syntax theme turns each kind into a color. The editor chooses the grammar by the file extension, so a file with
an unknown extension has no colors.

**The language service.** For C# and some other languages, the language service knows more than the grammar: it knows
which name is a class, a struct, a method or a field. It paints these names on top of the grammar's colors.

The language service needs the project and its references. In a solution in Restricted Mode it does not run, so only the
grammar's colors are left; see [Why OpenDevelop asks whether you trust a folder](workspace-trust.md).

## What each setting changes

| Setting | Changes |
|---|---|
| **Text Editor > Syntax Theme** | The colors of both layers |
| **Text Editor > Highlighting** | The colors around the code: background, normal text, selection, line numbers, markers |
| **Text Editor > Custom Syntax Themes** | Your own themes for both layers, made from a copy or an import |

Both layers take their colors from the syntax theme. For a name such as a class or a parameter, the editor uses the first
color it finds: the color set in a custom theme for that kind of name, then the theme's color for the matching kind of code,
then a fixed color. In 6.0.0 RC2 and earlier, the language service layer had fixed colors of its own.

## Coming from SharpDevelop

SharpDevelop colored code with its own `.xshd` definitions. OpenDevelop no longer uses them, and it does not read `.xshd`
files. A language without a TextMate grammar has no colors.
