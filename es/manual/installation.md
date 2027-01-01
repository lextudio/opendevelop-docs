---
description: Descargue e instale OpenDevelop en Windows, macOS o Ubuntu, y elija el runtime y el SDK de .NET que necesita.
---

# Instalar OpenDevelop

Para probar OpenDevelop sin instalar nada, abra la [versión web](web.md) en Chrome o Edge. Es una versión preliminar y
no es tan estable como la versión que se instala.

## Qué necesita {#what-you-need}

- Un equipo con Windows, macOS o Ubuntu. Consulte [Sistemas compatibles](#supported-systems). Las versiones para [tabletas Android](../features/mobile-and-web.md#on-an-android-tablet) y [iPad](../features/mobile-and-web.md#on-the-ipad) llegarán próximamente.
- El [runtime de .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), que ejecuta el propio OpenDevelop.
- Un SDK de .NET, que compila sus proyectos. El instalador del SDK incluye el runtime correspondiente, así que el SDK de .NET 11 cubre ambos.
  Los proyectos nuevos tienen como destino .NET 10 si su runtime también está instalado y, si no, la versión más reciente que tenga.
- Para los proyectos que ya tiene: deben ser [de estilo SDK](projects.md#sdk-style). Los archivos de proyecto más antiguos no se admiten.

## Sistemas compatibles {#supported-systems}

| Sistema | Procesador | Soporte |
|---|---|---|
| Windows | x64, ARM64 | Oficial |
| macOS | Apple silicon | Oficial |
| Ubuntu 26.04 o posterior | x64, ARM64 | Oficial |
| Otras distribuciones de Linux | x64, ARM64 | El mejor posible, sin garantía |

**Oficial** significa que compilamos y probamos OpenDevelop para este sistema, y que trabajamos en los fallos que aparecen en él.

**El mejor posible, sin garantía** significa que OpenDevelop puede funcionar ahí, pero no lo probamos. La distribución necesita glibc 2.43 o posterior. Puede
informar de un fallo, pero no prometemos corregirlo. Si el fallo también aparece en Ubuntu, dígalo en el informe.

Lo que este manual dice sobre el IDE en Linux se refiere a Ubuntu.

## Descargar e iniciar {#download-and-start}

Descargue el archivo para su sistema desde la [página de versiones](https://github.com/lextudio/OpenDevelop/releases) y lea los
problemas conocidos en las notas de la versión.

**Windows.** Extraiga `OpenDevelop-win.7z`. Windows 11 abre los archivos `.7z` por sí mismo; las versiones anteriores necesitan 7-Zip. Ejecute
`OpenDevelop.exe`, o `OpenDevelopARM64.exe` en un equipo ARM64.

Las versiones publicadas incluyen también `OpenDevelop-setup.exe` para Windows 11. Descarga
OpenDevelop, pide una carpeta y lo instala en ella. Toma la versión más reciente. Una carpeta de su perfil de usuario no necesita derechos de administrador. El instalador no instala .NET: avisa
si falta el runtime. Consulte
[Iniciar OpenDevelop en Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) (en inglés) si el IDE no se inicia.

**macOS.** Abra `OpenDevelop-macos.dmg` y copie OpenDevelop en la carpeta Aplicaciones. La primera vez, macOS pregunta si se debe abrir un programa de Internet: elija **Abrir**. Desde la versión 6.0.0, OpenDevelop está firmado y Apple lo ha comprobado.

Si macOS se niega a abrir una versión anterior, quite la marca de cuarentena e iníciela de nuevo:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu y otras distribuciones de Linux.** Extraiga `OpenDevelop-linux-x64.tar.xz` u `OpenDevelop-linux-arm64.tar.xz` y ejecute el archivo `OpenDevelop` que contiene.
Si no se inicia, consulte [Iniciar OpenDevelop en Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) (en inglés) para ver
las bibliotecas que necesita.

A partir de la 6.0.1, el script de inicio `OpenDevelop` también encuentra un SDK de .NET que no está en su `PATH`, por ejemplo en `~/.dotnet`. Si no encuentra ningún runtime de .NET 11, indica qué instalar.

Los cuadros de diálogo que abren o guardan archivos y carpetas usan `zenity` o `kdialog`. Si no está instalado ninguno de los dos, no aparece ningún cuadro de diálogo de este tipo.
En Ubuntu, instale uno con `sudo apt install zenity`.

## Elegir el SDK de .NET {#choose-the-net-sdk}

OpenDevelop compila, depura y prueba sus proyectos con el SDK seleccionado en **Herramientas > Opciones > General > .NET SDK**. El
predeterminado es el SDK instalado para todo el sistema.

La página enumera los SDK que encuentra OpenDevelop, hasta el SDK de .NET 11. Para usar otro, como un SDK más reciente o uno que
haya extraído en una carpeta, elija **Agregar ruta personalizada...**.

### Herramientas de compilación en Windows {#build-tools}

En Windows, la misma página tiene el grupo **Herramientas de compilación**. Indica qué programa compila sus proyectos .NET:

- **Compilar los proyectos .NET con la CLI de .NET**, la opción predeterminada.
- **Compilar los proyectos .NET con el MSBuild de Visual Studio**. La restauración, la compilación, la recompilación, la limpieza y la publicación se ejecutan entonces con ese programa, con el SDK elegido arriba. La publicación no se ha probado con esta opción.

Debajo se elige el Visual Studio o las Build Tools que se van a usar: **Automático**, que toma la más reciente, una de la lista o una carpeta que usted seleccione. Los [proyectos de C++](cpp-projects.md), y los proyectos que hacen referencia a uno, siempre la necesitan, con independencia de lo elegido arriba. Si la que seleccionó ya no existe, aparece un mensaje. OpenDevelop no usa otra en su lugar. El cambio se aplica al momento, sin reiniciar.

Con MSBuild, tenga en cuenta lo siguiente:

- Los proyectos de F# necesitan el compilador de F#, que se añade con Visual Studio Installer. Sin él, use la CLI de .NET.
- Si el Visual Studio es demasiado antiguo para el SDK elegido, OpenDevelop toma de la misma carpeta el SDK anterior más reciente que ese Visual Studio pueda usar y que sea suficientemente nuevo para sus proyectos. Si no hay ninguno, o si `global.json` fija el SDK, un mensaje lo indica. Este caso no se ha probado.
- Un proyecto que usa OpenAvalon necesita la versión de OpenAvalon que viene con OpenDevelop 6.0.1, o una posterior. Las versiones anteriores no se compilan con MSBuild.
- Un proyecto con recursos en un segundo idioma puede detenerse con `MSB3086`. Consulte [Solución de problemas](troubleshooting.md#al-exe).

## Actualizaciones {#updates}

**Ayuda > Buscar actualizaciones** busca una versión más reciente. Para actualizar, descargue la nueva versión y sustituya la anterior. Su
configuración se guarda en una carpeta de su cuenta de usuario, no en la carpeta del programa.

::: tip Si tiene una versión candidata de la 6.0.0
**Buscar actualizaciones** ofrece la versión más reciente en la RC9 y posteriores. En la RC8 y anteriores dice que tiene la versión más reciente: descárguela usted mismo desde la [página de versiones](https://github.com/lextudio/OpenDevelop/releases).
:::

Si instaló OpenDevelop en Windows con `OpenDevelop-setup.exe`, ejecútelo de nuevo para actualizar. Puede quitar OpenDevelop en
**Configuración > Aplicaciones** de Windows.

## Idioma del IDE {#language-of-the-ide}

Elija el idioma de los menús y las ventanas en **Herramientas > Opciones > General > Idioma de la interfaz**. Además del inglés hay 21:
chino (simplificado y tradicional), checo, neerlandés, finés, francés, alemán, húngaro, italiano, japonés, coreano, noruego,
polaco, portugués (Portugal y Brasil), rumano, ruso, español (España y México), sueco y turco.

A partir de OpenDevelop 6.0.2 también puede usar el botón de idioma situado en el extremo derecho de la fila de menús, a la izquierda de **Iniciar sesión** o de su cuenta de GitHub. Muestra los idiomas con su propio nombre, con una marca de verificación en el actual, y la elección se aplica de inmediato. El botón es para el ratón. Con el teclado, use la página de opciones.

Muchos textos son traducciones hechas con IA que
todavía no ha leído ningún hablante nativo. Díganos qué está mal en el
[issue de su idioma](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

Siguiente: [Su primer proyecto](first-project.md).
