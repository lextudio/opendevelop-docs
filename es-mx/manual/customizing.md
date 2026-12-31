# Menús y barras de herramientas

Puede mostrar y ocultar las barras de herramientas, crear las suyas y cambiar lo que hay en los menús, en las barras de herramientas y en los menús contextuales. Es una novedad de OpenDevelop 6.0.1. Es para la versión de escritorio; las versiones web, de Android y de iPad no lo tienen.

## Abrir la ventana Personalizar {#open}

Hay tres formas:

- Elija **Herramientas > Personalizar...**.
- Haga clic con el botón derecho en una barra de herramientas o en la fila de menús y elija **Personalizar...**.
- Haga clic en la flecha del final de una barra de herramientas de la ventana principal, elija **Agregar o quitar botones** y después **Personalizar...**.

Con el teclado, presione Alt para ir a la barra de menús y después Shift+F10 o la tecla de menú contextual. Se abre la lista de las barras de herramientas.

Cada cambio se aplica de inmediato, así que no hay **Cancelar**. Cierre la ventana con **Cerrar**.

## Mostrar, ocultar y agregar barras de herramientas {#toolbars}

La pestaña **Barras de herramientas** enumera las barras de herramientas. La casilla de cada barra la muestra o la oculta.

- **Nueva...** crea una barra de herramientas propia.
- **Renombrar...** y **Eliminar** son para sus propias barras de herramientas.
- **Restablecer** recupera una barra de herramientas del IDE que haya cambiado. Pregunta antes.

Las barras de herramientas de los paneles no están en esta lista y no puede cambiarlas.

## Cambiar menús y barras de herramientas {#commands}

En la pestaña **Comandos**, elija qué cambiar: **Barra de menús**, con la barra de menús o uno de sus submenús, **Barra de herramientas**, con una barra de herramientas, o **Menú contextual**, con un menú contextual. La lista muestra lo que contiene.

| Botón | Qué hace |
|---|---|
| **Agregar comando...** | Pone un comando delante de la entrada seleccionada. Elíjalo en una categoría o búsquelo. |
| **Eliminar** | Quita la entrada seleccionada. |
| **Mover arriba**, **Mover abajo** | Mueve la entrada seleccionada. |
| **Iniciar un grupo** | Pone una línea separadora delante de la entrada seleccionada, o la quita. |
| **Modificar selección** | Cambia el nombre o la apariencia de la entrada seleccionada. Consulte [más abajo](#modify). |
| **Restablecer todo** | Recupera todos los menús y barras de herramientas y elimina sus propias barras de herramientas. Pregunta antes. |

La tecla Supr también quita la entrada seleccionada, y Alt con las flechas arriba o abajo la mueve.

Puede agregar los comandos del menú principal, de las barras de herramientas de la ventana principal y de las ventanas de herramientas. Un comando que solo existe en un menú contextual solo se puede agregar a ese menú.

Un submenú o una lista que quite solo vuelve con **Restablecer todo**.

Un comando que quite de un menú o una barra de herramientas conserva su método abreviado de teclado. Para cambiar los métodos abreviados, elija **Teclado...**, que abre **Herramientas > Opciones > Teclado**. Consulte [Métodos abreviados de teclado](shortcuts.md).

### Menús contextuales {#context-menus}

La lista de menús contextuales tiene los del editor de texto, los de las pestañas de los documentos, los de los tipos de entradas del panel **Proyectos**, los del panel **Salida**, la **Lista de errores** y otros paneles, con sus submenús. Puede agregar, quitar, mover y agrupar entradas como en la barra de menús. Los menús contextuales del panel **Subprocesos**, de la información sobre herramientas del depurador y del diseñador de Windows Forms no están en la lista.

Otra ventana del IDE que esté abierta muestra un cambio después de reiniciar, o después de que vuelva a cambiar algo en ella.

### Nombres y apariencia {#modify}

Seleccione una entrada y presione **Modificar selección**:

- **Nombre...** da otro nombre a la entrada. Un `&` en el nombre marca la letra que es su tecla de acceso.
- **Estilo predeterminado**, **Solo texto (siempre)**, **Solo texto (en menús)** e **Imagen y texto** eligen lo que se muestra. Un menú solo tiene nombre.
- **Restablecer** recupera el nombre y la apariencia.

No puede cambiar la imagen de una entrada.

## Botones de una barra de herramientas {#add-or-remove-buttons}

Para cambiar rápidamente una barra de herramientas, haga clic en la flecha de su extremo y elija **Agregar o quitar botones**. Una marca de verificación indica lo que hay en la barra. La lista permanece abierta, así que puede cambiar varios botones.

## Mover una barra de herramientas {#move}

Arrastre una barra de herramientas por el tirador de su extremo izquierdo. Puede ponerla en cualquier posición de una fila, también la primera, o en una fila propia.

## Si todo está oculto {#get-back}

Haga clic con el botón derecho en la fila de la barra de menús y elija **Personalizar...**. Funciona también cuando todas las barras de herramientas están ocultas y todos los menús están vacíos.

## Dónde se guardan los cambios {#where}

Sus cambios están en el archivo `CommandBars.xml` de la [carpeta de configuración](windows.md#where-layouts-are-stored). Solo contiene lo que difiere del IDE tal como viene, así que una versión posterior puede agregar comandos propios.
