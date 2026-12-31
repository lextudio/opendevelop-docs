# Marco de interfaz de usuario

OpenAvalon lleva el conocido modelo de programación de WPF a destinos de escritorio, móvil y navegador. El propio OpenDevelop usa OpenAvalon para ejecutar su IDE basado en WPF en Windows, macOS y Linux. Los paquetes de OpenAvalon son versiones preliminares; pruebe su aplicación en cada destino antes de planificar una publicación.

[Explore OpenAvalon](/es-mx/openavalon/) para ver qué ofrece en cada plataforma.

## Comience aquí {#start-here}

1. [Su primer programa de OpenAvalon](first-program.md): cree un programa pequeño y ejecútelo en su sistema.
2. [Migrar un programa de WPF o Windows Forms](migrating.md): cambie un proyecto existente paso a paso.
3. [OpenAvalon](openavalon.md): qué ofrece, incluida la compilación de XAML, los hosts para móvil y navegador, la accesibilidad y la impresión.
4. [Usar los paquetes de OpenAvalon](use-openavalon.md): agregue el origen de paquetes y active el generador de código fuente de XAML.

## De qué está hecho {#what-it-is-made-of}

OpenAvalon ejecuta programas de WPF y de Windows Forms en Windows, macOS y Linux, y programas de WPF en iOS, Android y en el navegador, en WebAssembly. Un programa puede usar WPF, Windows Forms o ambos. El motor gráfico que hay debajo dibuja con Metal, Vulkan o Direct3D 12, y en el navegador con WebGPU. Normalmente no elige usted las partes: las trae `OpenAvalon.Sdk`.

OpenAvalon lo mantiene LeXtudio, igual que OpenDevelop. Su código propio usa la [licencia MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE); los [avisos de terceros](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) enumeran los proyectos que incluye y sus licencias.

## De dónde procede {#where-it-comes-from}

OpenAvalon reúne el código de tres proyectos de código abierto de Wiesław Šoltés: LibreWPF, LibreWinForms y ProGPU. Tienen licencia MIT, y estamos agradecidos por ellos. LeXtudio agrega su propio trabajo de diseño y parches, incorpora el trabajo nuevo de estos proyectos, les ofrece sus cambios y publica paquetes que encajan entre sí.

## Comparación con WPF y Windows Forms de Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Sistemas | Windows | Windows, macOS y Linux |
| Estado | Producto con soporte | Versión preliminar |
| Parte del SDK de .NET | Sí | No, el archivo de proyecto nombra el paquete `OpenAvalon.Sdk` |
| Impresión y accesibilidad | Sí | Varían según la distribución y la plataforma; consulte [OpenAvalon](openavalon.md) |

OpenDevelop funciona con ambos. Para un proyecto nuevo, considere empezar con `OpenAvalon.Sdk`, también cuando el programa sea primero para Windows: es con el que mejor funciona OpenDevelop. Las plantillas de proyecto están incluidas, la vista de diseño funciona en Windows, macOS y Linux, y el programa puede ejecutarse más adelante en los demás sistemas. [Su primer programa de OpenAvalon](first-program.md) muestra cómo empezar.

Elija la versión de Microsoft si necesita un producto con soporte en lugar de una versión preliminar. La vista de diseño de un proyecto que la usa solo está disponible en Windows.

## Obtener ayuda {#getting-help}

Las preguntas, ideas e reportes de errores son bienvenidos como [incidencias de GitHub en OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), tanto si tratan del IDE como de OpenAvalon. Incluya la versión del paquete, el sistema operativo y la arquitectura, y un programa pequeño que reproduzca el problema.
