---
title: Galería de OpenAvalon
description: Aplicaciones reales creadas con OpenAvalon, la distribución de código abierto de WPF y Windows Forms, como un IDE y un diseñador de flujos de trabajo.
---

# Galería de OpenAvalon

Estas aplicaciones usan OpenAvalon. Ambas empezaron como programas de WPF para Windows, y ambas son de código abierto, así que puede leer cómo lo hicieron.

| Aplicación | Qué es | Antes | Con OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Un IDE para C# y .NET | SharpDevelop, para Windows | Windows, macOS y Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Un diseñador de flujos de trabajo | .NET Framework 4.5.2, para Windows | .NET 10, para Linux, macOS y Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/es-mx/) es el IDE que continúa SharpDevelop, desarrollado por LeXtudio. SharpDevelop solo se ejecutaba en Windows. Con OpenAvalon, el mismo tipo de interfaz de WPF se ejecuta en Windows, macOS y Linux: acoplamiento, editor de código, diseñadores, depurador, terminal y muchas ventanas de herramientas.

![OpenDevelop con su diseñador de WPF](../../manual/images/designer.png)

Es además la mayor prueba de OpenAvalon: [sus propias pruebas inician el IDE real y lo manejan](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Características](../features/README.md) · [Código fuente](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer), de Andrei Oros, muestra cómo incorporar un diseñador de Windows Workflow Foundation en su propia aplicación. El original de 2014 necesita .NET Framework y Windows. En diciembre de 2026, su autor lo trasladó a .NET 10 y OpenAvalon, con [CoreWF](https://github.com/UiPath/CoreWF) como runtime de flujos de trabajo.

![Rehosted Workflow Designer, detenido en un punto de interrupción en un diagrama de flujo](/openavalon/showcase/rehosted-workflow-designer.png)

*Imagen: Andrei Oros, del repositorio del proyecto, [licencia MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Más que antes:** la versión nueva puede depurar un flujo de trabajo, con puntos de interrupción, ejecución paso a paso y una pila de llamadas. La original no podía.
- **El código abierto ayuda:** el diseñador de flujos de trabajo de Microsoft nunca se trasladó. Este se basa en el diseñador de los [complementos de OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Dónde se ejecuta:** Linux, macOS y Windows, según indica su autor en la descripción del proyecto.

[Código fuente](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Qué cambió respecto a la versión para Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Muestre su aplicación {#show-your-application}

¿Usa OpenAvalon, o está trasladando un programa a él? Son bienvenidas las pull requests que agreguen más aplicaciones a esta página, también de trabajos que aún no estén terminados.

Edite [esta página](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) en el [repositorio de la documentación](https://github.com/lextudio/opendevelop-docs) e indique:

- qué es la aplicación, con un vínculo a ella
- en qué se ejecutaba antes, y en qué sistemas la ha probado con OpenAvalon
- qué no funciona todavía, si sabe de algo

Puede agregar una imagen que podamos mostrar, en `public/openavalon/showcase/`. El inglés es suficiente; nosotros traducimos el texto al chino.

Si prefiere no hacer una pull request, [abra una incidencia](https://github.com/lextudio/openavalon/issues) con la misma información.

Para trasladar un programa de WPF propio, empiece por [Migrar un programa de WPF o Windows Forms](../ui-framework/migrating.md).
