<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ihre erste mobile App

Richten Sie die Werkzeuge für Android oder iOS ein und erstellen, starten und debuggen Sie dann eine App.

Dies ist die Einführung **Ihre erste mobile App** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. .NET-Workload installieren {#workload}

Öffnen Sie den Bereich „Terminal“ und führen Sie für Android diese Zeile aus:

```bash
dotnet workload install android
```

Für iOS brauchen Sie einen Mac und diese Zeile:

```bash
dotnet workload install ios
```

Wenn der Befehl Administratorrechte verlangt, setzen Sie unter macOS und Linux sudo davor, oder führen Sie ihn unter Windows als Administrator aus.

## 2. Werkzeuge der Plattform installieren {#tools}

Android: Installieren Sie ein JDK 17. Wählen Sie dann Extras > Android SDK Manager, markieren Sie die neueste Plattform sowie Platform-Tools, Build-Tools und Emulator auf der Registerkarte Tools, und klicken Sie auf „Änderungen übernehmen“.

iOS: Installieren Sie Xcode aus dem App Store und öffnen Sie es einmal.

## 3. Ein Gerät vorbereiten {#device}

Öffnen Sie den Geräte-Manager, erstellen Sie einen Android-Emulator oder einen iOS-Simulator und starten Sie ihn. Der erste Start dauert einige Minuten.

Schaltfläche in der IDE: **Geräte-Manager**

## 4. Die App erstellen {#create}

Wählen Sie Datei > Neu > Projektmappe und dann „Android Application“ oder „iOS Application“. Geben Sie einen Namen ein und erstellen Sie die Projektmappe.

## 5. Wählen, wo sie läuft {#target}

Die Liste neben der Schaltfläche „Ausführen“ in der Symbolleiste enthält die Geräte, Emulatoren und Simulatoren. „Automatisch“ nimmt eines, das bereit ist.

## 6. Die App ausführen {#run}

Drücken Sie F5. OpenDevelop erstellt die App, installiert sie auf dem Gerät und startet sie. Beim ersten Mal dauert das einige Minuten; der Bereich „Ausgabe“ zeigt den Fortschritt.

## 7. An einem Haltepunkt anhalten {#breakpoint}

Setzen Sie einen Haltepunkt in MainActivity.cs in der Methode OnCreate, für iOS in AppDelegate.cs in der Methode FinishedLaunching. Drücken Sie erneut F5. Der Debugger arbeitet wie bei einem Programm auf diesem Computer.

## 8. Die App ändern {#change}

Suchen Sie im Projekt nach "Hello, Android!" oder "Hello, iOS!", schreiben Sie einen eigenen Text und drücken Sie F5.

## 9. Auf dem eigenen Telefon ausführen {#phone}

Android: Aktivieren Sie in den Entwickleroptionen des Telefons das USB-Debugging und schließen Sie es an.

iOS: Koppeln Sie das iPhone oder iPad mit dem Mac. Das Projekt benötigt außerdem eine Signaturidentität und ein Bereitstellungsprofil.

Das Telefon erscheint dann in der Liste neben der Schaltfläche „Ausführen“.

[Mehr zu iOS-Geräten](../../../manual/ios-apps.md)

## Mehr dazu {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
