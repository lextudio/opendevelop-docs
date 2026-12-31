---
title: 'OpenDevelop-Werkzeuge: eigenständige Apps, die auf der IDE aufbauen'
description: OpenWharf, OpenDecompile und OpenProbe sind Einzweck-Apps, die eine OpenDevelop-Erweiterung ohne die IDE ausführen. Diese Seite sagt, was jede ist und in welchem Zustand sie ist.
---

# Eigenständige Werkzeuge {#standalone-tools}

OpenWharf, OpenDecompile und OpenProbe sind kleine Apps für jeweils eine Aufgabe. Jede ist ein OpenDevelop-Add-In, das auch in der IDE geladen wird, eigenständig gestartet, mit eigenem Namen und Symbol und nur den Fenstern, die es braucht. Sie brauchen die IDE nicht, und die Apps teilen keine Einstellungen mit ihr.

| App | Was sie tut |
|---|---|
| [OpenWharf](openwharf.md) | Container, Images, Volumes und Netzwerke verwalten und Dockerfile- und Compose-Dateien bearbeiten |
| [OpenDecompile](opendecompile.md) | .NET-Assemblys öffnen und als C# lesen, wie in ILSpy |
| [OpenProbe](openprobe.md) | Ein .NET-Programm profilieren, Heapmomentaufnahmen und Speicherabbilder erstellen und Aufzeichnungen öffnen |

## Zustand dieser Apps {#state-of-these-apps}

Diese Apps sind neu, und ich habe sie nur lokal ausgeführt:

- Sie wurden nur unter macOS mit Apple Silicon gebaut und ausprobiert. Windows und Linux wurden nicht ausprobiert.
- Noch erstellt sie kein Release, und es gibt nichts herunterzuladen. Diese Seite wird es sagen, wenn sich das ändert.
- Ein Build ist entpackt etwa 180 bis 200 MB groß, weil jede App ihre eigene .NET-Laufzeit mitbringt. Gepackt sind es etwa 50 MB.

Dieselben Features sind in OpenDevelop 6.0 als Add-Ins enthalten. Die Seiten [Hervorhebung und Vervollständigung für Dockerfiles](../manual/dockerfile.md), [OpenDevelop als Ersatz für ILSpy verwenden](../manual/ilspy.md) und [Zusätzliche Add-Ins](../manual/extra-addins.md) beschreiben sie dort.

## Wie sie gemacht sind {#how-they-are-made}

Eine App dieser Art ist das OpenDevelop-Fenster und der Add-In-Lader mit einer Produktdatei, die die App, ihr Symbol und die Teile der IDE benennt, die sie zeigt. Die Features kommen aus der Erweiterung, derselben, die auch die IDE lädt. Der Entwurf steht in [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) und ist experimentell. Das Infofenster jeder App nennt OpenDevelop als ihren Host.
