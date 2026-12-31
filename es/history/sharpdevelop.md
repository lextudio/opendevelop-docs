# SharpDevelop, de 2000 a 2019

## Un editor para una versión preliminar de .NET {#an-editor-for-a-preview-of-net}

Mike Krüger inició SharpDevelop, escrito también #develop, el 11 de septiembre de 2000, mientras probaba la primera versión preliminar pública de .NET Framework 1.0. No había ningún IDE para ella que la gente pudiera conseguir, así que Mike escribió un editor que podía ejecutar el compilador. Las primeras versiones ya tenían resaltado de sintaxis, plantillas de código, un explorador de proyectos y un menú de herramientas configurable ([Christoph Wille, "Happy Anniversary"][anniversary], [registro de cambios][changes]).

Mike escribió más tarde que el proyecto retrasó varios años su título universitario. Aproximadamente medio año después del comienzo, Christoph Wille se ofreció a patrocinarlo y se convirtió en el líder del equipo ([Mike Krüger, 2008][kruger]). El primer analizador de C# fue una contribución de Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volumen 1, capítulo 16; en chino).

Se sumaron más personas, y el proyecto se gestionó con AlphaSierraPapa, una empresa de Leoben (Austria). El equipo describió cómo se construyó el programa en un libro, *Dissecting a C# Application: Inside SharpDevelop*, de Christian Holm, Mike Krüger y Bernhard Spuida (2003).

Visual Studio .NET salió en febrero de 2002. Sus ediciones completas eran caras, y no todo el mundo podía comprar la edición académica, así que había sitio para un IDE gratuito. SharpDevelop se apoyaba en otras herramientas de código abierto de la época, como NAnt, NUnit y NCover, y siguió siendo popular para el desarrollo guiado por pruebas después de que Visual Studio ya estuviera a la venta (*.NET 传奇*, volumen 1, capítulo 16).

Mike dejó el proyecto en 2005, cuando el trabajo de la versión 1.1 a la 2.0 estaba casi terminado. Daniel Grunwald, que se incorporó al desarrollo por esa época ([Mike Krüger, 2008][kruger]), pasó más tarde a ser el responsable técnico.

## MonoDevelop, una línea aparte {#monodevelop-a-separate-line}

A finales de 2003, Pedro Abelleira empezó a trasladar el editor y el motor de finalización a Gtk#, para que pudieran ejecutarse en Linux. Aquello se convirtió en MonoDevelop, que después mantuvo Todd Berman ([Miguel de Icaza, 2008][monodevelop]). Los dos IDE se desarrollaron por separado; Mike Krüger se incorporó a MonoDevelop en abril de 2007 ([Mike Krüger, 2008][kruger]).

A partir de 2008, MonoDevelop fue también el IDE que venía con Unity. Más tarde, Xamarin publicó Xamarin Studio, que combinaba el núcleo de MonoDevelop con sus propios complementos de código cerrado y era compatible con Windows y OS X, pero no con Linux (*.NET 传奇*, volumen 1, capítulo 16). Después de que Microsoft comprara Xamarin, Xamarin Studio pasó a ser Visual Studio para Mac ([Wikipedia][mdwiki]). En Unity 2018.1, el instalador de Mac incluía Visual Studio para Mac en lugar de MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio para Mac se retiró el 31 de agosto de 2024 (la nota que aparece al principio de la misma página).

