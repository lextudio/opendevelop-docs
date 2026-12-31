# OpenProbe {#openprobe}

OpenProbe profiliert .NET-Programme. Es ist das Profiler-Add-In von OpenDevelop allein, ohne die IDE. Lesen Sie zuerst [Eigenständige Werkzeuge](README.md), um zu erfahren, in welchem Zustand es ist: Es wurde nur unter macOS mit Apple Silicon gebaut und ausprobiert, und noch ist nichts herunterladbar.

## Was Sie tun können {#what-you-can-do}

- **Programm profilieren:** ein Programm mit seinen Argumenten und seinem Arbeitsverzeichnis starten und ab seiner ersten Instruktion aufzeichnen. Das Programm ist eine ausführbare Datei, ein App-Host oder eine .NET-`.dll`. Wählen Sie **CPU**- oder **Allokationsprofilierung**. Die IDE hat diesen Befehl jetzt auch, unter **Analyse > Profiler**.
- **An einen laufenden Prozess anhängen,** für CPU- oder Allokationsprofilierung.
- Über einen **Diagnoseport** auf ein Programm warten, das Sie selbst starten.
- Eine **Heapmomentaufnahme** oder ein **Speicherabbild** eines Prozesses erstellen.
- `.nettrace`-, `.gcdump`- und Dumpdateien öffnen und mit den Erkenntnissen (Insights) lesen.

## Was es nicht hat {#what-it-does-not-have}

Befehle, die ein Projekt oder den Debugger brauchen, sind in OpenProbe ausgeblendet. In der IDE ist **Profile Selected Tests** ein Beispiel.

## Nicht ausprobiert {#not-tried}

- Windows und Linux.
- Diese Seite sagt nicht, welche Programme und Laufzeiten es profilieren kann. Das habe ich für diese Seite nicht getestet.

## Siehe auch {#see-also}

- [Zusätzliche Add-Ins](../manual/extra-addins.md): der Profiler in der IDE und was dort funktioniert.
