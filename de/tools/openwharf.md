# OpenWharf {#openwharf}

OpenWharf verwaltet Container. Es ist das Add-In Container Manager von OpenDevelop allein, ohne die IDE. Lesen Sie zuerst [Eigenständige Werkzeuge](README.md), um zu erfahren, in welchem Zustand es ist: Es wurde nur unter macOS mit Apple Silicon gebaut und ausprobiert, und noch ist nichts herunterladbar.

## Was Sie tun können {#what-you-can-do}

- Container, Images, Volumes und Netzwerke ansehen und verwalten.
- Sehen, wie viel Speicherplatz sie belegen, und aufräumen, was Sie nicht mehr brauchen.
- Einen Ordner mit Dockerfile- und Compose-Dateien öffnen und sie im Codeeditor bearbeiten. Der Editor nimmt dieselben Dateinamen wie [die IDE](../manual/dockerfile.md#which-files).
- Den Zeilen eines Dockerfile oder einer Compose-Datei zu den Images und Containern folgen, die sie nennen. Das geschieht mit CodeLens über den Zeilen.

## Was es nicht hat {#what-it-does-not-have}

OpenWharf zeigt nur die Fenster, die diese Aufgaben brauchen: den Editor, die Ordneransicht, ein Terminal, Optionen und Designs. Es gibt keine Projekte, keine Builds und keinen Debugger.

## Nicht ausprobiert {#not-tried}

- Windows und Linux.
- Wie es sich mit einer anderen Containerengine verhält als der, die ich verwendet habe. Diese Seite nennt noch keine Voraussetzung.

## Siehe auch {#see-also}

- [Hervorhebung und Vervollständigung für Dockerfiles](../manual/dockerfile.md): dieselbe Editorunterstützung innerhalb der IDE.
