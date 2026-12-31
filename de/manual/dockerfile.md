# Dockerfile-Hervorhebung und -Vervollständigung

Dies ist Teil des Add-Ins Container Manager, eines der [zusätzlichen Add-Ins](extra-addins.md), und benötigt OpenDevelop 6.0.0 oder neuer.

OpenDevelop färbt Dockerfiles allein mit dem Add-In ein. Vervollständigung, Hover, Probleme, Formatierung und Gliederung brauchen einen Sprachserver, den OpenDevelop nicht installiert. Docker brauchen Sie nicht.

## Welche Dateien {#which-files}

Das Add-In nimmt diese Namen, in beliebiger Groß-/Kleinschreibung:

- `Dockerfile` und `Dockerfile.*`
- `Containerfile` und `Containerfile.*`
- `*.dockerfile` und `*.containerfile`

Eine Datei, deren Erweiterung zu einer anderen Sprache gehört, bleibt bei dieser Sprache. `Dockerfile.cs` ist eine C#-Datei.

## Was der Sprachserver Ihnen bietet {#what-the-language-server-gives-you}

Mit dem Sprachserver hat ein Dockerfile Folgendes:

- Probleme in der **Fehlerliste** und als Wellenlinien. Sie verschwinden, sobald der Text korrigiert ist.
- Vervollständigung, auf Anforderung und beim Tippen.
- Hover.
- Gehe zu Definition. Bei `COPY --from=build` geht es zur Stage mit dem Namen `build`.
- Formatierung, die Fortsetzungszeilen einrückt.
- Semantische Farbgebung.
- Den Bereich **Gliederung**.
- Umbenennen. Setzen Sie die Einfügemarke auf einen Stage-Namen und drücken Sie Strg+R, oder verwenden Sie das Menü **Suchen**. Die Deklaration und ihre Verwendungen, etwa `COPY --from=...`, ändern sich zusammen. Der neue Name darf `-` oder `.` nur enthalten, wenn der alte Name das tut.
- Schnellkorrekturen. Die Glühbirne an der Einfügemarke bietet die Korrekturen des Servers an, zum Beispiel `from` in Großbuchstaben umzuwandeln.

„Verweise suchen“ ist nicht verfügbar, weil dieser Server es nicht anbietet.

## Den Sprachserver installieren {#install-the-language-server}

Sie brauchen zwei Dinge:

1. [Node.js](https://nodejs.org).
2. Das npm-Paket `dockerfile-language-server-nodejs`, dessen Befehl `docker-langserver` ist. Es ist der MIT-lizenzierte [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server).

Installieren Sie Node.js und führen Sie dann aus:

```bash
npm install --global dockerfile-language-server-nodejs
```

Öffnen Sie danach erneut ein Dockerfile. Sie müssen OpenDevelop nicht neu starten.

## Wo OpenDevelop sucht {#where-opendevelop-looks}

OpenDevelop sucht den Server in dieser Reihenfolge und hört am ersten Ort auf, der ihn hat:

1. Die Umgebungsvariable `OD_DOCKERFILE_LSP_BIN`, die den vollständigen Pfad des Servers enthält. Ist sie gesetzt, wird nirgends sonst gesucht.
2. Der `PATH`.
3. Unter macOS und Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` und die `nvm`-Versionen. Unter Windows: `%APPDATA%\npm` und `Program Files\nodejs`.

OpenDevelop führt den Server mit dem `node` aus, das es daneben findet. So funktioniert auch `nvm`, und Sie müssen OpenDevelop nicht aus einem Terminal starten.

## Wenn er nicht gefunden wird {#if-it-is-not-found}

Das Öffnen eines Dockerfiles fügt dann der **Fehlerliste** eine Meldung hinzu, keinen Fehler. Ihre Quelle ist **Container Manager**, und sie sagt, ob Node.js oder das npm-Paket fehlt. Die Farbgebung funktioniert trotzdem.

Wählen Sie im Kontextmenü der Meldung **Hilfelink öffnen**, um zu dieser Seite zu gelangen. Installieren Sie, was fehlt, wie oben beschrieben, und öffnen Sie erneut ein Dockerfile.

## Was ausprobiert wurde {#what-was-tried}

Unter macOS mit Apple Silicon, mit `dockerfile-language-server-nodejs` 0.15.0 im `PATH`, in der IDE: Probleme, Vervollständigung, Hover, Gehe zu Definition, Formatierung, semantische Farbgebung und der Bereich **Gliederung** funktionierten, auch in einer Datei namens `Dockerfile.dev`. Die Glühbirne wendete eine Korrektur im Editor an. Eine Stage wurde an ihrer Deklaration und an ihrer Verwendung umbenannt. Diese Umbenennung ging über den Sprachdienst; der Umbenennungsdialog selbst wurde nicht ausprobiert. Die Meldung für einen fehlenden Server, ihr Link und das Finden des Servers ohne Neustart wurden mit einem Ersatz für den Server ausprobiert.

Unter Linux sind nur die Tests der Serversuche in einem Container durchgelaufen. Die IDE wurde dort nicht ausprobiert. Unter Windows haben die Entwickler die Farben gesehen, aber niemand hat den Sprachserver ausprobiert.
