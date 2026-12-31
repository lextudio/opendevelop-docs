# OpenDevelop, desde 2026

## El reinicio {#the-restart}

LeXtudio bifurcó SharpDevelop el 3 de julio de 2026. El primer commit, hecho por Lex Li ese mismo día, pasó los primeros proyectos a .NET 11 y empezó a eliminar Windows Forms. La bifurcación conserva todo el historial de git, así que el trabajo del equipo de SharpDevelop sigue siendo visible en ella.

Los números de versión también continúan: la primera versión de OpenDevelop fue la 5.2, después de SharpDevelop 5.1.

OpenDevelop continúa SharpDevelop, no MonoDevelop. La línea de MonoDevelop sigue por separado en dotdevelop; consulte [MonoDevelop, una línea aparte](sharpdevelop.md#monodevelop-a-separate-line).

Las dificultades para mantener viva esa línea empezaron antes del reinicio de 2026. Microsoft puso fin al desarrollo de su repositorio público de MonoDevelop en enero de 2020, y la comunidad lo continuó como dotdevelop. Más tarde, Microsoft anunció en 2023 la retirada de Visual Studio para Mac; el soporte terminó en 2024 ([anuncio de Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Fueron sucesos independientes, pero dejaron a los desarrolladores que dependían de esa familia de herramientas con un camino cada vez más estrecho. Lex Li trabajó en dotdevelop antes de volver al código de SharpDevelop. Su [modernización a GTK][gtk3] quedó sin terminar, y la dependencia de Mono también dificultaba actualizar MSBuild. El depurador era otra limitación: Microsoft restringía su licencia de vsdbg a productos concretos, así que en 2019 conectó el netcoredbg de código abierto de Samsung a MonoDevelop ([su relato](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [explicación de la licencia](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop y Project Roma {#unodevelop-and-project-roma}

Dos experimentos anteriores de LeXtudio usaban [Uno Platform](https://platform.uno) en lugar de WPF. Cuando empezaron, no existía un WPF de código abierto para macOS y Linux:

- [Project Roma][roma] era un explorador de ensamblados y descompilador construido sobre ILSpy y Uno Platform, para Windows y macOS. Se archivó el 13 de agosto de 2026 y está marcado como sustituido por OpenDevelop. Su icono es ahora el de [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] fue un traslado de SharpDevelop a Uno Platform, iniciado en julio de 2026. También usaba código con licencia MIT de MonoDevelop (T4 y las extensiones de NuGet) y de XAML Studio. Se archivó el 30 de agosto de 2026.

Wiesław Šoltés anunció LibreWPF el 4 de julio de 2026 ([anuncio][librewpf-announce]). Con él, la interfaz de usuario de WPF de SharpDevelop podía mantenerse, así que OpenDevelop pasó SharpDevelop a LibreWPF, y durante unas semanas los dos proyectos avanzaron en paralelo. El [registro de sincronización][unosync] de UnoDevelop tiene la regla "Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop". Así llegaron a OpenDevelop los servicios que buscan y ejecutan pruebas unitarias con Microsoft.Testing.Platform, y otros servicios sin interfaz de usuario se compartieron del mismo modo. Ese trabajo permaneció en OpenDevelop cuando UnoDevelop terminó.

## Hacerse multiplataforma {#becoming-cross-platform}

SharpDevelop era un programa de Windows, porque WPF solo se ejecuta allí. OpenDevelop se ejecuta en macOS y Linux con [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) y [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), que llevan WPF y Windows Forms a esos sistemas; consulte [Marco de interfaz de usuario](../ui-framework/README.md).

LibreWPF y LibreWinForms son proyectos de Wiesław Šoltés. LibreWPF conserva la parte administrada de WPF, como el diseño, los controles, el enlace de datos y XAML, y sustituye la representación exclusiva de Windows por [ProGPU][progpu], que dibuja con WebGPU ([README de LibreWPF][librewpf-arch]). Las primeras versiones tenían muchos fallos con los que un IDE se topa enseguida. En julio de 2026, Lex Li informó, entre otros, de submenús que no se abrían en macOS ([#1][lw1]), iconos ausentes ([#12][lw12]), ventanas acopladas ([#26][lw26]) y el foco de las ventanas ([#43][lw43]). LeXtudio corrigió estos fallos en su propia rama y propuso correcciones al proyecto original; Wiesław Šoltés fusionó, por ejemplo, una corrección del escalado de líneas en ProGPU el 12 de agosto de 2026 ([#86][pg86]) y la reserva de fuentes para chino, japonés y coreano en macOS en LibreWPF el 11 de octubre de 2026 ([#262][lw262]). En agosto de 2026, Lex Li inició [OpenAvalon][openavalon] en LeXtudio. Coordina el código fuente de LibreWPF, LibreWinForms y ProGPU y publica un conjunto de paquetes OpenAvalon con versiones alineadas que usa OpenDevelop. Los cambios de la rama de OpenAvalon no forman parte del LibreWPF original.

Otras partes se sustituyeron por las herramientas que usa hoy el mundo .NET:

- Roslyn en lugar de NRefactory, para comprender C# y Visual Basic;
- Microsoft.Testing.Platform en lugar de los antiguos ejecutores de pruebas;
- SharpDbg, a través del Debug Adapter Protocol, en lugar del antiguo depurador;
- diseñadores que se ejecutan en sus propios procesos, de modo que un fallo en uno no detiene el IDE.

MonoDevelop también había pasado de NRefactory a Roslyn después de que Microsoft publicara Roslyn como código abierto (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, capítulo 16; en chino).

[SharpDbg][sharpdbg] es un depurador de .NET de código abierto para Windows, macOS y Linux, de Matt Parker, escrito íntegramente en C#. Se inició en diciembre de 2025 para su propio IDE, SharpIDE, y muestra las variables con `DebuggerDisplay` y `DebuggerTypeProxy`. OpenDevelop usa la [bifurcación](https://github.com/lextudio/sharpdbg) de LeXtudio, con cambios propios. El primer cambio de LeXtudio, que inicia el programa que se va a depurar, se fusionó en SharpDbg el 25 de enero de 2026 ([#6][sd6]); Matt Parker implementó él mismo varios cambios posteriores en la rama principal ([un ejemplo][sd65]).

SharpIDE y el SharpDbg original siguen siendo proyectos independientes. La bifurcación de SharpDbg de LeXtudio agregó funciones para OpenDevelop, como la depuración en móviles y la depuración mixta administrada y nativa. Sus responsables eligen sus propias prioridades; el [repositorio original](https://github.com/MattParkerDev/sharpdbg) y la [bifurcación](https://github.com/lextudio/sharpdbg) mantienen historiales separados.

El descompilador es el motor de ILSpy, obra del equipo de ILSpy, que empezó como parte del equipo de SharpDevelop.

Algunas partes proceden de MonoDevelop, el proyecto que en su día había partido de SharpDevelop. El README nombra MonoDevelop y Visual Studio para Mac entre los proyectos sobre los que se construye OpenDevelop ([README][readme]), y los [avisos de terceros][notices] nombran cada paquete con su licencia. La API del editor de Visual Studio, que Xamarin también había llevado a Visual Studio para Mac (*.NET 传奇*, volumen 1, capítulo 16), se compila a partir del código fuente de Microsoft con licencia MIT; una [nota técnica][editor-gap] enumera lo que aún falta. Las ventanas acoplables usan [AvalonDock][avalondock], creado por Adolfo Marinucci, en una bifurcación que se mantiene por separado.

## Una plataforma abierta más amplia {#a-broader-open-platform}

Conservar el entorno de trabajo de WPF fue solo el principio. OpenAvalon publica ahora un `OpenAvalon.Sdk` y los paquetes en versión preliminar correspondientes, y agrega un generador de código fuente de XAML opcional. Entre sus ejemplos hay una aplicación Native AOT para macOS ARM64. El proyecto documenta tanto los resultados como las características que quedan fuera de ese subconjunto de AOT ([README de OpenAvalon][openavalon]).

OpenDevelop reutiliza trabajo de MonoDevelop, como los componentes de T4, y se basa en proyectos abiertos de Microsoft: Roslyn, la API del editor de Visual Studio y el [sistema de proyectos de .NET con adaptaciones de CPS](https://github.com/lextudio/cps-shims). Conecta depuradores mediante el Debug Adapter Protocol. Su [servidor de lenguaje HTML](../manual/html-intellisense.md) opcional procede de la familia de VS Code y se instala por separado. Son proyectos distintos, con sus propios autores, versiones y licencias, y esto no significa que todo Visual Studio sea de código abierto. Junto con el entorno de trabajo de SharpDevelop, dieron al proyecto una base mucho más amplia que el mero traslado del antiguo IDE ([avisos de terceros][notices]; [trabajo de la API del editor][editor-gap]).

El trabajo ha ido más allá del escritorio. Según la documentación de diciembre de 2026, OpenDevelop tiene una [versión preliminar para el navegador Chromium](../features/mobile-and-web.md), mientras que las compilaciones del IDE para iPad y tabletas Android están en desarrollo. Eso es distinto de usar el IDE de escritorio para compilar y depurar aplicaciones *para* iOS y Android ([desarrollo móvil](../features/mobile.md)). El desarrollo también ha traído la Recarga activa de C# y XAML y la [depuración mixta administrada y nativa](../manual/debugging.md#native-code); esta última está documentada para Windows x64 y desactiva la Recarga activa en ese modo. La Recarga activa depende del destino y de la configuración; la versión preliminar del navegador no la admite. Las vías de tableta y navegador tienen sus propios límites de publicación y de pruebas, que se recogen en las páginas enlazadas.

Lex Li también dirige la evolución de OpenAvalon, manteniendo la bifurcación de LibreWPF y coordinando las versiones junto con OpenDevelop. Esto permite cambiar a la vez el IDE y los cimientos de su interfaz de usuario. Para Lex, es una decisión de apertura: los desarrolladores deben poder inspeccionar, adaptar y mantener las capas de las que dependen sus herramientas. En su opinión, eso da al ecosistema de OpenDevelop más libertad y flexibilidad que depender del ecosistema comercial de Avalonia. El propio Avalonia tiene licencia MIT, mientras que su ecosistema incluye herramientas comerciales; cada producto tiene su propia licencia. La respuesta de OpenDevelop es reunir un IDE, un depurador y unos cimientos de interfaz de usuario abiertos, asumiendo a la vez la responsabilidad de seguir manteniéndolos.

La combinación cubre una carencia antigua del ecosistema .NET. Antes de OpenDevelop ya existían componentes de código abierto: [netcoredbg](https://github.com/Samsung/netcoredbg), de Samsung, ofrecía un depurador de .NET, y proyectos como MonoDevelop y dotdevelop mantuvieron la línea del IDE. Pero crear y mantener un IDE de .NET completo, moderno y multiplataforma, con un depurador y unos cimientos de interfaz de usuario inspeccionables, seguía siendo difícil, y el depurador de Microsoft es, como se ha dicho antes, solo para productos concretos. SharpDbg y OpenDevelop se apoyan en ese trabajo anterior y ayudan juntos a cubrir la carencia: uno aporta un depurador que puede evolucionar de forma independiente, y el otro lo lleva a un IDE junto con el editor, el sistema de proyectos y los diseñadores.

El ritmo de netcoredbg también empezó a preocupar. Según la valoración de Lex Li, su desarrollo se había ralentizado; cuando se comprobaron los historiales de las ramas predeterminadas a finales de 2026, el último commit de netcoredbg que figuraba era del 19 de junio, mientras que el de SharpDbg era del 15 de diciembre ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Esas fechas describen los commits públicos en ese momento, no las razones de la diferencia ni una declaración de que alguno de los proyectos haya terminado. La bifurcación de SharpDbg de LeXtudio continuó por separado para dar soporte a OpenDevelop.

Esa apertura responde a una necesidad práctica. Un equipo que depende de un IDE necesita algo más que una forma de ejecutarlo: cuando cambia una plataforma o un defecto bloquea su trabajo, necesita un camino para entender el problema y mantener la herramienta utilizable. Con OpenDevelop y sus cimientos abiertos, los desarrolladores pueden inspeccionar el código, proponer una corrección o mantener sus propios cambios según las licencias aplicables. El trabajo sigue necesitando personas y pruebas, y un responsable del proyecto original no está obligado a aceptar todas las contribuciones. Pero la capacidad de actuar es parte del valor de la herramienta, no una característica adicional.

Visual Studio, Rider y C# Dev Kit tienen sus propias condiciones de producto; C# Dev Kit es independiente del código fuente abierto de VS Code y de la extensión de C# de Microsoft ([preguntas frecuentes de C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop existe porque un IDE de .NET que se pueda mantener abiertamente, respaldado por un depurador y unos cimientos de interfaz de usuario abiertos, sigue siendo necesario en el desarrollo de escritorio, móvil y web.

## Versiones {#releases}

| Versión | Fecha | Cambios principales |
|---|---|---|
| 5.2 | 13 de agosto de 2026 | macOS y Linux, Roslyn, la nueva plataforma de pruebas, integración de ILSpy |
| 5.3 | 21 de agosto de 2026 | HTML, CSS, JavaScript y TypeScript; diseñadores en sus propios procesos; la API del editor de Visual Studio |
| 5.4 | 28 de agosto de 2026 | Un SDK para complementos; diseñadores para MewUI y GTK 4 |
| 5.5 | 2 de septiembre de 2026 | Compilaciones experimentales para Windows |
| 5.6 | 17 de octubre de 2026 | Mejoras en el diseñador, un analizador de XAML mejor para WPF |
| 5.7 | 30 de octubre de 2026 | Un terminal integrado; paquetes de Linux para x64 y ARM64 |
| 5.8 | 12 de noviembre de 2026 | Perfiles de inicio, depuración de aplicaciones para Android e iOS, Administrador de dispositivos, una nueva ventana de NuGet |
| 5.9 | 15 de noviembre de 2026 | Se ejecuta en .NET 11; actualizaciones posteriores agregaron Razor, `.editorconfig` y las fuentes OpenMono |
| 6.0 | Diciembre de 2026 | Una nueva [API de extensiones](../extensibility/README.md); la API de complementos heredada de SharpDevelop queda obsoleta |

La [página de versiones](https://github.com/lextudio/OpenDevelop/releases) tiene las notas de cada versión.

La versión 6.0 cambió la forma en que OpenDevelop usa ILSpy: un ensamblado se abre como un proyecto de solo lectura en el panel **Proyectos**, y puede establecer puntos de interrupción en el código descompilado ([notas de la versión][rc10] de una versión candidata). Esas notas también enumeran sus límites. Necesita el runtime de .NET 11, y un proyecto de .NET 10 necesita un SDK de .NET 10 elegido en las opciones. En Linux "there can be many issues". Un proyecto guardado a partir de un ensamblado .NET Standard descompilado puede necesitar cambios manuales antes de compilar. El panel **Proyectos** enumera los espacios de nombres, tipos y miembros del ensamblado ([Leer un ensamblado sin su código fuente](../manual/assemblies.md)). El README dice que OpenDevelop "is not yet a complete replacement for Visual Studio or Rider" ([README][readme]).

## Personas y herramientas {#people-and-tools}

Lex Li inició OpenDevelop en LeXtudio, pero la mayor parte de aquello sobre lo que se ejecuta es obra de otros: el equipo de SharpDevelop, los desarrolladores de MonoDevelop y Visual Studio para Mac, el equipo de ILSpy, Wiesław Šoltés por LibreWPF, LibreWinForms y ProGPU, Matt Parker por SharpDbg y el equipo de Roslyn. Cada proyecto conserva su propia licencia y sus propios responsables.

El trabajo usa herramientas de programación con IA. Anthropic apoya el desarrollo a través del programa Claude for Open Source ([README][readme]), y algunos commits nombran a Claude como coautor, como una corrección de ProGPU que hizo que las pestañas giradas de ocultación automática de AvalonDock respondieran a los clics ([commit][pg-claude]). Una línea así muestra que una herramienta ayudó; no muestra quién escribió cada línea. Las herramientas permiten leer más rápido código desconocido y probar cambios; las personas deciden el rumbo, y revisan y prueban el resultado.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
