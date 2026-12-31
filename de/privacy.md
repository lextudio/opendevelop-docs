# Datenschutz

Diese Seite betrifft die Website [opendevelop.net](https://opendevelop.net), die LeXtudio Inc. betreibt. Sie betrifft nicht das Programm OpenDevelop, das Sie installieren. Zuletzt geändert am 26. Dezember 2026.

## Google Analytics, nur wenn Sie zustimmen {#google-analytics-only-if-you-accept}

Wir möchten wissen, welche Seiten gelesen werden, damit wir sie verbessern können. Die Website verwendet dafür Google Analytics über den Google Tag Manager, aber erst nachdem Sie **Accept** gewählt haben. Davor, und wenn Sie **Reject** wählen, kontaktiert Ihr Browser Google für diese Website nicht, und die Website setzt keine Cookies.

Wenn Sie zustimmen:

- Google erhält die Seiten, die Sie öffnen, wie weit Sie scrollen und die Links und Downloads, die Sie wählen, mit der Art Ihres Browsers und Geräts, Ihrem ungefähren Standort und Ihrer IP-Adresse.
- Ihr Browser speichert die Cookies `_ga` und `_ga_4NTTFFSEWG` bis zu zwei Jahre lang. Sie fassen Besuche desselben Browsers zusammen.
- Google kann die Daten in den Vereinigten Staaten und anderen Ländern verarbeiten. Siehe [wie Google diese Daten verwendet](https://policies.google.com/technologies/partner-sites).

Wir sehen Statistiken, nicht Ihren Namen.

## Ihre Wahl ändern {#change-your-choice}

Sie können Ihre Wahl jederzeit ändern: <CookieSettings />. Wenn Sie **Reject** wählen, nachdem Sie zugestimmt hatten, beendet die Website Google Analytics und löscht dessen Cookies.

Ihr Browser merkt sich die Wahl in seinem lokalen Speicher. Sie wird nicht an uns gesendet. Wenn Sie die Daten dieser Website in Ihrem Browser löschen, fragt die Website erneut.

## Cloudflare {#cloudflare}

Cloudflare liefert diese Website aus. Wie jeder Webserver erhält er Ihre IP-Adresse und die Adresse der angeforderten Seite. Siehe die [Datenschutzerklärung von Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop im Browser {#opendevelop-in-the-browser}

Die Webversion läuft in Ihrem Browser unter [ide.opendevelop.net](https://ide.opendevelop.net/). Die IDE arbeitet in Ihrem Browser und sendet Ihren Code nicht an uns. Nur wenn Sie Git mit GitHub verwenden, läuft das, was Sie klonen und pushen, über unseren Server. Dieser Abschnitt gilt nur für diese Adresse. Wenn Sie die Webversion auf [dem Server einer anderen Person](manual/web-server.md) verwenden, fragen Sie deren Betreiber.

- Ihre Dateien, Ihre Einstellungen und die von Ihnen wiederhergestellten Pakete bleiben in diesem Browser, in dem Speicher, den er für diese Adresse führt. Wenn Sie einen Ordner Ihres Computers öffnen, liest und ändert OpenDevelop die Dateien darin, nachdem der Browser Sie gefragt hat.
- Solange ein Dokument ungespeicherte Änderungen hat, bewahrt der Browser eine Kopie seines Textes im selben Speicher auf, mit den Namen der geöffneten Projektmappe und Dateien und der Position des Cursors. Die Kopie verschwindet, wenn Sie das Dokument speichern oder schließen. Text, der nach einem Absturz nicht zurückgeholt werden konnte, bleibt, bis Sie ihn löschen.
- Cloudflare liefert die Seite aus, wie auch diese Website.
- Wenn Sie klonen, pullen oder pushen, sendet Ihr Browser die Anfragen von Git an ide.opendevelop.net, und ein kleines Programm dort, das bei Cloudflare läuft, leitet sie an GitHub weiter. GitHub antwortet Seiten anderer Websites nicht direkt. Die Namen der Repositorys, ihr Inhalt und Ihre Anmeldung laufen durch dieses Programm. Das Programm selbst hat keinen Code, der sie speichert oder protokolliert. Es läuft allerdings bei Cloudflare, das Protokolle der Anfragen führen kann, mit Ihrer IP-Adresse und den Namen der Repositorys: siehe [die Datenschutzerklärung von Cloudflare](https://www.cloudflare.com/privacypolicy/). Sie können [seinen Code](https://github.com/lextudio/opendevelop-web/blob/master/server.js) lesen.
- Sie melden sich auf der eigenen Seite von GitHub an, mit der GitHub App **OpenDevelop Web**, sodass wir Ihr Kennwort nie erhalten. GitHub gibt der Seite einen Schlüssel für höchstens acht Stunden. Er liegt nur im Arbeitsspeicher der Seite und ist weg, wenn Sie sie schließen oder neu laden. In Ihren Einstellungen bei GitHub können Sie die Berechtigung jederzeit zurücknehmen. Siehe die [Datenschutzerklärung von GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Nachdem Sie sich angemeldet haben, erhält Ihr Browser Ihren Namen, Ihr Bild und die Liste Ihrer Repositorys direkt von GitHub.
- Ohne Git brauchen Sie keine Anmeldung, und nichts davon geschieht.
- Wenn Sie Pakete wiederherstellen oder suchen, kontaktiert Ihr Browser nuget.org und jede andere Paketquelle, die Sie hinzugefügt haben. Sie erhalten Ihre IP-Adresse und die Namen der Pakete. Siehe die [Datenschutzerklärung von Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) für nuget.org.
- Ein Programm, das Sie ausführen, kann selbst andere Server kontaktieren.
- In der Webversion gibt es kein Google Analytics. Wenn Sie es auf opendevelop.net akzeptiert haben, sendet Ihr Browser auch dessen zwei Cookies an ide.opendevelop.net; wir verwenden sie dort nicht.

Um alles zu löschen, löschen Sie die Daten von ide.opendevelop.net in Ihrem Browser. Dateien in Ordnern Ihres Computers bleiben.

## Fragen {#questions}

Eröffnen Sie ein Issue in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Issues sind öffentlich, schreiben Sie also keine persönlichen Daten hinein.
