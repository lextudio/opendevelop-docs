# OpenDecompile {#opendecompile}

OpenDecompile öffnet .NET-Assemblys und zeigt sie als C#. Es ist das Decompiler-Add-In von OpenDevelop allein, ohne die IDE. Lesen Sie zuerst [Eigenständige Werkzeuge](README.md), um zu erfahren, in welchem Zustand es ist: Es wurde nur unter macOS mit Apple Silicon gebaut und ausprobiert, und noch ist nichts herunterladbar. Das Symbol stammt aus [Project Roma](https://github.com/lextudio/project-roma), das unter der MIT-Lizenz steht.

## Was Sie tun können {#what-you-can-do}

- Eine Assembly öffnen und sie im Bereich **Assemblys** durchgehen.
- Sie im Bereich **Suchen** durchsuchen und im Bereich **Analysieren** finden, wo etwas verwendet wird.
- Den dekompilierten Code im Editor lesen.
- Die Menüs **Datei**, **Ansicht** und **Fenster** des Decompilers verwenden.
- Die Sprache der Oberfläche wählen. Sie folgt wie in der IDE dem System, und es gibt dieselben Sprachen.

Es funktioniert wie ILSpy: Die Assemblys sind ein Baum in einem eigenen Bereich. In der IDE sind sie stattdessen Projekte, aber die Funktionen sind dieselben. [OpenDevelop als Ersatz für ILSpy verwenden](../manual/ilspy.md) beschreibt sie.

## Was es nicht hat {#what-it-does-not-have}

Es gibt keine Projekte, keine Builds und keinen Debugger. Der Texteditor ist nur dazu da, Code anzuzeigen.

## Nicht ausprobiert {#not-tried}

- Windows und Linux.
- Alles, was [diese Seite](../manual/ilspy.md#not-tried) als nicht ausprobiert aufführt.
