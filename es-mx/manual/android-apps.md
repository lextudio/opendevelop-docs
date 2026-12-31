# Aplicaciones para Android: compilar y ejecutar en el emulador

Esta página recorre una pequeña aplicación para Android, desde la plantilla hasta un emulador de Android, primero con la línea de comandos y después con **Depurar** en OpenDevelop. Para instalar el SDK de Android y crear emuladores, consulte [SDK de Android y emuladores](android.md).

![La aplicación de la plantilla ejecutándose en el emulador de Android](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Su primera aplicación móvil](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Lo que necesita primero {#what-you-need-first}

- La **carga de trabajo de Android** de .NET: `dotnet workload install android`.
- El SDK de Android (consulte [SDK de Android y emuladores](android.md)) con la plataforma de destino de la plantilla, y un emulador (AVD).
- Un **JDK 17**. Las herramientas de compilación rechazan algunas otras versiones; la computadora usada aquí tenía instalados JDK 8, 11, 17 y 25, y se usó el 17.

## Crear y compilar la aplicación {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Esto falló al principio** con `error XA5207: Could not find android.jar for API level 37.0`. La plantilla tiene como destino el nivel de API más reciente, y la compilación buscó el SDK en `~/Library/Developer/Xamarin/android-sdk-macosx`, no en `~/Library/Android/sdk`, donde lo colocan Android Studio y el Administrador del SDK de OpenDevelop. Las compilaciones propias del IDE encuentran esa carpeta (consulte [Qué SDK de Android se usa](android.md#which-android-sdk-is-used)); en la línea de comandos, instale la plataforma que nombra el mensaje o indique a la compilación dónde está el SDK:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Esa compilación tardó cerca de un minuto y generó `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` hace que el APK se pueda instalar con un simple `adb install`; sin él, una compilación Debug espera la implementación rápida del IDE.

Inicie un emulador (**Herramientas > Administrador de dispositivos...** o `emulator -avd NAME`; agregue `-no-window` para uno sin ventana) y después:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

El nombre de la actividad tiene un hash generado; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` muestra el suyo. La aplicación mostró "Hello, Android!".

## Ejecutarla desde OpenDevelop {#run-it-from-opendevelop}

1. Elija **Archivo > Abrir** y seleccione `AndroidApp.csproj`; OpenDevelop crea un `AndroidApp.sln` al lado.
2. Inicie el emulador. La elección de dispositivo del proyecto ofrece **Automático** y cada dispositivo o emulador conectado (aquí `emulator-5554`).
3. Elija **Depurar > Ejecutar** (F5). La salida de **Depurar** decía "Connecting to Android debug adapter..." y luego "Connected to Android debug adapter", cerca de un minuto después del inicio, y la aplicación se estaba ejecutando en el emulador.

## Qué se probó {#what-was-tried}

En macOS (Apple silicon) con la carga de trabajo de Android 37.2, un emulador Android 15 arm64 y OpenDevelop 6.0: la compilación, instalación y ejecución desde la línea de comandos, y **Depurar > Ejecutar**, que conectó el adaptador de depuración y ejecutó la aplicación. La ejecución en el IDE se hizo después de la compilación por línea de comandos anterior, así que el panel **Depurar** no mostró ninguna salida de compilación; **no** se comprobó si el IDE compila por sí solo con el mismo valor de SDK. **No probado:** puntos de interrupción en una aplicación para Android, Recarga activa, dispositivos reales, compilaciones de versión y firma, Windows y Linux, aplicaciones MAUI para Android.
