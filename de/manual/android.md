# Android SDK und Emulatoren

Zwei Fenster von OpenDevelop befassen sich mit Android-Werkzeugen: Der **Android SDK Manager** installiert und entfernt die Teile des Android SDK, und der **Geräte-Manager** listet die Geräte auf, auf die die Designer abzielen können, einschließlich Android-Emulatoren. Beide starten die Befehlszeilentools des Android SDK (`sdkmanager`, `avdmanager`) und zeigen, was diese melden.

Diese Fenster wurden unter macOS (Apple Silicon) mit einem bereits in `~/Library/Android/sdk` installierten Android SDK und mit OpenDevelop 5.9.8 und einer Testversion von 6.0.0 ausprobiert, wie unten vermerkt. Windows und Linux wurden nicht ausprobiert.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihre erste mobile App](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Die Fenster öffnen {#open-the-windows}

Beide Einträge befinden sich im Menü **Extras**: **Android SDK Manager** und **Geräte-Manager**.

## Welches Android SDK verwendet wird {#which-android-sdk-is-used}

Erstellen und Debuggen in der IDE verwenden dasselbe SDK. Die IDE nimmt das erste der folgenden:

1. `AndroidSdkDirectory`, wenn Ihr Projekt es setzt.
2. Eine Umgebungsvariable `AndroidSdkDirectory`, mit der die IDE gestartet wurde.
3. Der Ordner, den Sie im Android SDK Manager gewählt haben.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Der übliche Ordner Ihres Systems, zum Beispiel `~/Library/Android/sdk` unter macOS.

Bei den Ordnern der Punkte 3 bis 6 wird ein Ordner ohne `platform-tools/adb` oder ohne `platforms` übersprungen, ohne dass eine Meldung darauf hinweist. Ein Build auf der Befehlszeile liest die Auswahl im SDK Manager nicht.

Unter macOS mit Apple Silicon wurde eine neue Android-App in der IDE ohne SDK-Einstellung erstellt, während `dotnet build` auf der Befehlszeile auf demselben Rechner mit XA5207 fehlschlug. Die Reihenfolge oben und das Debuggen habe ich nicht ausprobiert.

## Android SDK Manager {#android-sdk-manager}

![Das Fenster „Android SDK Manager“](../../manual/images/android-sdk-manager.png)

Das Fenster trägt den Titel **Android-SDKs und -Tools**. Von oben nach unten:

- **Android SDK Location** ist ein Feld mit einer Dropdownliste und einer Schaltfläche **...** zum Suchen des Ordners. Das Test-SDK in `~/Library/Android/sdk` wurde ohne jede Einstellung gefunden.
- Die Registerkarten **Plattformen** und **Tools**. Jede ist ein Baum mit den Spalten Name, Version, Größe und Status. Der Hinweis über dem Baum sagt „Check or uncheck items to install or remove.“
- Eine Schaltfläche unten links, die zum Beispiel „2 Updates Available“ anzeigt, der Zähler „Install: 0“ und die Schaltfläche **Änderungen übernehmen**. **Änderungen übernehmen** ist auf dem Screenshot ausgegraut, weil nichts angehakt ist.

Die Registerkarte **Plattformen** hat einen Knoten für jede API-Stufe, zum Beispiel „API Level 36“ und „Android 15.0 (API 35)“, sowie einen Knoten für jede Vorschau. Ein ausgefülltes Quadrat im Kontrollkästchen bedeutet, dass einige, aber nicht alle Pakete unter dem Knoten installiert sind.

Auf dem Testrechner listete das Werkzeug 613 Pakete auf, 13 davon installiert: drei Plattformen, vier Build-Tools-Versionen, Platform-Tools, zwei Versionen der Command-line Tools, den Emulator, ein Systemabbild und ein NDK. Das Einlesen der Liste dauert einige Sekunden.

### Pakete installieren und entfernen {#install-and-remove-packages}

Haken Sie das Paket an oder entfernen Sie den Haken bei einem installierten, und drücken Sie **Änderungen übernehmen**. Die Spalte Status zeigte während der Installation „To be installed“ und dann „Installed“. Den Text beim Entfernen habe ich nicht gesehen.

Ich habe das mit dem kleinen Paket `sources;android-30` („Sources for Android 30“) ausprobiert. Es zeigte „To be installed“, nach etwa 20 Sekunden „Installed“, und der Ordner `~/Library/Android/sdk/sources/android-30` existierte. Ich habe es auf dieselbe Weise wieder entfernt, und der Ordner war verschwunden. Das war in einer Testversion von 6.0.0. Die Entwickler von OpenDevelop sagen, dass die Installation eines Pakets in 5.9.8 mit „Broken pipe“ fehlschlagen konnte; in 5.9.8 habe ich das nicht ausprobiert. Größere Pakete und Systemabbilder wurden nicht ausprobiert.

Nicht ausprobiert: die Registerkarte **Tools**, die Schaltfläche **...**, die Wahl eines anderen SDK-Speicherorts und die Schaltfläche „Updates Available“.

## Geräte-Manager {#device-manager}

![Das Fenster „Geräte-Manager“](../../manual/images/android-device-manager.png)

Das Fenster trägt den Titel **Geräte verwalten**. Es hat eine Liste für jede Art von Gerät:

- **Dieser Computer**,
- **iOS-Simulatoren** mit ihrer Laufzeit und ihrem Status,
- **Android-Emulatoren** mit ihrer API-Stufe und ihrem Status.

Eine Zeile über der Liste sagt, ob jede Quelle bereit ist, zum Beispiel „iOS simulators: ready   Android emulators: ready“. Die Liste der Android-Emulatoren erscheint einige Sekunden nach dem Öffnen des Fensters. Das Fenster liest sie, indem es `avdmanager list avd` ausführt. Auf dem Testrechner zeigte es das eine vorhandene virtuelle Gerät, `maui_preview_35`, mit der Laufzeit „Android API 35“ und dem Status Shutdown. Ich habe geprüft, dass `avdmanager` dasselbe Gerät auflistet.

Die Schaltflächen rechts sind **Starten**, **Beenden**, **Bearbeiten**, **Löschen** und **In Auswahllisten ausblenden**, dann **New iOS simulators...** und **Neuer Android-Emulator** sowie **Aktualisieren**. Die ersten fünf wirken auf die ausgewählte Zeile und sind ausgegraut, solange nichts ausgewählt ist. **Aktualisieren** liest alle Quellen neu ein; es wurde ausprobiert, und die Liste blieb gleich.

Ich konnte im Test keine Zeile mit der Maus auswählen, daher wurden **Starten**, **Beenden**, **Bearbeiten**, **Löschen** und **In Auswahllisten ausblenden** nicht ausprobiert.

### Neuer Android-Emulator {#new-android-emulator}

![Das Fenster „Create Android Virtual Device“](../../manual/images/android-new-emulator.png)

**Neuer Android-Emulator** öffnet das Fenster **Create Android Virtual Device**:

- Links: **Name**, **Base Device**, **Prozessor**, **OS** und die Kontrollkästchen **Google APIs** und **Google Play Store**.
- In der Mitte: eine Tabelle von Eigenschaften mit je einem Wert (Akku, Kameras, CPU-Kerne, GPS, GPU-Emulationsmodus, LCD-Dichte, Arbeitsspeicher (RAM), SD-Kartengröße und mehr), am Ende jeder Zeile eine Schaltfläche zum Entfernen und **Add Property** mit einer Schaltfläche **Hinzufügen** für weitere.
- Rechts: **Details**.
- Unten **Abbrechen** und **Speichern**.

Im Test waren die Felder **Base Device** und **OS** beim Öffnen des Fensters leer, und **Prozessor** zeigte `x86_64`, obwohl der Mac einen arm64-Prozessor hat und das installierte Systemabbild für arm64 ist. Das einzige installierte Abbild war `arm64-v8a`; ob das Fenster es anbietet, habe ich nicht geprüft. Ich habe das Formular nicht ausgefüllt, nicht auf **Speichern** gedrückt und keinen Emulator gestartet.

## Was nicht ausprobiert wurde {#what-was-not-tried}

- Das Anlegen, Bearbeiten, Starten, Anhalten und Löschen eines virtuellen Geräts.
- Der Geräte-Manager unter Windows und Linux und der Android SDK Manager auf anderen Systemen als macOS.
- Das Ausführen eines Programms auf einem Emulator oder Telefon.
