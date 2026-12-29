---
title: 'SharpDevelop para el .NET actual: qué cambió en OpenDevelop'
description: OpenDevelop continúa SharpDevelop en el .NET actual, en Windows, macOS y Ubuntu. Vea qué se mantiene, qué se sustituyó y qué conviene saber antes de cambiar.
---

# Si viene de SharpDevelop

OpenDevelop es una bifurcación de SharpDevelop, creada en julio de 2026 con toda la historia del código. El propio SharpDevelop ya no se
desarrolla. Los números de versión continúan: la primera versión de OpenDevelop fue la 5.2, después de SharpDevelop 5.1.

## Qué se mantiene {#what-stayed}

El entorno de trabajo con sus paneles, el editor AvalonEdit, los diseñadores de WPF y Windows Forms, y un programa que crece con
complementos. Sigue siendo gratuito y de código abierto.

## Qué ha cambiado {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Sistemas | Windows | Windows, macOS y Ubuntu; en [otras distribuciones de Linux](../manual/installation.md#supported-systems), el mejor soporte posible, sin garantía |
| Sus proyectos | .NET Framework | Proyectos de estilo SDK para el .NET actual |
| C# y Visual Basic | NRefactory | Roslyn |
| Depurador | Uno propio, para .NET Framework | SharpDbg, para .NET |
| Diseñadores | Dentro del IDE | En procesos propios, de modo que un fallo no detiene el IDE |
| API de complementos | El árbol de complementos | [OpenDevelop.Extensibility](../../extensibility/README.md); el árbol de complementos está en desuso |

## Antes de cambiar {#before-you-switch}

- Pase primero los proyectos de SharpDevelop al estilo SDK y al .NET actual. OpenDevelop solo admite
  [proyectos de estilo SDK](../manual/projects.md#sdk-style) y no depura programas de .NET Framework.
- Un complemento para SharpDevelop necesita cambios. Consulte [Pasar de la API del árbol de complementos](../../extensibility/from-addin-tree.md).

La [historia](../../history/README.md) lo cuenta todo. Siguiente: [instalar OpenDevelop](../manual/installation.md).
