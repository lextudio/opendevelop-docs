---
title: 'Diseñador de WPF para Windows, macOS y Linux'
description: Un diseñador visual de WPF, gratuito y de código abierto, que también se ejecuta en macOS y Linux. Arrastre controles, establezca propiedades y eventos, y mantenga el XAML limpio.
---

# Diseñador de WPF para Windows, macOS y Linux

OpenDevelop tiene un diseñador visual para ventanas de WPF. La imagen y el XAML están uno junto al otro, y un cambio en el diseñador es un cambio en el archivo XAML.

![Una ventana de WPF en el diseñador, con el panel Cuadro de herramientas al lado](../../manual/images/designer-tools.png)

## Qué puede hacer {#what-you-can-do}

- Arrastrar controles desde el panel **Cuadro de herramientas** a la ventana.
- Escribir XAML y ver cómo el diseño [lo sigue mientras escribe](../manual/designers.md#live-design).
- Seleccionar un elemento en la imagen o en el **Esquema** y cambiarlo en el panel **Propiedades**.
- Agregar un controlador de eventos: el diseñador escribe el atributo en el XAML y el método vacío en el código. Funciona en C#, Visual Basic y F#.
- Ver un cambio en un programa en ejecución con la Recarga activa de XAML (XAML Hot Reload).

[Diseñadores visuales](../manual/designers.md), en el manual, tiene los pasos.

## Qué proyectos funcionan en cada sistema {#which-projects-work-where}

| Su proyecto usa | Windows | macOS y Linux |
|---|---|---|
| WPF de Microsoft | Dibujado por el propio WPF de Microsoft | No se dibuja: WPF de Microsoft solo se ejecuta en Windows |
| [OpenAvalon](../ui-framework/README.md) | Sí | Sí |

OpenAvalon es un marco de código abierto que ejecuta programas de WPF en los tres sistemas. Para muchos programas, el cambio es la primera línea del archivo de proyecto, y los archivos XAML y C# siguen igual. [Migrar un programa de WPF](../ui-framework/migrating.md) lo muestra con un ejemplo y enumera lo que requiere más trabajo.

![La misma ventana en la vista de diseño en macOS después del cambio](../../ui-framework/images/wpf-after.png)

## Preguntas {#questions}

### ¿Es gratuito el diseñador? {#is-the-designer-free}

Sí. OpenDevelop tiene la licencia MIT, también para uso comercial.

### ¿Puedo diseñar una ventana de WPF en una Mac? {#can-i-design-a-wpf-window-on-a-mac}

Sí, si el proyecto usa OpenAvalon. [Su primer programa de OpenAvalon](../ui-framework/first-program.md) empieza desde cero.

Siguiente paso: [instalar OpenDevelop](../manual/installation.md).
