# Ein Programm veröffentlichen

Wenn Ihr Programm für andere bereit ist, kann OpenDevelop erstellen, was sie installieren: ein Datenträgerabbild für macOS, ein Paket für Windows oder Linux, eine Android-App oder einen Ordner für einen Webserver.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Eine OpenAvalon-App veröffentlichen](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Was Sie erstellen können {#formats}

| Ergebnis | Für | Erstellt auf |
|---|---|---|
| Datenträgerabbild (`.dmg`) oder Anwendung (`.app`, auch als `.zip`) | macOS | macOS |
| Paket (`.msix`) | Windows und den Microsoft Store | Windows |
| Paket (`.deb`) | Debian und Ubuntu | Linux oder macOS |
| Bundle (`.aab`) oder Datei zur direkten Installation (`.apk`) | Android und Google Play | Beliebiges System |
| Ordner für einen Webserver | Browser | Beliebiges System |

Den Befehl gibt es für Programme, die OpenAvalon verwenden, für Uno Platform-Programme für den Desktop und für Android- und Browserprojekte. Die Pakete für Windows und Linux brauchen `OpenAvalon.Sdk` 12.0.0-preview.236 oder neuer.

Andere Programme mit Fenstern erhalten nur die Formate für macOS, und nur, wenn sie ein reines Framework wie `net10.0` als Ziel haben. Ein Projekt für Microsofts WPF oder Windows Forms mit einem Ziel wie `net10.0-windows` hat den Befehl nicht: Verwenden Sie `dotnet publish` im [Terminal](terminal.md). Ein ASP.NET Core-Projekt hat [**In Ordner veröffentlichen**](web-projects.md#publish).

## Veröffentlichen {#publish}

1. Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt und wählen Sie **Veröffentlichen**.
2. **Was erstellt werden soll:** Wählen Sie das Ergebnis. Was auf Ihrem Computer nicht erstellt werden kann, ist grau, mit dem Grund.
3. **Zur Anwendung:** Geben Sie den Namen, die Anwendungs-ID, etwa `com.example.notes`, und die Version ein. Für ein `.deb` geben Sie außerdem den **Betreuer** in der Form `Name <name@example.com>` ein. Jeder, der das Paket erhält, kann ihn lesen. Diese Werte werden in der Projektdatei gespeichert.
4. **Optionen:** Wählen Sie den Prozessor und [die Signatur](#signing). Diese Entscheidungen gehören Ihnen und ändern das Projekt nicht.
5. Wählen Sie den **Ordner für das Ergebnis** und starten Sie. Ein älteres Ergebnis in diesem Ordner bleibt erhalten.
6. Die letzte Seite listet die Schritte auf, mit einem Häkchen und der Zeit für jeden. Wenn er fertig ist, öffnet **Im Ordner anzeigen** den Ordner.

Schlägt er fehl, zeigt der Bereich **Ausgabe**, warum.

Die letzte Seite zeigt auch den Befehl: Es ist ein einzelnes `dotnet publish` mit Eigenschaften. Kopieren Sie ihn, um dasselbe in einem Skript oder in CI zu tun. Kennwörter sind nicht darin.

Unter macOS legt **Anpassen** Dateien im Projekt an, etwa `Platforms/macOS/Info.plist`, in denen Sie weitere Angaben hinzufügen können. Sie werden von da an verwendet.

## Brauchen Sie eine Signatur? {#signing}

Eine Signatur sagt dem System, wer das Programm erstellt hat. Für einen ersten Test kommen Sie ohne eine eigene aus:

| Für | Ohne eigene Signatur | Mit ihr |
|---|---|---|
| macOS | macOS blockiert den Download zunächst. Benutzer erlauben ihn unter **System Settings > Privacy & Security** | Es öffnet sich normal, nachdem Apple es geprüft hat |
| Windows | Der Microsoft Store nimmt das Paket an und signiert es selbst. Außerhalb des Stores installiert Windows es nicht | Windows installiert es dort, wo dem Zertifikat vertraut wird |
| Linux | Ein `.deb` wird nicht signiert | |
| Android | Ein Testschlüssel, nur zum Ausprobieren | Google Play nimmt es an |

Schlüssel und Zertifikate gehören Ihnen und nicht dem Projekt. Sie stehen unter **Extras > Optionen > Tools**, auf einer Seite je Art. Kennwörter werden im Geheimnisspeicher Ihres Systems verwahrt. Ein Linux-Computer ohne einen solchen Speicher fragt jedes Mal nach dem Kennwort.

### macOS {#macos}

Sie brauchen eine kostenpflichtige Mitgliedschaft im Apple Developer Program und einen Schlüssel von App Store Connect. Wählen Sie neben **Signatur** **Team hinzufügen** und folgen Sie den Schritten. Der Schlüssel braucht den Zugriff **Admin**, und Apple bietet seine Datei nur einmal an, bewahren Sie sie also sicher auf. OpenDevelop verwahrt ihn im Schlüsselbund des Mac. Das ist nicht die Anmeldung mit Xcode, die [iOS-Apps](ios-apps.md#sign-the-app) verwenden.

Hat Ihr Mac noch kein Zertifikat **Developer ID Application**, führt OpenDevelop Sie durch die Anforderung. Dann signiert es das Programm, schickt es zur Prüfung an Apple und heftet die Antwort an das Ergebnis.

Die Schritte auf der letzten Seite sind Signieren, Erstellen des Datenträgerabbilds, Senden an Apple, Warten auf Apples Prüfung und Anheften der Antwort. Beim Signieren zählt es die Dateien, etwa „60 / 87“. Apples Prüfung dauert meist ein paar Minuten, manchmal länger.

- Fragt macOS nach dem Kennwort Ihres Schlüsselbunds, wählen Sie **Always Allow**. Andernfalls fragt es bei jeder Datei erneut.
- macOS kann eine Anwendung nicht signieren, die neben dem Programm, in `Contents/MacOS`, einen Ordner mit einem Punkt im Namen hat. OpenDevelop sagt das zu Beginn. Solche Ordner gehören in `Contents/Resources`.

Für eine bereits erstellte Anwendung verwenden Sie **Extras > Mac-Anwendung signieren**. Es arbeitet an einer Kopie und ändert die Anwendung selbst nicht.

### Windows {#windows}

**Windows-Signierung** listet Ihre Zertifikate zur Codesignierung auf. Liegt der Schlüssel auf einem Signaturtoken, fragt möglicherweise ein Fenster des Tokens nach seiner PIN.

**Testzertifikat erstellen** erstellt ein Zertifikat, das ein Jahr gültig ist. OpenDevelop verwahrt es in einer Datei, nicht im Zertifikatspeicher von Windows. Windows installiert ein damit signiertes Paket nur auf Computern, auf denen dem Zertifikat vertraut wird: Wählen Sie **Zertifikat speichern**, bringen Sie die Datei dorthin und vertrauen Sie ihr selbst. OpenDevelop tut das nicht.

Für den Microsoft Store wählen Sie **Nicht signiert, für den Microsoft Store** und geben den **Herausgeber** ein, den das Partner Center anzeigt.

### Android {#android}

**Android-Signierung** enthält Ihre Schlüssel. **Android-Schlüssel hinzufügen** erstellt einen neuen oder übernimmt einen aus einer Datei.

::: warning Bewahren Sie eine Kopie des Schlüssels auf
Jedes Update einer App braucht denselben Schlüssel wie zuvor. Verlieren Sie den Schlüssel oder sein Kennwort, können Sie die App möglicherweise nicht mehr aktualisieren. Verwenden Sie **Kopie speichern**.
:::

Das Entfernen eines Schlüssels aus der Liste löscht seine Datei nicht.

## Was ausprobiert wurde {#what-was-tried}

Die Entwickler haben vor der Veröffentlichung von 6.0.0 Folgendes ausprobiert:

| Ergebnis | Was ausprobiert wurde |
|---|---|
| `.msix` | Mit dem Assistenten unter Windows x64 erstellt, nicht signiert. Das Programm darin startet; das Paket wurde nicht installiert |
| `.deb` | Mit dem Assistenten unter Ubuntu 26.04 auf ARM64 erstellt und sein Inhalt geprüft. Das Programm startet. Die Installation mit `apt` wurde nicht ausprobiert |
| `.app` und `.zip` | Unter macOS mit demselben Befehl erstellt, ohne Zertifikat. Das Programm wurde nicht gestartet |
| `.apk` | Mit einem von OpenDevelop erstellten Schlüssel signiert und mit Googles `apksigner` geprüft. Nicht installiert |
| `.dmg`, `.aab`, Ordner für einen Webserver | Nicht ausprobiert |
| Seiten für Android- und Windows-Schlüssel | Hinzufügen, Speichern und Entfernen eines Android-Schlüssels unter Windows und Ubuntu |

Das Signieren mit einem echten Zertifikat von Apple wurde einmal mit **Mac-Anwendung signieren** ausprobiert. Das Zertifikat funktionierte, aber macOS lehnte die Anwendung ab, weil sie neben dem Programm einen Ordner mit einem Punkt im Namen hatte. Apples Prüfung wurde weder aus diesem Fenster noch über **Veröffentlichen** ausprobiert.