El desarrollo en el repositorio de MonoDevelop de Microsoft en GitHub terminó con el commit del 29 de enero de 2020 ([Lex Li, 2020][mdend]). En 2021 solo siguieron unos pocos commits de mantenimiento, y el repositorio está archivado. El proyecto comunitario [dotdevelop][dotdevelop] continúa MonoDevelop a partir de ese último commit de desarrollo, con una interfaz de usuario GTK. Su hoja de ruta de 2023 preveía pasar de GTK 2 a GTK 3; esa incidencia seguía abierta en diciembre de 2026 ([dotdevelop #109][gtk3]).

Así que hoy hay dos líneas separadas: dotdevelop continúa MonoDevelop y [OpenDevelop](opendevelop.md) continúa SharpDevelop. Su historia inicial es común, pero cada una se ha desarrollado por su cuenta durante muchos años.

## Versiones {#releases}

El historial de git comienza en enero de 2005, cuando el código estaba en Subversion.

| Versión | Fecha | Cambios principales |
|---|---|---|
| 2.0 | Julio de 2006 | Cobertura de código, compatibilidad con Boo, plantillas de ASP.NET |
| 2.1 | Marzo de 2007 | Varias plataformas de destino, FxCop, WiX, kit de herramientas de recursos |
| 2.2 | Junio de 2007 | Mejores plantillas, SharpDevelop Reports 2.2 |
| 3.0 | Febrero de 2009 | Finalización de C# 3.0, F# e IronPython, un depurador reescrito, compilaciones en paralelo |
| 3.1 | Septiembre de 2009 | Un generador de perfiles; un diseñador de Windows Forms para IronPython |
| 3.2 | Mayo de 2010 | Compatibilidad con IronRuby |
| 4.0 | Enero de 2011 | Un nuevo entorno de trabajo y editor de texto, ambos en WPF; compatibilidad con .NET 4.0; un complemento de Git |
| 4.1 | Septiembre de 2011 | NuGet, plantillas T4, visualizadores del depurador |
| 4.2 | Mayo de 2012 | Compatibilidad con .NET 4.5, ASP.NET MVC 3, análisis de calidad del código |
| 4.3 | Marzo de 2013 | Bibliotecas portables, migraciones de Entity Framework |
| 4.4 | Diciembre de 2013 | Compatibilidad con .NET 4.5.1 |
| 5.0 | Octubre de 2014 | Un nuevo motor de C# basado en NRefactory 5; solo C# |
| 5.1 | Abril de 2016 | Compatibilidad con TypeScript, mejoras en el diseñador de WPF |

El [registro de cambios][changes] enumera todas las versiones.

Los commits por año en el historial de git muestran lo activo que fue el proyecto:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Lo que salió de él {#what-came-out-of-it}

Varias partes de SharpDevelop se usan mucho más allá de él:

- **AvalonEdit**, el editor de texto de WPF escrito por el equipo de SharpDevelop ([repositorio][avalonedit]), se agregó a SharpDevelop en noviembre de 2008.
- **ILSpy**, el descompilador de .NET, lo inició el equipo en febrero de 2011, poco después del anuncio de que .NET Reflector dejaría de ser gratuito ([Jeroen Wiert Pluimers, 2011][reflector]). Su motor de descompilación entró en SharpDevelop en abril de 2011. Visual Studio 2017 15.6 usaba ILSpy para mostrar el código descompilado al ir a una definición sin código fuente ([notas de la versión][vs156]). ILSpy 11.0, el 12 de agosto de 2026, sustituyó su interfaz de usuario de WPF por una en Avalonia, que también se ejecuta en Linux y macOS ([notas de la versión][ilspy11]).
- **NRefactory** analizaba código de C# en SharpDevelop y en MonoDevelop; desarrolladores de ambos proyectos trabajaban en él (*.NET 传奇*, volumen 1, capítulo 16).

No todo lo que hay en el entorno de trabajo lo hizo el equipo. **AvalonDock**, la biblioteca de acoplamiento del entorno de trabajo de WPF, la creó Adolfo Marinucci, y SharpDevelop conservaba una copia bajo su licencia ([licencia][avalondock-license]).

## La licencia {#the-license}

SharpDevelop estuvo primero bajo la GPL. Cambió a la LGPL el 18 de diciembre de 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) y a la licencia MIT el 25 de enero de 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop también está bajo la licencia MIT.

## El fin del desarrollo {#the-end-of-development}

La versión 5.1, en abril de 2016, fue la última. En septiembre de 2017, Daniel Grunwald [confirmó][end] que el proyecto ya no se desarrollaba. La compatibilidad con C# 7 y .NET Core habría requerido al menos dos años de trabajo de una persona, demasiado para un proyecto de aficionados. El código fuente se etiquetó como `v5.1-archival` en octubre de 2019, y el [repositorio][repo] se archivó el 16 de octubre de 2020.

La licencia MIT permite que cualquiera cambie y publique el código, pero no aporta personas con tiempo para mantenerlo. Las partes que tenían sus propios usuarios y responsables, como ILSpy y AvalonEdit, siguieron adelante; el IDE en su conjunto se detuvo.

## El equipo {#the-team}

El README de la versión final nombra a:

- Mike Krüger, fundador
- Daniel Grunwald, responsable técnico
- Matt Ward
- Siegfried Pammer
- David Srbecky, depurador
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, dirección del proyecto
- Bernhard Spuida

Muchas más personas contribuyeron; el [repositorio][repo] tiene el registro completo. OpenDevelop conserva su historia en git, y su licencia mantiene el aviso "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
