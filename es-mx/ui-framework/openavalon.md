# OpenAvalon

[OpenAvalon](/es-mx/openavalon/) es una distribución de código abierto de WPF y Windows Forms, mantenida por LeXtudio. Lleva un modelo de programación conocido a destinos de escritorio, móvil y navegador. OpenDevelop usa OpenAvalon, y otras aplicaciones pueden usarlo sin OpenDevelop. Los paquetes son versiones preliminares, y la compatibilidad depende de la aplicación y la plataforma.

OpenAvalon reúne el código de tres proyectos de código abierto de Wiesław Šoltés, LibreWPF, LibreWinForms y ProGPU, y agrega nuestro propio trabajo de diseño y parches. Estamos agradecidos por estos proyectos: incorporamos su trabajo nuevo y les ofrecemos nuestros cambios. Los paquetes se llaman `OpenAvalon.*` y encajan entre sí, así que su programa solo hace referencia a ellos.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Ejecutar un programa WPF o Windows Forms en todos los sistemas](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Cómo se dibuja el texto {#how-text-is-drawn}

El diseño y las posiciones de los glifos proceden del motor gráfico propio de OpenAvalon, así que las líneas se cortan en los mismos sitios en todos los modos. Solo difieren los píxeles de los glifos. Pueden proceder del rasterizador del sistema, y entonces se parecen al texto de los demás programas de allí, o del propio de OpenAvalon (ProGPU), y entonces se ven igual en todos los sistemas.

En Windows, esto se refiere a las ventanas que dibuja el representador propio de OpenAvalon, que es un modo opcional. Las ventanas de WPF normales usan allí el representador propio de WPF.

| Sistema | Modo | Bueno para | Límites | Cómo obtenerlo |
|---|---|---|---|---|
| Windows | **ClearType**, mediante DirectWrite: el rojo, el verde y el azul se cubren por separado | El texto más nítido en pantallas LCD corrientes al 100 %, y lo que muestran normalmente los programas de WPF | Necesita una ventana opaca. Se ven bordes de color al ampliar el texto, también en capturas de pantalla | Predeterminado si ClearType está activado en Windows; `UseClearType` = `true` |
| Windows | **Escala de grises**, mediante DirectWrite: una cobertura por píxel | Sin bordes de color. Correcto también en ventanas transparentes y en capas almacenadas en caché. El aspecto de WinUI | Algo menos nítido que ClearType al 100 % | Predeterminado si ClearType está desactivado en Windows; `UseClearType` = `false` |
| macOS | **Core Text**, con suavizado de fuentes: una cobertura por píxel | Próximo a los programas nativos de Mac, con astas algo más gruesas. Sin bordes de color. Admite fuentes variables | Se ve distinto del mismo programa en otros sistemas | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 bits | **FreeType**, sin hinting, con las astas ligeramente reforzadas | Próximo a otros programas de Linux | Necesita `libfreetype.so.6`. Las fuentes variables las dibuja OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Todos | **El propio de OpenAvalon** | El mismo aspecto en todos los sistemas | Se ve distinto de los demás programas del sistema | Predeterminado en macOS y Linux; en Windows `UseNativeGlyphRasterization` = `false`. El único modo hasta ahora en iPad, Android y en el navegador |

Cuál elegir:

- **No establezca nada en Windows** para un programa de escritorio normal. **Elija la escala de grises** allí para ventanas transparentes, o cuando haga imágenes de su programa.
- **Active el rasterizador del sistema** en macOS y Linux cuando su programa deba verse como los demás de allí. OpenDevelop lo hace en ambos; en macOS, **Dibujar el texto al estilo de macOS** en sus opciones lo desactiva.
- **Elija el propio de OpenAvalon** cuando tenga que verse igual en todas partes.

### Establecer el modo {#set-the-text-mode}

En el archivo de proyecto:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

O en código, con la clase `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` se establece de las mismas dos maneras. Un cambio se ve cuando la ventana se vuelve a dibujar.

### Cuándo toma el relevo otro modo {#when-another-mode-takes-over}

- Donde ClearType no puede funcionar, el texto se dibuja en escala de grises. `UseClearType` no cambia nada fuera de Windows, y el texto que allí pide ClearType lo dibuja el propio OpenAvalon.
- OpenAvalon dibuja los glifos que el rasterizador del sistema no dibuja: el texto girado en Windows, y en macOS y Linux los glifos de color y los tamaños inferiores a 6 o superiores a 48 píxeles físicos.
- `TextOptions.TextRenderingMode` en un elemento prevalece sobre la configuración.
- La variable de entorno `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` desactiva el rasterizador del sistema en todos los sistemas. Úsela para comparar.

En Windows, los desarrolladores compararon los modos con DirectWrite, con la fuente Inter de 12 a 24 píxeles, en una escala de 0 a 255: ClearType difiere como máximo en 4, la escala de grises como máximo en 2, y el dibujo propio de OpenAvalon entre 13 y 36 de media.

Esta sección describe OpenAvalon 12.0.0-preview.242. Compilé un programa con ambas configuraciones en macOS, pero no comparé los modos en cada sistema. La disponibilidad de fuentes y los métodos de entrada varían según la plataforma. Consulte [Fuentes, colores y temas](/es-mx/manual/appearance#editor-font) para la configuración de texto de OpenDevelop.

## WPF y Windows Forms en un solo programa {#wpf-and-windows-forms-in-one-program}

Un programa puede usar ambos marcos, y el repositorio tiene un ejemplo de ello (`WpfWinFormsHello`). Comparten parte de la pila que tienen debajo, pero todavía no toda:

| Capa | Estado |
|---|---|
| Texto y representación | Compartido: ambos marcos dibujan a través de `OpenAvalon.Rendering` y `OpenAvalon.Text` (fuentes, conformado, rasterización de glifos, texto enriquecido) |
| Método de entrada y cuadros de diálogo de archivo | Compartido: una sola copia del código sirve a WPF y Windows Forms |
| WebView2 | Compartido: los controles de WPF y Windows Forms se apoyan en el mismo núcleo de WebView2 |
| Accesibilidad en macOS | Compartido: un solo puente hacia las API nativas de accesibilidad sirve a ambos |
| Ensamblados de runtime | Compartido: una sola copia de `System.Private.Windows.Core` y Accessibility |
| Portapapeles, y arrastrar y soltar con otros programas | Compartido a partir de 12.0.0-preview.225. En Windows, WPF conserva su propio código de portapapeles |
| Ventanas y elementos emergentes, monitores, cuadros de diálogo de mensaje, color y fuente | Todavía no compartido: cada marco tiene los suyos |
| `WindowsFormsHost` (Windows Forms dentro de WPF) | Funciona en macOS y Linux (arm64, Wayland y X11). En Windows, el formulario hospedado se muestra en la ventana de WPF; no se comprobaron la entrada, el foco ni el cambio de tamaño dentro de él |

Lo leí en la matriz de compatibilidad del repositorio, y no ejecuté los ejemplos para esta página. "El texto enriquecido es compartido" es el diseño de la pila de texto; no lo comprobé por separado.

## Usado a diario por un programa grande {#used-every-day-by-a-large-program}

OpenDevelop es un programa de WPF grande: un IDE con acoplamiento, un editor de código, diseñadores, un terminal, un depurador y muchas ventanas de herramientas. Se ejecuta sobre OpenAvalon en Windows, macOS y Linux, y sus propias pruebas inician el IDE real y lo manejan: se ejecutan en Windows y Linux en integración continua, y en macOS en la Mac del desarrollador. Por eso, un problema de diseño, entrada, texto, elementos emergentes o ventanas aparece primero en OpenDevelop y se corrige en OpenAvalon. Es más uso del que reciben los ejemplos propios de un marco. No sustituye a probar su propio programa en cada destino.

## Lo que ofrece OpenAvalon {#what-openavalon-provides}

Además de ejecutar programas de WPF y Windows Forms en el escritorio, OpenAvalon ofrece:

| Característica | Qué le aporta | Estado |
|---|---|---|
| Generador de código fuente de XAML | Compila XAML a código, con rutas de enlace con tipos cuando se indica un tipo de datos | Ejecutado en Windows, macOS, Linux, iOS y Android |
| C#, Visual Basic y F# por igual | El SDK da a los tres el código de inicio. El generador de código fuente de XAML admite Visual Basic con el mismo generador, que escribe Visual Basic, y F# con una herramienta de MSBuild. La vía de F# no tiene expresiones de C# ni recarga activa | Los ejemplos de F#, y de Visual Basic con el generador y con XAML compilado (BAML), abren su ventana en macOS, Windows y Linux (x64 y ARM64). Que dibujen correctamente solo se comprobó en macOS |
| NativeAOT | XAML compilado con publicación nativa para las rutas de aplicación admitidas | Un prototipo en macOS con Apple silicon; en iOS, una aplicación se compiló por adelantado y se ejecutó en el simulador y en un iPad; previsto en otros sitios. No todas las características de WPF funcionan con recorte o AOT |
| Móvil | Heads de iOS y Android que ejecutan una aplicación compartida | Las ejecuciones fueron en el simulador de iOS y el emulador de Android, así que los teléfonos son una versión preliminar. No se probaron el ritmo de fotogramas en un dispositivo Android ni una compilación firmada para la tienda |
| Navegador | Un head de navegador: la misma vista de WPF en un lienzo WebGPU en WebAssembly, sobre .NET 11, con Mono AOT para la publicación. La entrada, el portapapeles, el tacto, el cursor del mouse y los métodos de entrada (mediante TextCore) se reenvían desde la página | Una versión preliminar. El head no tiene accesibilidad, vista web, impresión, cuadros de diálogo de archivo ni Windows Forms. Probado en Chromium y Safari en macOS y en Safari en un iPhone (primer fotograma tras unos 12 segundos con Mono AOT y Brotli). Necesita la carga de trabajo `wasm-tools` y un navegador con WebGPU y exnref de WebAssembly (Chrome 137 o posterior). No probado: Firefox, un teléfono Android real y un escritorio Linux con GPU. Un navegador no tiene fuentes del sistema, así que una aplicación para chino, japonés o coreano sirve su propia fuente |
| Contenido web | El control `WebBrowser`, con la vista web del sistema | Funciona en macOS, iOS y Android; no en Linux. No tiene `Document`, y su página queda por encima de todo lo demás que WPF dibuja en la ventana |
| WebView2 | La API de WebView2 en los espacios de nombres de Microsoft, como `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) sobre la vista web del sistema. Es un subconjunto de la API de Microsoft (37 de 127 tipos del núcleo), así que el código se compila sin cambios solo cuando usa ese subconjunto. `WebBrowser` de WPF y de Windows Forms se ejecutan sobre ella | A partir de preview.199: macOS, el simulador de iOS, el emulador de Android y Windows (x64 y ARM64), con cookies, objetos host, permisos, descargas y ventanas nuevas. En Windows, el ejemplo de WPF superó 40 de 42 comprobaciones; las dos que fallaron se refieren a descargas, que están incluidas pero no totalmente comprobadas. El control de Windows Forms no se probó en Windows. No hay backend para Linux ni para el navegador |
| Portapapeles y arrastrar y soltar | Texto, HTML, RTF, imágenes, archivos y formatos propios, intercambiados con otros programas, para WPF y Windows Forms | A partir de 12.0.0-preview.225, en Windows, macOS y Linux. El arrastre hacia y desde otros programas no funciona en teléfonos ni en el navegador. Las [notas de OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) enumeran los límites. Probado en Windows, con un programa de WPF y otro de Windows Forms: pegar una imagen desde la herramienta Recortes y soltar un archivo desde el Explorador de archivos. No se probaron los demás formatos, arrastrar fuera de un programa, macOS ni Linux |
| Impresión en WPF | CUPS en macOS y Linux, la pantalla de impresión del sistema en iOS y Android | Ejecutado en esos sistemas. Windows Forms imprime solo en Windows |
| Accesibilidad | Puentes de plataforma desde los automation peers de WPF hacia las API nativas de accesibilidad | Parcial en Windows, macOS, iOS y Android, y ausente en Linux y en el navegador. Ningún lector de pantalla la ha validado todavía. Pruebe con la tecnología de asistencia que admita |
| `WindowsFormsHost` | Hospedar Windows Forms dentro de WPF | Funciona en macOS y Linux (arm64). En Windows, el formulario hospedado se muestra; no se comprobaron la entrada, el foco ni el cambio de tamaño |

Para ver los ejemplos actuales y las configuraciones con las que se probaron, consulte el [repositorio de OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Obtener los paquetes {#get-the-packages}

[Usar los paquetes de OpenAvalon](use-openavalon.md) explica el origen de paquetes, la versión del SDK y el generador de código fuente de XAML.

## Reportar un problema {#report-a-problem}

Abra una incidencia en [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Incluya la versión del paquete, el sistema operativo y la arquitectura, y un programa pequeño que reproduzca el problema.
