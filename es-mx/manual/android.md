# SDK de Android y emuladores

Dos ventanas de OpenDevelop se ocupan de las herramientas de Android: el **Administrador del SDK de Android** instala y quita las partes del SDK de Android, y el **Administrador de dispositivos** enumera los dispositivos que pueden ser destino de los diseñadores, incluidos los emuladores de Android. Ambos inician las herramientas de línea de comandos del SDK de Android (`sdkmanager`, `avdmanager`) y muestran lo que informan.

Estas ventanas se probaron en macOS (Apple silicon) con un SDK de Android que ya estaba instalado en `~/Library/Android/sdk`, y con OpenDevelop 5.9.8 y una versión de prueba de 6.0.0, como se indica más abajo. No se probaron Windows ni Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Su primera aplicación móvil](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Abrir las ventanas {#open-the-windows}

Las dos entradas están en el menú **Herramientas**: **Administrador del SDK de Android...** y **Administrador de dispositivos...**.

## Qué SDK de Android se usa {#which-android-sdk-is-used}

Las compilaciones y la depuración en el IDE usan el mismo SDK. El IDE toma el primero de estos:

1. `AndroidSdkDirectory`, si su proyecto lo establece.
2. Una variable de entorno `AndroidSdkDirectory` con la que se inició el IDE.
3. La carpeta que eligió en el Administrador del SDK de Android.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. La carpeta habitual de su sistema, por ejemplo `~/Library/Android/sdk` en macOS.

Para las carpetas de los puntos 3 a 6, se omite una carpeta sin `platform-tools/adb` o sin `platforms`, y ningún mensaje lo indica. Una compilación en la línea de comandos no lee la elección del Administrador del SDK.

En macOS con Apple silicon, una aplicación nueva para Android se compiló en el IDE sin ninguna configuración del SDK, mientras que `dotnet build` en la línea de comandos falló con XA5207 en la misma computadora. No probé el orden anterior ni la depuración.

## Administrador del SDK de Android {#android-sdk-manager}

![La ventana del Administrador del SDK de Android](../../manual/images/android-sdk-manager.png)

La ventana se titula **SDK y herramientas de Android**. De arriba abajo:

- **Ubicación del SDK de Android** es un cuadro con una lista desplegable y un botón **...** para buscar la carpeta. El SDK de prueba, en `~/Library/Android/sdk`, se encontró sin ninguna configuración.
- Las pestañas **Plataformas** y **Herramientas**. Cada una es un árbol con las columnas Nombre, Versión, Tamaño y Estado. La indicación sobre el árbol dice "Marque o desmarque elementos para instalarlos o quitarlos."
- Un botón abajo a la izquierda que dice, por ejemplo, "2 actualizaciones disponibles", el contador "Instalar: 0" y el botón **Aplicar cambios**. **Aplicar cambios** aparece atenuado en la captura, donde no hay nada marcado.

La pestaña **Plataformas** tiene un nodo por cada nivel de API, por ejemplo "API Level 36" y "Android 15.0 (API 35)", y un nodo por cada versión preliminar. Un cuadrado relleno en la casilla significa que algunos de los paquetes que hay bajo el nodo, pero no todos, están instalados.

En la computadora de prueba, la herramienta enumeró 613 paquetes, 13 de ellos instalados: tres plataformas, cuatro versiones de Build-Tools, Platform-Tools, dos versiones de Command-line Tools, el Emulator, una imagen del sistema y un NDK. Leer la lista tarda unos segundos.

### Instalar y quitar paquetes {#install-and-remove-packages}

Marque el paquete, o desmarque uno instalado, y haga clic en **Aplicar cambios**. La columna Estado mostró "Por instalar" mientras se ejecutaba la instalación y después "Instalado". No vi el texto durante una eliminación.

Lo probé con el paquete pequeño `sources;android-30` ("Sources for Android 30"). Mostró "Por instalar", después "Instalado" al cabo de unos 20 segundos, y existía la carpeta `~/Library/Android/sdk/sources/android-30`. Lo quité de nuevo del mismo modo, y la carpeta desapareció. Fue en una versión de prueba de 6.0.0. Los desarrolladores de OpenDevelop dicen que instalar un paquete en 5.9.8 podía fallar con "Broken pipe"; no lo probé en 5.9.8. No se probaron paquetes más grandes ni imágenes del sistema.

No probado: la pestaña **Herramientas**, el botón **...**, la elección de otra ubicación del SDK y el botón "actualizaciones disponibles".

## Administrador de dispositivos {#device-manager}

![La ventana del Administrador de dispositivos](../../manual/images/android-device-manager.png)

La ventana se titula **Administrar dispositivos**. Tiene una lista para cada tipo de dispositivo:

- **Esta computadora**,
- **Simuladores de iOS**, con su runtime y estado,
- **Emuladores de Android**, con su nivel de API y estado.

Una línea sobre la lista indica si cada origen está listo, por ejemplo "iOS simulators: ready   Android emulators: ready". La lista de emuladores de Android aparece unos segundos después de abrirse la ventana. La ventana la lee ejecutando `avdmanager list avd`. En la computadora de prueba mostró el único dispositivo virtual que existía, `maui_preview_35`, con el runtime "Android API 35" y el estado Shutdown. Comprobé que `avdmanager` enumera el mismo dispositivo.

Los botones de la derecha son **Iniciar**, **Detener**, **Editar...**, **Eliminar...** y **Ocultar de los selectores**, después **Nuevos simuladores de iOS...** y **Nuevo emulador de Android...**, y **Actualizar**. Los cinco primeros actúan sobre la línea seleccionada y están atenuados mientras no hay nada seleccionado. **Actualizar** vuelve a leer todos los orígenes; se probó, y la lista no cambió.

En la prueba no pude seleccionar una línea con el mouse, así que **Iniciar**, **Detener**, **Editar...**, **Eliminar...** y **Ocultar de los selectores** no se probaron.

### Nuevo emulador de Android {#new-android-emulator}

![La ventana Crear dispositivo virtual Android](../../manual/images/android-new-emulator.png)

**Nuevo emulador de Android...** abre la ventana **Crear dispositivo virtual Android**:

- A la izquierda: **Nombre**, **Dispositivo base**, **Procesador**, **SO** y las casillas **Google APIs** y **Google Play Store**.
- En el centro: una tabla de propiedades con un valor para cada una (batería, cámaras, núcleos de CPU, GPS, modo de emulación de GPU, densidad de la pantalla LCD, memoria (RAM), tamaño de la tarjeta SD y más), un botón al final de cada fila para quitarla, y **Agregar propiedad** con un botón **Agregar** para agregar más.
- A la derecha: **Detalles**.
- **Cancelar** y **Guardar** abajo.

En la prueba, los cuadros **Dispositivo base** y **SO** estaban vacíos al abrirse la ventana, y **Procesador** mostraba `x86_64` aunque la Mac tiene un procesador arm64 y la imagen de sistema instalada es para arm64. La única imagen instalada era `arm64-v8a`; no comprobé si la ventana la ofrece. No llené el formulario, ni hice clic en **Guardar** ni inicié un emulador.

## Qué no se probó {#what-was-not-tried}

- Crear, editar, iniciar, detener y eliminar un dispositivo virtual.
- El Administrador de dispositivos en Windows y Linux, y el Administrador del SDK de Android en cualquier sistema que no sea macOS.
- Ejecutar un programa en un emulador o en un teléfono.
