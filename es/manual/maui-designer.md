# Diseñador de .NET MAUI

El diseñador de .NET MAUI muestra una página MAUI como una imagen que usted puede modificar, en macOS, Windows y Linux.

> **Nuevo y en versión preliminar.** El complemento forma parte de la versión `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) y funciona con OpenDevelop 6.0.0 y posteriores. Instálelo desde el **Administrador de Complementos**, como describe [Complementos adicionales](extra-addins.md). Los programas que dibujan las páginas son programas independientes bajo la GPL 3.0; el paquete indica dónde está su código fuente.

## Qué necesita {#what-you-need}

- **macOS:** nada más.
- **Windows:** el [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 o posterior.

Sin el Windows App Runtime o GTK puede editar el XAML de una página, pero no se dibuja.

## Diseñar una página {#design-a-page}

Abra el archivo `.xaml` de una página MAUI y elija la vista **Diseño**.

- Haga clic en un elemento para seleccionarlo. Los paneles **Propiedades** y **Esquema** lo siguen.
- Arrastre un elemento desde el **Cuadro de herramientas** hasta la página.
- Arrastre un elemento para moverlo. Arrastre un controlador para cambiar su tamaño. En un diseño de pila, al moverlo cambia el orden.
- Eliminar, cortar, copiar, pegar y deshacer funcionan con las teclas y con el menú contextual.
- Haga doble clic en un texto para cambiarlo en el propio lugar.
- La lista situada sobre la imagen tiene los tamaños de un teléfono, una tableta y un equipo de escritorio, y los temas claro y oscuro.

Cada cambio se escribe en el XAML de la página.

## Problemas conocidos {#known-issues}

- Con la imagen y el XAML en paralelo, el XAML muestra un cambio solo después de que haga clic en él. El cambio no se pierde.
- El XAML de MAUI no tiene finalización de código.
- No se incluyen las vistas previas en el emulador de Android ni en el simulador de iOS.
- En dos pantallas con distinta escala, la imagen puede verse borrosa en una de ellas.

## Qué se probó {#what-was-tried}

Los desarrolladores instalaron el complemento con el Administrador de Complementos en OpenDevelop 6.0.2 en Ubuntu (ARM64). La página se dibujó con GTK, se seleccionó un botón, se cambió su texto y se guardó el archivo. En Windows usaron el ratón para seleccionar, mover y cambiar de tamaño un botón, y para deshacer, con una compilación de justo antes de la versión. En macOS probaron una compilación anterior en OpenDevelop 6.0.1. Yo no he probado este complemento.
