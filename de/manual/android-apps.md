# Android-Apps: im Emulator erstellen und ausführen

Diese Seite führt durch eine kleine Android-App, von der Vorlage bis zu einem Android-Emulator, zuerst mit der Befehlszeile und dann mit **Debuggen** in OpenDevelop. Zum Installieren des Android SDK und zum Anlegen von Emulatoren siehe [Android SDK und Emulatoren](android.md).

![Die Vorlagen-App läuft im Android-Emulator](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihre erste mobile App](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Was Sie zuerst brauchen {#what-you-need-first}

- Die .NET-**Android-Workload**: `dotnet workload install android`.
- Das Android SDK (siehe [Android SDK und Emulatoren](android.md)) mit der Plattform, auf die die Vorlage abzielt, und einen Emulator (AVD).
- Ein **JDK 17**. Die Build-Tools lehnen einige andere Versionen ab; auf dem hier verwendeten Rechner waren JDK 8, 11, 17 und 25 installiert, und 17 wurde verwendet.

## Die App anlegen und erstellen {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Zuerst schlug dies fehl** mit `error XA5207: Could not find android.jar for API level 37.0`. Die Vorlage zielt auf die neueste API-Stufe ab, und der Build suchte das SDK in `~/Library/Developer/Xamarin/android-sdk-macosx`, nicht in `~/Library/Android/sdk`, wohin Android Studio und der SDK Manager von OpenDevelop es legen. Die eigenen Builds der IDE finden diesen Ordner (siehe [Welches Android SDK verwendet wird](android.md#which-android-sdk-is-used)); auf der Befehlszeile installieren Sie entweder die in der Meldung genannte Plattform oder teilen dem Build mit, wo das SDK liegt:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Dieser Build dauerte etwa eine Minute und erzeugte `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` macht die APK mit einem einfachen `adb install` installierbar; ohne diese Einstellung erwartet ein Debugbuild die schnelle Bereitstellung der IDE.

Starten Sie einen Emulator (**Extras > Geräte-Manager** oder `emulator -avd NAME`; fügen Sie `-no-window` für einen ohne Fenster hinzu) und dann:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Der Name der Activity enthält einen erzeugten Hash; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` gibt Ihren aus. Die App zeigte „Hello, Android!“.

## Aus OpenDevelop ausführen {#run-it-from-opendevelop}

1. Wählen Sie **Datei > Öffnen** und dann `AndroidApp.csproj`; OpenDevelop legt daneben eine `AndroidApp.sln` an.
2. Starten Sie den Emulator. Die Geräteauswahl für das Projekt bietet **Automatisch** und jedes angeschlossene Gerät oder jeden Emulator (hier `emulator-5554`).
3. Wählen Sie **Debuggen > Ausführen** (F5). Die Ausgabe **Debuggen** meldete „Connecting to Android debug adapter...“ und dann „Connected to Android debug adapter“, etwa eine Minute nach dem Start, und die App lief im Emulator.

## Was ausprobiert wurde {#what-was-tried}

Unter macOS (Apple Silicon) mit der Android-Workload 37.2, einem arm64-Emulator mit Android 15 und OpenDevelop 6.0: das Erstellen, Installieren und Starten auf der Befehlszeile sowie **Debuggen > Ausführen**, das den Debugadapter verband und die App ausführte. Der Lauf in der IDE erfolgte nach dem oben beschriebenen Build auf der Befehlszeile, daher zeigte der Bereich **Debuggen** keine Buildausgabe; ob die IDE von selbst mit derselben SDK-Einstellung erstellt, wurde **nicht** geprüft. **Nicht ausprobiert:** Haltepunkte in einer Android-App, Hot Reload, echte Geräte, Releasebuilds und Signieren, Windows und Linux, MAUI-Android-Apps.
