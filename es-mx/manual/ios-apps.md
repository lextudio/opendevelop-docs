# Aplicaciones para iOS: compilar y ejecutar en el simulador

Esta página recorre una pequeña aplicación para iOS, desde la plantilla hasta el simulador de iOS, primero con la línea de comandos y después con **Depurar** en OpenDevelop. Necesita una Mac: las herramientas de iOS usan Xcode.

![La aplicación de la plantilla ejecutándose en el simulador de iOS](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Su primera aplicación móvil](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Lo que necesita primero {#what-you-need-first}

- Una Mac con **Xcode** instalado y abierto una vez, de modo que haya aceptado su licencia e instalado los simuladores.
- La **carga de trabajo de iOS** de .NET: `dotnet workload install ios`. Compruébelo con `dotnet workload list`.
- OpenDevelop no necesita una identidad de firma ni una cuenta de Apple para el simulador. Un dispositivo real sí: consulte [Depurar en un iPhone o iPad](#debug-on-an-iphone-or-ipad).

## Crear y compilar la aplicación {#create-and-build-the-app}

En un terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

La primera compilación tardó cerca de un minuto. Mostró una advertencia, que el archivo de configuración de Xamarin `Settings.plist` está en desuso; la compilación se completó igualmente. La aplicación está en `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. En una Mac con Intel, use `iossimulator-x64`.

Para ponerla en un simulador a mano:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

La aplicación mostró "Hello, iOS!".

## Ejecutarla desde OpenDevelop {#run-it-from-opendevelop}

1. Elija **Archivo > Abrir** y seleccione `IosApp.csproj`. OpenDevelop crea un `IosApp.sln` al lado.
2. En **Depurar > iOS Simulator**, las opciones son **Automático** y todos los simuladores que enumera `xcrun simctl`, cada uno con su versión de iOS. El que está arrancado tiene un punto. Elija uno o deje **Automático**.
3. Elija **Depurar > Ejecutar** (F5). La salida de **Depurar** muestra la compilación, después "Installing on iPhone 17 (iOS 27.2)...", y la aplicación se inicia en el simulador con el depurador asociado.

**Tenga paciencia la primera vez.** Con **Automático**, OpenDevelop eligió un iPhone 17 con iOS 27.2 que nunca se había arrancado. El paso de instalación tardó unos cinco minutos antes de que apareciera la aplicación, y mientras tanto la salida de **Depurar** no mostró nada nuevo. Un simulador que ya se había arrancado y una segunda ejecución fueron mucho más rápidos: solo la compilación tardó siete segundos. Si le preocupa la espera, arranque usted mismo el simulador una vez (`xcrun simctl boot ...` y `xcrun simctl bootstatus ... -b`) antes de la primera ejecución.

## Depurar en un iPhone o iPad {#debug-on-an-iphone-or-ipad}

Allí la aplicación no es un proceso de su Mac, así que el depurador no puede asociarse a ella desde fuera. OpenDevelop pone un pequeño agente (`SharpDbg.IosAgent`) dentro de la aplicación. El agente se ejecuta dentro de la aplicación y se comunica con el IDE por el cable USB o por Wi-Fi.

**Qué necesita.**

- Todo lo anterior, y el dispositivo emparejado con la Mac. Conéctelo con un cable USB, o téngalo en la misma red que la Mac.
- Una cuenta de Apple con la que Xcode tenga la sesión iniciada. Basta con una gratuita para probar su aplicación: consulte [Firmar la aplicación](#sign-the-app).

**Pasos.**

1. En **Depurar > Dispositivo iOS**, o en la lista desplegable situada junto a **Ejecutar** en la barra de herramientas, los dispositivos emparejados que conoce `devicectl` aparecen junto a los simuladores. Un punto marca uno al que se puede llegar, por cable o por Wi-Fi. Elija su dispositivo. La elección se guarda con el proyecto. Si la aplicación todavía no tiene un perfil de aprovisionamiento válido para el dispositivo, OpenDevelop pregunta [cómo firmarla](#sign-the-app) cuando presiona F5.
2. Presione F5. OpenDevelop compila la aplicación para `ios-arm64` con el agente dentro, de modo que el SDK de iOS firma los dos. Inicia la aplicación con `devicectl` y se conecta al agente. Si hay un cable conectado, usa el cable. La salida de la aplicación aparece en el panel **Depurar**.
3. Establezca puntos de interrupción, ejecute paso a paso y examine las variables. **Depurar > Detener el proceso** finaliza la aplicación en el dispositivo.

**Conviene saber.**

- **iOS finaliza una aplicación que tarda unos 20 segundos en iniciarse,** y el tiempo en un punto de interrupción cuenta. Cuando me detuve en `FinishedLaunching` más tiempo que ese, la aplicación desapareció y la sesión de depuración terminó. Después del inicio no existe ese límite: mantuve la aplicación en un punto de interrupción de un temporizador durante 40 segundos y siguió.
- **Automático** siempre significa un simulador. Un dispositivo que eligió y que no está conectado es un error. OpenDevelop nunca elige otro por usted.
- La aplicación espera hasta 15 segundos a que el IDE se conecte, porque iOS finaliza una aplicación que tarda demasiado en iniciarse.
- Por Wi-Fi, el depurador usa el túnel cifrado que macOS mantiene entre la Mac y un dispositivo emparejado. El puerto de depuración no está abierto a otras computadoras de la red.
- No se admite asociarse a una aplicación que ya se esté ejecutando en el dispositivo.
- Si F5 justo después de abrir la solución falla con `NETSDK1047`, vuelva a presionarlo. A mí me ocurrió una vez.

**Lo que funciona y lo que no.** Lo probé en un iPad Pro (10,5 pulgadas) con iOS 17.7 por USB, desde una Mac con Apple silicon y Xcode 27.2, con una compilación de desarrollo.

| Funciona | No funciona en un dispositivo |
|---|---|
| Puntos de interrupción, también uno que agregue mientras se ejecuta la aplicación, puntos de interrupción en funciones y un mensaje de registro en un punto de interrupción | Un valor nuevo en la ventana **Variables locales** |
| Paso a paso por procedimientos, por instrucciones y para salir, e **Interrumpir** | Establecer la instrucción siguiente |
| Variables locales, los miembros de un objeto, Automático y los valores en el editor | Memoria, Registros y Desensamblado |
| Evaluar una expresión, también una que llame a un método o asigne un valor, como `count = 5` | |
| Pila de llamadas, subprocesos, pilas paralelas y módulos cargados | |
| Detenerse en una excepción controlada, con su tipo y mensaje en una tarjeta | |
| La salida de la aplicación, **Ejecutar sin depurador** y volver a iniciar sobre una aplicación que ya se está ejecutando | |
| **Reiniciar**, que compila el proyecto e inicia de nuevo la aplicación. Tardó 100 segundos | |

**Por Wi-Fi** se probaron estas cosas en un iPad con iOS 17.7: el inicio, un punto de interrupción, las variables locales, un mensaje de registro en un punto de interrupción, **Reiniciar** y **Detener el proceso**.

**No probado:** un iPhone, versiones más recientes de iOS, la configuración Release, condiciones en los puntos de interrupción y un dispositivo no conectado.

## Firmar la aplicación {#sign-the-app}

Apple permite que una aplicación se ejecute en un dispositivo solo cuando un equipo la ha firmado. Los equipos proceden de las cuentas de Xcode, porque Apple solo permite que Xcode inicie sesión en una cuenta de Apple.

**Herramientas > Opciones > Herramientas > Firma de iOS** enumera los equipos de Xcode. Si el suyo no está, haga clic en el botón **Iniciar sesión con Xcode** situado junto a **Equipos**. La ventana le guía en el inicio de sesión y termina cuando Xcode tiene un equipo nuevo. La contraseña la escribe en Xcode; OpenDevelop no la ve. Para quitar un equipo, cierre la sesión en Xcode.

| Cuenta | Conviene saber |
|---|---|
| Gratuita | Un perfil es válido durante 7 días, y en un dispositivo puede haber como máximo 3 aplicaciones así |
| Un equipo del Apple Developer Program (de pago) | OpenDevelop crea además un certificado de desarrollo y registra el dispositivo, cuando faltan |

Cuando inicia una aplicación que no tiene un perfil válido para el dispositivo, se abre la ventana **Firmar para un dispositivo iOS**:

1. Elija el equipo.
2. Compruebe el **ID de la aplicación**, como `com.example.app`. No debe pertenecer a otro equipo.
3. Elija **Crear y continuar**.

Esto crea el ID de la aplicación y un perfil de desarrollo en su cuenta de Apple. **Usar un simulador** inicia la aplicación allí esta vez.

- Con **Renovar automáticamente cuando caduque**, OpenDevelop crea un perfil nuevo en el siguiente inicio después de que haya caducado el antiguo. Para que no cree perfiles, elija **Usar solo los existentes** en **Perfiles de aprovisionamiento** en las opciones.
- OpenDevelop guarda el equipo y el ID de la aplicación en su propia configuración del proyecto, no en el archivo de proyecto.
- Un proyecto que indique su propio `CodesignKey` o `CodesignProvision` se deja como está.
- Aquí no se necesita una clave de App Store Connect. Solo es para las [aplicaciones de Mac](publishing.md#macos).

El inicio de sesión con Xcode se probó en una Mac. Los desarrolladores también hicieron crear un perfil para una aplicación que después se ejecutó en un iPad. Lo hicieron con un comando, no con F5 ni con la ventana **Firmar para un dispositivo iOS**, que no se probó.

## Qué se probó {#what-was-tried}

En macOS (Apple silicon) con Xcode 27.2, la carga de trabajo de iOS 27.2, OpenDevelop 6.0 y la plantilla anterior: la compilación, instalación y ejecución desde la línea de comandos en un simulador de iOS 26.5; y **Depurar > Ejecutar** en el IDE, que compiló, instaló en un simulador de iOS 27.2 y llegó a "debugging" con la aplicación en ejecución. **No probado:** puntos de interrupción en una aplicación para iOS en el simulador, Recarga activa, compilaciones de versión y App Store, una Mac con Intel, aplicaciones MAUI para iOS (consulte [Diseñadores](designers.md) para el diseñador de MAUI).
