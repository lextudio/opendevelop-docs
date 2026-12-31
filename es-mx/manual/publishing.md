# Publicar un programa

Cuando su programa esté listo para otras personas, OpenDevelop puede crear lo que instalan: una imagen de disco para macOS, un paquete para Windows o Linux, una aplicación para Android o una carpeta para un servidor web.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Publique una aplicación OpenAvalon](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Qué puede crear {#formats}

| Resultado | Para | Se crea en |
|---|---|---|
| Imagen de disco (`.dmg`) o aplicación (`.app`, también como `.zip`) | macOS | macOS |
| Paquete (`.msix`) | Windows y Microsoft Store | Windows |
| Paquete (`.deb`) | Debian y Ubuntu | Linux o macOS |
| Conjunto (`.aab`) o archivo para instalación directa (`.apk`) | Android y Google Play | Cualquier sistema |
| Carpeta para un servidor web | Navegadores | Cualquier sistema |

El comando existe para los programas que usan OpenAvalon, para los programas de Uno Platform para escritorio y para los proyectos de Android y de navegador. Los paquetes para Windows y Linux necesitan `OpenAvalon.Sdk` 12.0.0-preview.236 o posterior.

Otros programas con ventanas solo obtienen los formatos para macOS, y solo si tienen como destino una plataforma simple como `net10.0`. Un proyecto para WPF o Windows Forms de Microsoft, con un destino como `net10.0-windows`, no tiene el comando: use `dotnet publish` en el [Terminal](terminal.md). Un proyecto de ASP.NET Core tiene [**Publicar en carpeta...**](web-projects.md#publish).

## Publicar {#publish}

1. En el panel **Proyectos**, haga clic con el botón derecho en el proyecto y elija **Publicar…**.
2. **Qué crear:** elija el resultado. Lo que no se puede crear en su computadora aparece en gris, con el motivo.
3. **Acerca de la aplicación:** escriba el nombre, el ID de la aplicación, como `com.example.notes`, y la versión. Para un `.deb`, escriba además el **Mantenedor**, como `Name <name@example.com>`. Cualquiera que obtenga el paquete puede leerlo. Estos valores se guardan en el archivo de proyecto.
4. **Opciones:** elija el procesador y [la firma](#signing). Estas elecciones son suyas y no cambian el proyecto.
5. Elija la **Carpeta para el resultado** y empiece. Un resultado anterior de esa carpeta se conserva.
6. La última página enumera los pasos, con una marca y el tiempo de cada uno. Cuando termine, **Mostrar en la carpeta** abre la carpeta.

Si falla, el panel **Salida** muestra por qué.

La última página muestra además el comando: es un `dotnet publish` con propiedades. Cópielo para hacer lo mismo en un script o en CI. Las contraseñas no están en él.

En macOS, **Personalizar…** crea archivos en el proyecto, como `Platforms/macOS/Info.plist`, en los que puede agregar más información. A partir de entonces se usan.

## ¿Necesita una firma? {#signing}

Una firma indica al sistema quién hizo el programa. Para una primera prueba puede prescindir de una propia:

| Para | Sin firma propia | Con ella |
|---|---|---|
| macOS | Al principio macOS bloquea la descarga. Los usuarios la permiten en **Configuración del Sistema > Privacidad y seguridad** | Se abre con normalidad, después de que Apple la haya comprobado |
| Windows | Microsoft Store acepta el paquete y lo firma ella misma. Fuera de la Store, Windows no lo instala | Windows lo instala donde se confía en el certificado |
| Linux | Un `.deb` no se firma | |
| Android | Una clave de pruebas, solo para ensayos | Google Play lo acepta |

Las claves y los certificados le pertenecen a usted y no al proyecto. Están en **Herramientas > Opciones > Herramientas**, en una página para cada tipo. Las contraseñas se guardan en el almacén de secretos de su sistema. Una computadora Linux sin ese almacén pide la contraseña cada vez.

### macOS {#macos}

Necesita una suscripción de pago al Apple Developer Program y una clave de App Store Connect. Elija **Agregar equipo** junto a **Firma** y siga los pasos. La clave necesita el acceso **Admin**, y Apple ofrece su archivo una sola vez, así que guárdela en un lugar seguro. OpenDevelop la guarda en el llavero de la Mac. Este no es el inicio de sesión con Xcode que usan las [aplicaciones para iOS](ios-apps.md#sign-the-app).

Si su Mac todavía no tiene un certificado **Developer ID Application**, OpenDevelop le guía en la solicitud. Después firma el programa, lo envía a Apple para la comprobación y adjunta la respuesta al resultado.

Los pasos de la última página son firmar, crear la imagen de disco, enviarla a Apple, esperar la comprobación de Apple y adjuntar la respuesta. Mientras firma, cuenta los archivos, como "60 / 87". La comprobación de Apple suele tardar unos minutos, a veces más.

- Si macOS pide la contraseña de su llavero, seleccione **Permitir siempre**. De lo contrario, la vuelve a pedir para cada archivo.
- macOS no puede firmar una aplicación que tenga junto al programa, en `Contents/MacOS`, una carpeta con un punto en el nombre. OpenDevelop lo indica al principio. Esas carpetas deben estar en `Contents/Resources`.

Para una aplicación que ya haya compilado, use **Herramientas > Firmar aplicación de Mac…**. Trabaja sobre una copia y no cambia la propia aplicación.

### Windows {#windows}

**Firma de Windows** enumera sus certificados para la firma de código. Si la clave está en un token de firma, es posible que una ventana del token pida su PIN.

**Crear certificado de prueba…** crea un certificado válido durante un año. OpenDevelop lo guarda en un archivo, no en el almacén de certificados de Windows. Windows instala un paquete firmado con él solo en las computadoras donde se confía en el certificado: elija **Guardar certificado…**, lleve allí el archivo y confíe en él usted mismo. OpenDevelop no lo hace.

Para Microsoft Store, elija **Sin firmar, para Microsoft Store** y escriba el **Editor** que muestra Partner Center.

### Android {#android}

**Firma de Android** tiene sus claves. **Agregar clave de Android…** crea una nueva o toma una de un archivo.

::: warning Conserve una copia de la clave
Cada actualización de una aplicación necesita la misma clave que antes. Si pierde la clave o su contraseña, es posible que no pueda actualizar la aplicación. Use **Guardar una copia…**.
:::

Quitar una clave de la lista no elimina su archivo.

## Qué se probó {#what-was-tried}

Los desarrolladores probaron estas cosas antes de la publicación de la versión 6.0.0:

| Resultado | Qué se probó |
|---|---|
| `.msix` | Creado con el asistente en Windows x64, sin firmar. El programa que contiene se inicia; el paquete no se instaló |
| `.deb` | Creado con el asistente en Ubuntu 26.04 en ARM64, y se comprobó su contenido. El programa se inicia. No se probó a instalarlo con `apt` |
| `.app` y `.zip` | Creados en macOS con el mismo comando, sin certificado. El programa no se inició |
| `.apk` | Firmado con una clave creada por OpenDevelop y comprobado con el `apksigner` de Google. No instalado |
| `.dmg`, `.aab`, carpeta para un servidor web | No probado |
| Páginas de claves de Android y Windows | Agregar, guardar y quitar una clave de Android, en Windows y Ubuntu |

La firma con un certificado real de Apple se probó una vez en **Firmar aplicación de Mac**. El certificado funcionó, pero macOS rechazó la aplicación, porque tenía junto al programa una carpeta con un punto en el nombre. La comprobación de Apple no se probó desde esta ventana ni desde **Publicar…**.
