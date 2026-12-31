---
title: 'Editores de propiedades para WPF y Windows Forms en Windows, macOS y Linux'
description: Establezca fuentes, colores, degradados, tamaños y márgenes en el IDE gratuito OpenDevelop sin escribir valores a mano, para ventanas de WPF y formularios de Windows Forms.
---

# Editores de propiedades para WPF y Windows Forms

El panel **Propiedades** de OpenDevelop muestra lo que puede cambiar del elemento que haya seleccionado en un diseño. A partir de la versión 6.0.0, las fuentes, los colores y la disposición tienen allí editores propios. Tienen el mismo aspecto para una ventana de WPF y para un formulario de Windows Forms.

## Qué puede hacer {#what-you-can-do}

- **Fuente:** elija la familia, el tamaño y los estilos [en un solo lugar](../manual/designers.md#font-area).
- **Color:** elija un color, o escriba sus números, [debajo de la propiedad](../manual/designers.md#brush-area). El diseño lo muestra al instante.
- **Degradado:** dé a un elemento de WPF un pincel con varios colores y muévalos en una barra.
- **Tamaño y posición:** escriba los dos números [en una sola línea](../manual/designers.md#layout-area). WPF tiene botones para la alineación en lugar de una posición.
- **Margen y relleno:** use un cuadro para cada lado, o escriba `8,4` en un cuadro para establecer los cuatro.
- **Eventos:** escriba el nombre de un controlador junto a un evento y el diseñador [escribe el método](../manual/designers.md#event-names).

Un solo **Deshacer** revierte un cambio.

## Qué pasa con su código {#what-becomes-of-your-code}

El panel no tiene un formato propio. Un cambio en una ventana de WPF es un atributo o un elemento del XAML. Un cambio en un formulario es una línea de `InitializeComponent`, como esta para un color con nombre:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Conviene saber {#good-to-know}

- Windows Forms no tiene degradados ni imágenes en este editor, porque sus colores son colores simples.
- Para WPF y Windows Forms de Microsoft, la vista de diseño solo funciona en Windows. En macOS y Linux, el proyecto necesita [OpenAvalon](../ui-framework/migrating.md).
- Probé estos editores en macOS con Apple silicon, con una versión de prueba de 6.0.0. El manual indica [qué se probó y qué no](../manual/designers.md#brush-area).

Consulte también el [diseñador de WPF](wpf-designer.md) y el [diseñador de Windows Forms](windows-forms-designer.md). Siguiente paso: [instalar OpenDevelop](../manual/installation.md).
