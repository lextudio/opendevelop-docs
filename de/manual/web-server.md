---
description: Stellen Sie die Webversion von OpenDevelop unter einer eigenen Adresse bereit. Wie man sie bei Cloudflare bereitstellt, was ein anderer Server senden muss und wie man aktualisiert.
---

# Die Webversion auf Ihrem eigenen Server betreiben

[ide.opendevelop.net](web.md) erhält eine neue Version, wenn wir eine veröffentlichen. Um selbst zu entscheiden, wann sie sich ändert, stellen Sie die Webversion unter Ihrer eigenen Adresse bereit. Sie ist ein Ordner mit fertigen Dateien, im Repository [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). Die IDE läuft im Browser des Besuchers, der Server braucht also weder .NET noch eine Datenbank. Nur [Git](web.md#git) braucht ein kleines Programm auf dem Server, das für Cloudflare bereitsteht.

## Zuerst die Adresse wählen {#choose-the-address-first}

- Nehmen Sie einen eigenen Hostnamen, etwa `ide.example.com`, mit den Dateien in dessen Stammverzeichnis. Die Programme, die Ihre Benutzer ausführen, haben dieselbe Adresse wie die IDE, legen Sie dort also keine andere Website ab.
- Wählen Sie den endgültigen Namen, bevor andere ihn verwenden. Browser speichern die Projekte und Einstellungen Ihrer Benutzer für eine Adresse, sie ziehen also nicht zu einer anderen um.
- Er braucht HTTPS mit einem Zertifikat, dem die Browser vertrauen. Nur `http://localhost`, zum Ausprobieren auf Ihrem eigenen Computer, funktioniert ohne.

## Bei Cloudflare bereitstellen {#deploy-to-cloudflare}

1. Forken Sie das Repository.
2. Ändern Sie in `wrangler.jsonc` `routes` auf Ihre Adresse, oder entfernen Sie es, um die Adresse zu verwenden, die Cloudflare Ihnen gibt.
3. Erstellen Sie im Dashboard von Cloudflare einen Worker aus Ihrem Repository mit dem Namen `opendevelop-web`, ohne Buildbefehl und mit dem Bereitstellungsbefehl `npx wrangler deploy`.

Jeder Push stellt dann den Ordner `site` bereit. Sie können auch von einem Computer mit Node.js 22 oder neuer bereitstellen:

```bash
npm install
npx wrangler login
npm run deploy
```

Schalten Sie ab, was Dateien unterwegs verändert, etwa Rocket Loader und Email Address Obfuscation.

### Git und die Anmeldung bei GitHub {#github-app}

`server.js` im Repository leitet die Anfragen von Git an GitHub weiter und beantwortet die Adressen, die mit `/open/` beginnen. In `wrangler.jsonc` benennen `GITHUB_APP_ID` und `GITHUB_APP_NAME` die App von ide.opendevelop.net, die für Ihre Adresse nicht funktioniert. Wählen Sie eine Möglichkeit:

- **Keine Anmeldung:** Entfernen Sie die beiden Werte. Dann kann jeder, der Ihre Website öffnen kann, darüber öffentliche Repositorys klonen. Private Repositorys und `git push` funktionieren nicht.
- **Eine eigene App:** Jeder muss sich anmelden, und private Repositorys und `git push` funktionieren.
  1. [Registrieren Sie eine GitHub App](https://github.com/settings/apps/new) mit der Rückrufadresse `https://<your address>/github/signed-in` und der Repositoryberechtigung **Contents: Read and write**. Erlauben Sie jedem Konto, sie zu installieren, lassen Sie den Ablauf von Benutzertoken aktiviert und schalten Sie den Webhook aus.
  2. Tragen Sie ihre Client-ID in `GITHUB_APP_ID` und den letzten Teil ihrer öffentlichen Adresse in `GITHUB_APP_NAME` ein.
  3. Erstellen Sie ein Clientgeheimnis für die App und fügen Sie es dem Worker im Dashboard von Cloudflare als Secret `GITHUB_APP_SECRET` hinzu. Legen Sie es niemals in eine Datei des Repositorys.

## Einen anderen Server verwenden {#use-another-server}

Jeder Server für statische Dateien funktioniert, wenn er den Ordner `site` mit diesen Headern sendet. Sie stehen in der Datei `_headers`, die Cloudflare liest und die meisten anderen Server nicht, tragen Sie sie also in die Konfiguration Ihres Servers ein. `/open/` und Git funktionieren dort nicht, sofern Sie `server.js` nicht auf eigene Weise ausführen.

| Für | Header | Warum |
|---|---|---|
| Jede Datei | `Cross-Origin-Opener-Policy: same-origin` | Die Seite teilt Speicher mit ihren Workern |
| Jede Datei | `Cross-Origin-Embedder-Policy: require-corp` | Derselbe Grund |
| `.wasm`-Dateien | `Content-Type: application/wasm` | Der Browser kompiliert sie, während sie eintreffen |
| `parts` im Ordner `v-...` | `Content-Encoding: zstd` | Diese Dateien sind bereits komprimiert. Der Server darf sie nicht noch einmal komprimieren |
| `index.html` | `Cache-Control: no-cache` | Der Browser fragt jedes Mal nach einer neuen Version |
| Der Ordner `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Seine Dateien ändern sich nie. Eine neue Version hat einen neuen Ordner |

Eine fehlende Datei muss die Antwort 404 bekommen, ohne den letzten Header. Andernfalls würde der Browser diese Antwort behalten.

## Prüfen {#check-it}

Öffnen Sie Ihre Adresse in Chrome oder Edge. Fehlen die beiden `Cross-Origin`-Header, sagt die Seite das, bevor der große Download beginnt. Öffnen Sie dann das Beispiel `Menu` und drücken Sie Strg+F5, wie in [Ein Beispiel ausprobieren](web.md#try-a-sample). Das testet auch das .NET SDK, das der Browser erst dann herunterlädt.

## Aktualisieren {#update}

Übernehmen Sie die neuen Commits des Repositorys in Ihren Fork. Kopieren Sie auf einem anderen Server zuerst den neuen Ordner `v-...` und zuletzt `index.html`, damit niemand eine Seite erhält, deren Dateien noch nicht da sind. Lassen Sie den alten Ordner eine Weile liegen, für die noch geöffneten Tabs.

## Wofür Sie verantwortlich sind {#what-you-are-responsible-for}

Sie betreiben diesen Server, seine Protokolle und seine Datenschutzerklärung sind also Ihre Sache. Mit Git laufen der Code und die Anmeldung Ihrer Benutzer darüber. Die [Datenschutzseite](../privacy.md#opendevelop-in-the-browser) dieser Website gilt nur für ide.opendevelop.net. Die Browser Ihrer Benutzer kontaktieren außerdem nuget.org oder die von ihnen hinzugefügten Paketquellen, wenn Pakete wiederhergestellt werden.

Die Lizenzen von allem in der Website stehen in ihrem Ordner `licenses`. Lassen Sie diesen Ordner an seinem Platz.

Diese Seite folgt der README und den Dateien des Repositorys. Ich habe selbst keine Kopie bereitgestellt.
