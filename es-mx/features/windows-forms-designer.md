---
title: 'Diseñador de Windows Forms para Windows, macOS y Linux'
description: Un diseñador visual de Windows Forms, gratuito y de código abierto, que también se ejecuta en macOS y Linux. Arrastre controles a un formulario y conserve el código en el archivo Designer.cs.
---

# Diseñador de Windows Forms para Windows, macOS y Linux

OpenDevelop tiene un diseñador visual para Windows Forms. Lee y escribe el archivo `.Designer.cs` del formulario, así que no tiene un formato propio.

![Un formulario en el diseñador con un botón nuevo seleccionado y sus propiedades](../../manual/images/designer-properties.png)

## Qué puede hacer {#what-you-can-do}

- Arrastrar controles desde el panel **Cuadro de herramientas** a un formulario.
- Cambiarlos en el panel **Propiedades**; cada cambio se convierte en una línea de código en `InitializeComponent`.
- Agregar controladores de eventos desde la lista de eventos.
- Establecer la fuente, su tamaño y sus estilos en un solo lugar.
- Elegir una imagen de los recursos del proyecto. El formulario la muestra sin compilar.
- Mover y pegar controles entre contenedores y formularios.
- Establecer el texto que un `ToolTip` o un `ErrorProvider` da a un control.

[Diseñadores visuales](../manual/designers.md#windows-forms), en el manual, tiene los pasos e indica qué se probó en cada sistema.

## En macOS y Linux {#on-macos-and-linux}

Windows Forms de Microsoft solo se ejecuta en Windows. En macOS y Linux, el diseñador necesita un proyecto que use OpenAvalon, un marco de código abierto que ejecuta Windows Forms allí. Para muchos programas basta una línea en el archivo de proyecto. Consulte [Migrar un programa de Windows Forms](../ui-framework/migrating.md#windows-forms), que también enumera lo que requiere más trabajo.

![El formulario del programa de ejemplo en la vista de diseño en macOS](../../ui-framework/images/winforms-after.png)

## Conviene saber {#good-to-know}

Un cambio toca solo sus propias instrucciones, en el orden en que las escribe Visual Studio. Haga un commit de su trabajo antes de probarlo en un formulario existente.

Siguiente paso: [instalar OpenDevelop](../manual/installation.md).
