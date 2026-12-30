<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Su primera aplicación móvil

Prepare las herramientas para Android o iOS y luego compile, ejecute y depure una aplicación.

Esta es la guía paso a paso **Su primera aplicación móvil** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Instale la carga de trabajo de .NET {#workload}

Abra el panel "Terminal" y ejecute esta línea para Android:

```bash
dotnet workload install android
```

Para iOS necesita una Mac y esta línea:

```bash
dotnet workload install ios
```

Si el comando pide derechos de administrador, ponga sudo antes en macOS y Linux, o ejecútelo como administrador en Windows.

## 2. Instale las herramientas de la plataforma {#tools}

Android: instale un JDK 17. Luego elija Herramientas > Administrador del SDK de Android, marque la plataforma más reciente y Platform-Tools, Build-Tools y Emulator en la pestaña Tools, y presione "Aplicar cambios".

iOS: instale Xcode desde la App Store y ábralo una vez.

## 3. Prepare un dispositivo {#device}

Abra el Administrador de dispositivos, cree un emulador de Android o un simulador de iOS e inícielo. El primer inicio tarda unos minutos.

Botón en el IDE: **Administrador de dispositivos**

## 4. Cree la aplicación {#create}

Elija Archivo > Nuevo > Solución y luego "Android Application" o "iOS Application". Escriba un nombre y cree la solución.

## 5. Elija dónde se ejecuta {#target}

La lista junto al botón Ejecutar de la barra de herramientas tiene los dispositivos, emuladores y simuladores. "Automático" toma uno que esté listo.

## 6. Ejecute la aplicación {#run}

Presione F5. OpenDevelop compila la aplicación, la instala en el dispositivo y la inicia. La primera vez tarda unos minutos; el panel "Salida" muestra en qué va.

## 7. Deténgase en un punto de interrupción {#breakpoint}

Ponga un punto de interrupción en MainActivity.cs, en el método OnCreate, o para iOS en AppDelegate.cs, en el método FinishedLaunching. Vuelva a presionar F5. El depurador funciona igual que con un programa en esta computadora.

## 8. Cambie la aplicación {#change}

Busque en el proyecto "Hello, Android!" o "Hello, iOS!", escriba un texto propio y presione F5.

## 9. Ejecútela en su propio teléfono {#phone}

Android: active la depuración por USB en las opciones de desarrollador del teléfono y conéctelo.

iOS: vincule el iPhone o iPad con la Mac. El proyecto además necesita una identidad de firma y un perfil de aprovisionamiento.

El teléfono aparece entonces en la lista junto al botón Ejecutar.

[Más sobre dispositivos iOS](../../../manual/ios-apps.md)

## Más información {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
