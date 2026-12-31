---
title: 'Herramientas de OpenDevelop: aplicaciones independientes basadas en el IDE'
description: OpenWharf, OpenDecompile y OpenProbe son aplicaciones de un solo propósito que ejecutan una extensión de OpenDevelop sin el IDE. Esta página dice qué es cada una y en qué estado está.
---

# Herramientas independientes {#standalone-tools}

OpenWharf, OpenDecompile y OpenProbe son pequeñas aplicaciones para una tarea cada una. Cada una es un complemento de OpenDevelop que también se carga en el IDE, iniciado por sí solo, con su propio nombre e icono y solo las ventanas que necesita. No necesita el IDE, y las aplicaciones no comparten la configuración con él.

| Aplicación | Qué hace |
|---|---|
| [OpenWharf](openwharf.md) | Administrar contenedores, imágenes, volúmenes y redes, y editar archivos Dockerfile y Compose |
| [OpenDecompile](opendecompile.md) | Abrir ensamblados de .NET y leerlos como C#, como en ILSpy |
| [OpenProbe](openprobe.md) | Generar perfiles de un programa de .NET, tomar instantáneas del montón y volcados de memoria, y abrir capturas |

## Estado de estas aplicaciones {#state-of-these-apps}

Estas aplicaciones son nuevas y solo las he ejecutado localmente:

- Se compilaron y probaron solo en macOS con Apple silicon. No se probaron Windows ni Linux.
- Ninguna versión publicada las compila todavía, y no hay nada que descargar. Esta página lo dirá cuando eso cambie.
- Una compilación ocupa unos 180 a 200 MB descomprimida, porque cada aplicación lleva su propio runtime de .NET. Comprimida, unos 50 MB.

Las mismas funciones están en OpenDevelop 6.0, como complementos. Las páginas [Resaltado y finalización de Dockerfile](../manual/dockerfile.md), [Usar OpenDevelop en lugar de ILSpy](../manual/ilspy.md) y [Complementos adicionales](../manual/extra-addins.md) las describen allí.

## Cómo están hechas {#how-they-are-made}

Una aplicación de este tipo es la ventana de OpenDevelop y el cargador de complementos con un archivo de producto, que nombra la aplicación, su icono y las partes del IDE que muestra. Las funciones proceden de la extensión, la misma que carga el IDE. El diseño está en [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md), y es experimental. El cuadro Acerca de de cada aplicación nombra a OpenDevelop como su host.
