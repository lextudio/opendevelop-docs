# iOS-Apps: im Simulator erstellen und ausführen

Diese Seite führt durch eine kleine iOS-App, von der Vorlage bis zum iOS Simulator, zuerst mit der Befehlszeile und dann mit **Debuggen** in OpenDevelop. Sie braucht einen Mac: Die iOS-Werkzeuge verwenden Xcode.

![Die Vorlagen-App läuft im iOS Simulator](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihre erste mobile App](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Was Sie zuerst brauchen {#what-you-need-first}

- Einen Mac, auf dem **Xcode** installiert ist und einmal geöffnet wurde, sodass es seine Lizenz akzeptiert und die Simulatoren installiert hat.
- Die .NET-**iOS-Workload**: `dotnet workload install ios`. Prüfen Sie mit `dotnet workload list`.
- OpenDevelop braucht für den Simulator weder eine Signaturidentität noch ein Apple-Konto. Ein echtes Gerät schon: siehe [Auf einem iPhone oder iPad debuggen](#debug-on-an-iphone-or-ipad).

## Die App anlegen und erstellen {#create-and-build-the-app}

In einem Terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

Der erste Build dauerte etwa eine Minute. Er gab eine Warnung aus, dass die Xamarin-Einstellungsdatei `Settings.plist` veraltet ist; der Build war dennoch erfolgreich. Die App liegt in `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Auf einem Intel-Mac verwenden Sie `iossimulator-x64`.

Um sie von Hand auf einen Simulator zu bringen:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Die App zeigte „Hello, iOS!“.

## Aus OpenDevelop ausführen {#run-it-from-opendevelop}

1. Wählen Sie **Datei > Öffnen** und dann `IosApp.csproj`. OpenDevelop legt daneben eine `IosApp.sln` an.
2. Unter **Debuggen > iOS Simulator** stehen **Automatisch** und jeder Simulator, den `xcrun simctl` auflistet, jeweils mit seiner iOS-Version. Der gestartete hat einen Punkt. Wählen Sie einen, oder lassen Sie **Automatisch**.
3. Wählen Sie **Debuggen > Ausführen** (F5). Die Ausgabe **Debuggen** zeigt den Build, dann „Installing on iPhone 17 (iOS 27.2)...“, und die App startet im Simulator mit angehängtem Debugger.

**Haben Sie beim ersten Mal Geduld.** Mit **Automatisch** wählte OpenDevelop ein iPhone 17 mit iOS 27.2, das noch nie gestartet worden war. Der Installationsschritt dauerte etwa fünf Minuten, bis die App erschien, und die Ausgabe **Debuggen** zeigte währenddessen nichts Neues. Ein zuvor bereits gestarteter Simulator und ein zweiter Lauf waren viel schneller: Allein der Build dauerte sieben Sekunden. Wenn Sie das Warten stört, starten Sie den Simulator vor dem ersten Lauf einmal selbst (`xcrun simctl boot ...` und `xcrun simctl bootstatus ... -b`).

## Auf einem iPhone oder iPad debuggen {#debug-on-an-iphone-or-ipad}

Die App ist dort kein Prozess Ihres Mac, daher kann sich der Debugger nicht von außen an sie anhängen. OpenDevelop setzt einen kleinen Agent (`SharpDbg.IosAgent`) in die App. Der Agent läuft in der App und spricht über das USB-Kabel oder über WLAN mit der IDE.

**Was Sie brauchen.**

- Alles oben Genannte und das mit dem Mac gekoppelte Gerät. Verbinden Sie es mit einem USB-Kabel, oder haben Sie es im selben Netzwerk wie den Mac.
- Ein Apple-Konto, mit dem Xcode angemeldet ist. Ein kostenloses reicht, um Ihre App auszuprobieren: siehe [Die App signieren](#sign-the-app).

**Schritte.**

1. Unter **Debuggen > iOS-Gerät** oder in der Dropdownliste neben **Ausführen** auf der Symbolleiste stehen die gekoppelten Geräte, die `devicectl` kennt, neben den Simulatoren. Ein Punkt markiert eines, das per Kabel oder über WLAN erreichbar ist. Wählen Sie Ihr Gerät. Die Wahl wird mit dem Projekt gespeichert. Hat die App noch kein gültiges Bereitstellungsprofil für das Gerät, fragt OpenDevelop beim Drücken von F5, [wie sie signiert werden soll](#sign-the-app).
2. Drücken Sie F5. OpenDevelop erstellt die App für `ios-arm64` mit dem Agent darin, sodass das iOS SDK beide signiert. Es startet die App mit `devicectl` und verbindet sich mit dem Agent. Ist ein Kabel eingesteckt, verwendet es das Kabel. Die Ausgabe der App erscheint im Bereich **Debuggen**.
3. Setzen Sie Haltepunkte, führen Sie schrittweise aus und sehen Sie sich Variablen an. **Debuggen > Prozess beenden** beendet die App auf dem Gerät.

**Gut zu wissen.**

- **iOS beendet eine App, die etwa 20 Sekunden zum Starten braucht,** und die Zeit an einem Haltepunkt zählt mit. Als ich länger als das in `FinishedLaunching` angehalten hatte, war die App weg und die Debugsitzung beendet. Nach dem Start gibt es keine solche Grenze: Ich hielt die App 40 Sekunden an einem Haltepunkt in einem Timer an, und sie lief weiter.
- **Automatisch** bedeutet immer einen Simulator. Ein von Ihnen gewähltes Gerät, das nicht verbunden ist, ist ein Fehler. OpenDevelop wählt nie ein anderes für Sie.
- Die App wartet bis zu 15 Sekunden auf die Verbindung der IDE, weil iOS eine App beendet, die zu lange zum Starten braucht.
- Über WLAN nutzt der Debugger den verschlüsselten Tunnel, den macOS zwischen dem Mac und einem gekoppelten Gerät aufrechterhält. Der Debugport ist für andere im Netzwerk nicht offen.
- Das Anhängen an eine App, die auf dem Gerät bereits läuft, wird nicht unterstützt.
- Schlägt F5 direkt nach dem Öffnen der Projektmappe mit `NETSDK1047` fehl, drücken Sie es erneut. Mir ist das einmal passiert.

**Was funktioniert und was nicht.** Ich habe das auf einem iPad Pro (10,5 Zoll) mit iOS 17.7 über USB ausprobiert, von einem Mac mit Apple Silicon und Xcode 27.2 aus, mit einem Entwicklungsbuild.

| Funktioniert | Funktioniert auf einem Gerät nicht |
|---|---|
| Haltepunkte, auch während des Laufs der App hinzugefügte, Funktionshaltepunkte und eine Protokollmeldung an einem Haltepunkt | Ein neuer Wert im Fenster **Lokale Variablen** |
| Prozedurschritt, Einzelschritt und Ausführen bis Rücksprung sowie **Unterbrechen** | Festlegen der nächsten Anweisung |
| Lokale Variablen, die Member eines Objekts, Auto und Werte im Editor | Speicher, Register und Disassemblierung |
| Auswerten eines Ausdrucks, auch eines, der eine Methode aufruft oder einen Wert zuweist, etwa `count = 5` | |
| Aufrufliste, Threads, parallele Stapel und geladene Module | |
| Anhalten bei einer behandelten Ausnahme, mit Typ und Meldung auf einer Karte | |
| Die Ausgabe der App, **Ohne Debugger ausführen** und Neustarten über eine bereits laufende App | |
| **Neu starten**, das das Projekt erstellt und die App erneut startet. Es dauerte 100 Sekunden | |

**Über WLAN** wurden auf einem iPad mit iOS 17.7 getestet: Start, ein Haltepunkt, lokale Variablen, eine Protokollmeldung an einem Haltepunkt, **Neu starten** und **Prozess beenden**.

**Nicht ausprobiert:** ein iPhone, neuere Versionen von iOS, die Releasekonfiguration, Bedingungen an Haltepunkten und ein nicht verbundenes Gerät.

## Die App signieren {#sign-the-app}

Apple lässt eine App auf einem Gerät nur laufen, wenn ein Team sie signiert hat. Die Teams kommen aus den Konten in Xcode, weil Apple nur Xcode erlaubt, sich bei einem Apple-Konto anzumelden.

**Extras > Optionen > Tools > iOS-Signierung** listet die Teams von Xcode auf. Ist Ihres nicht dabei, klicken Sie neben **Teams** auf die Schaltfläche **Mit Xcode anmelden**. Das Fenster führt Sie durch die Anmeldung und ist fertig, wenn Xcode ein neues Team hat. Sie geben das Kennwort in Xcode ein; OpenDevelop sieht es nicht. Um ein Team zu entfernen, melden Sie sich in Xcode ab.

| Konto | Gut zu wissen |
|---|---|
| Kostenlos | Ein Profil ist 7 Tage gültig, und höchstens 3 solcher Apps können auf einem Gerät sein |
| Ein Team des Apple Developer Program (kostenpflichtig) | OpenDevelop erstellt außerdem ein Entwicklungszertifikat und registriert das Gerät, wenn sie fehlen |

Wenn Sie eine App starten, die kein gültiges Profil für das Gerät hat, öffnet sich das Fenster **Für ein iOS-Gerät signieren**:

1. Wählen Sie das Team.
2. Prüfen Sie die **Anwendungs-ID**, etwa `com.example.app`. Sie darf nicht zu einem anderen Team gehören.
3. Wählen Sie **Erstellen und fortfahren**.

Das legt die Anwendungs-ID und ein Entwicklungsprofil in Ihrem Apple-Konto an. **Simulator verwenden** startet die App diesmal stattdessen dort.

- Mit **Nach Ablauf automatisch erneuern** erstellt OpenDevelop beim nächsten Start nach Ablauf des alten Profils ein neues. Damit es keine Profile mehr erstellt, wählen Sie in den Optionen unter **Bereitstellungsprofile** **Nur vorhandene verwenden**.
- OpenDevelop speichert Team und Anwendungs-ID in Ihren eigenen Einstellungen des Projekts, nicht in der Projektdatei.
- Ein Projekt, das ein eigenes `CodesignKey` oder `CodesignProvision` nennt, bleibt unverändert.
- Ein Schlüssel von App Store Connect wird hier nicht gebraucht. Er ist nur für [Mac-Anwendungen](publishing.md#macos).

Die Anmeldung mit Xcode wurde auf einem Mac ausprobiert. Die Entwickler haben auch ein Profil für eine App erstellen lassen, die dann auf einem iPad lief. Sie haben das mit einem Befehl getan, nicht mit F5 und dem Fenster **Für ein iOS-Gerät signieren**, das nicht ausprobiert wurde.

## Was ausprobiert wurde {#what-was-tried}

Unter macOS (Apple Silicon) mit Xcode 27.2, der iOS-Workload 27.2, OpenDevelop 6.0 und der obigen Vorlage: Build, Installation und Start über die Befehlszeile auf einem iOS-26.5-Simulator; und **Debuggen > Ausführen** in der IDE, das erstellte, auf einem iOS-27.2-Simulator installierte und mit laufender App „debugging“ erreichte. **Nicht ausprobiert:** Haltepunkte in einer iOS-App im Simulator, Hot Reload, Releasebuilds und der App Store, ein Intel-Mac, MAUI-iOS-Apps (siehe [Designer](designers.md) für den MAUI-Designer).
