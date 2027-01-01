# Diseñadores visuales

Un diseñador muestra una ventana o un formulario tal como se ve, junto a su código. OpenDevelop tiene uno para los archivos XAML de programas de WPF y otro para Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Su primer programa WPF](walkthroughs/first-wpf-program.md), [Mostrar datos en una ventana WPF](walkthroughs/wpf-data-and-styles.md), [Su primer programa de Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## La vista de diseño {#the-design-view}

Cuando abre un archivo `.xaml`, o el archivo principal de un formulario, el editor muestra dos partes: el diseño arriba y el código abajo. Las pestañas situadas bajo el diseño cambian entre las dos vistas. Una línea sobre las pestañas indica qué diseñador dibujó la imagen, como "Rendered by OpenAvalon design host".

![La vista de diseño de una ventana, con su XAML debajo](../../manual/images/designer.png)

La barra de herramientas situada sobre el diseño tiene el zoom de la imagen. Elija **Propiedades** en el menú **Ver** para ver las propiedades del elemento seleccionado. **Ver > Esquema** muestra los elementos como un árbol.

### Dar más espacio a una parte {#split-bar}

La barra con las pestañas está entre el diseño y el código. Arrástrela para agrandar una de las dos partes. Sus botones intercambian las dos partes, llevan la segunda a una ventana propia, las ponen una al lado de la otra o una encima de la otra, y pliegan la segunda. Todavía no lo he probado.

### Escribir XAML junto al diseño {#live-design}

El diseño de una ventana de WPF sigue al XAML que escribe debajo, aproximadamente medio segundo después de la última tecla que presione. Un cambio en el diseño aparece en el XAML de inmediato. Un diseño abierto muestra además los controles cambiados después de una compilación.

Mientras el XAML tenga un error, se mantiene el último diseño completo y la línea de estado indica qué falla. No puede cambiar nada en el diseño hasta que el XAML vuelva a ser correcto. El archivo conserva lo que ha escrito.

Todavía no lo he probado.

::: warning Actualizar desde la versión 6.0.0
En la versión 6.0.0, el texto que escriba después de hacer clic en la pestaña **Diseño** puede faltar en el archivo guardado. La versión 6.0.1 lo corrige. Consulte [Actualizaciones](installation.md#updates).
:::

## Programas de WPF {#wpf-programs}

En Windows, un programa que usa WPF de Microsoft lo dibuja el host de diseño propio de Microsoft. En macOS y Linux ese host no existe, así que la vista de diseño indica que el proyecto usa WPF de Microsoft, que solo se ejecuta en Windows. Un programa que usa OpenAvalon se dibuja en todos los sistemas. Consulte [Migrar un programa de WPF o Windows Forms](../ui-framework/migrating.md) y [Su primer programa de OpenAvalon](../ui-framework/first-program.md).

## Programas de Windows Forms {#windows-forms-programs}

Un formulario lo dibuja el host de diseño de OpenAvalon. Las pestañas son **Diseño** y **Código fuente**. Consulte [Migrar un programa de WPF o Windows Forms](../ui-framework/migrating.md#windows-forms) para un formulario creado para Windows Forms de Microsoft.

## Editar una ventana o un formulario {#edit-a-window-or-a-form}

El propio OpenDevelop es un programa de OpenAvalon, y OpenAvalon es el diseñador que funciona en todos los sistemas. Estos pasos se probaron con una ventana de OpenAvalon; las diferencias de Windows Forms se indican después. No se probaron los diseñadores de WPF de Microsoft ni de Windows Forms de Microsoft, que solo existen en Windows.

1. Muestre el panel **Cuadro de herramientas**. Enumera los controles que puede agregar, en los grupos de Visual Studio: **Controles WPF comunes** y **Todos los controles WPF** para una ventana de WPF. Primero aparecen los controles de su propio proyecto y de sus referencias. Desplace la lista, o escriba en el cuadro de arriba para filtrarla.
2. Arrastre un control desde el panel al diseño. El diseñador agrega un elemento al XAML y lo selecciona. Hay [otras formas](#place-a-control).
3. Haga clic en un elemento del diseño para seleccionarlo, o elíjalo en **Ver > Esquema**. El panel **Propiedades** muestra sus propiedades. Cambie una, como `Content` de un botón, y el XAML cambia con ella. Un clic en la barra de título de la ventana dibujada selecciona la propia ventana, y un clic junto al diseño no selecciona nada.
4. Haga clic en el botón del rayo en el panel Propiedades para enumerar los eventos del elemento. Haga doble clic en el nombre `Click` y el diseñador agrega `Click="Button_Click"` al XAML y un método `Button_Click` vacío a `MainWindow.xaml.cs`, y abre el método. Para [elegir usted el nombre](#event-names), escríbalo junto al evento y presione Entrar.
5. Guarde el archivo. Los cambios están en los archivos de código fuente, así que puede leerlos en la pestaña **XAML**.

A partir de OpenDevelop 6.0.2, un lado no anclado del elemento seleccionado muestra en gris su distancia hasta el borde del contenedor o de la celda de Grid.

![El panel Cuadro de herramientas junto a una ventana de OpenAvalon](../../manual/images/designer-tools.png)

Un control nuevo tiene un tamaño acorde con su tipo: un botón tiene 75 de ancho y 23 de alto, fijados en el XAML. Una etiqueta o una casilla no tienen tamaño allí y son tan grandes como su texto. Lo probé en una versión de prueba de 6.0.0 en macOS, también con un cuadro de texto y un cuadro de lista, mediante la automatización del IDE.

<a id="place-a-control"></a>**Otras formas de agregar un control.** Seleccione el control en el panel Cuadro de herramientas y después haga clic en el diseño para colocarlo con su tamaño habitual, o dibuje su rectángulo con el mouse. Esc abandona la elección. Un doble clic o Entrar en el panel Cuadro de herramientas lo agrega al contenedor seleccionado. Todo esto funciona también en un formulario. Todavía no lo he probado.

**Valores más fáciles en el panel Propiedades.** Es para ventanas de WPF. Lo probé en una versión de prueba de 6.0.0 en macOS con Apple silicon, mediante la automatización del IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` y las propiedades que también pueden estar vacías, como `IsChecked` de una casilla, tienen una lista desplegable con los valores conocidos. Todavía puede escribir un valor, como `450` para un grosor. Antes no se podía editar `TextDecorations`.
- `FontFamily` enumera las fuentes instaladas, cada una escrita con sus propias letras. Las entradas de `TextDecorations` muestran sus líneas.
- `RowDefinitions` y `ColumnDefinitions` de un `Grid` muestran los tamaños como texto, como `40, *, Auto`, y puede escribir allí. El botón de al lado abre una línea por cada fila o columna, con su número, su unidad y su tamaño actual, y botones para insertar y eliminar. Cuando inserta o elimina una fila o columna, los controles de las demás permanecen donde estaban. Un solo **Deshacer** revierte un cambio. Cuando un tamaño está enlazado a datos, o todos los tamaños se escriben en un atributo como `RowDefinitions="40,*"`, solo puede cambiarlos en el XAML. No probé estos dos casos. Este editor solo se comprobó en macOS.

**El menú Editar.** **Cortar**, **Copiar**, **Pegar**, **Eliminar**, **Deshacer** y **Rehacer** funcionan también en el diseño, desde el menú y con sus teclas. A partir de la versión 6.0.1, también funcionan justo después de hacer clic en la pestaña **Diseño** y desde el panel **Esquema**. Mayús+clic o Ctrl+clic agrega un elemento a la selección o lo quita de ella.

### Elegir usted el nombre de un controlador de eventos {#event-names}

Un nombre que escriba junto a un evento en el panel Propiedades también recibe su método.

- Presione Entrar y el diseñador agrega el método. Usted permanece en el panel. Si la clase ya tiene un método con ese nombre, el diseñador usa ese.
- Un nombre que un método no puede tener, como `class`, se rechaza, y el panel vuelve a mostrar el nombre anterior.
- Borre el nombre para quitar el controlador del elemento. El método permanece en su código.
- La flecha situada junto al nombre enumera los métodos que encajan con el evento. Elija uno para usarlo. Funciona en C# y Visual Basic, no en F#. F4 abre la lista desde el teclado.

En una ventana de WPF, un solo **Deshacer** revierte a la vez el nombre y el método nuevo. Lo probé en ventanas de C#, Visual Basic y [F#](vb-fsharp-desktop.md#events-in-an-f-window) y en un formulario de C#. En C#, también probé el nombre de un método que ya existía y la lista en una ventana y en un formulario.

### Mover y cambiar el tamaño sobre una cuadrícula {#raster}

Un elemento de una ventana de WPF que mueva o redimensione se ajusta a una cuadrícula de 8, y la cuadrícula aparece en el diseño hasta que suelte. Si eligió otra cosa en una versión anterior, su elección se mantiene.

La barra de herramientas situada sobre el diseño tiene un botón que desactiva el ajuste, una lista con otros anchos y un botón que oculta la cuadrícula mientras arrastra. Otro botón activa y desactiva las guías hacia los demás elementos.

Al principio, un formulario se ajusta a líneas en los demás controles y entonces no muestra cuadrícula. Para usar una cuadrícula, elija **Ajustar a la cuadrícula** en **Modo de alineación**, en las opciones de la cuadrícula de **Herramientas > Opciones > Diseñador de Windows Forms**. No probé esta opción.

Probé a mover y redimensionar un botón en una ventana de WPF, y a redimensionar uno en un formulario con la configuración inicial.

### Establecer la fuente en un solo lugar {#font-area}

El panel Propiedades reúne en un solo lugar la familia, el tamaño y los estilos de la fuente del elemento seleccionado. Para un elemento de WPF está en la categoría **Texto**, y para un control de Windows Forms en **Apariencia**.

- Elija una familia de la lista, o escriba su nombre.
- Elija o escriba un tamaño. Un número solo está en píxeles en WPF. En un control de Windows Forms conserva la unidad que tenga la fuente, al principio puntos. También puede escribir la unidad, como `18pt` o `20px`. Las ventanas de WPF guardan píxeles, así que `18pt` se convierte en `24`.
- Los botones activan y desactivan la negrita, la cursiva y el subrayado. Un control de Windows Forms tiene además uno para el tachado.

Un texto que no es un tamaño no cambia nada. Un solo **Deshacer** revierte un cambio. Todavía puede mostrar las propiedades individuales, como `FontWeight`, para los valores que no tienen los botones. Mientras busca en el panel o lo ordena por nombre, solo ve las propiedades individuales.

Lo probé con un bloque de texto, un botón y una etiqueta, en proyectos de WPF y Windows Forms con OpenAvalon, con una versión de prueba de 6.0.0 en macOS con Apple silicon, mediante la automatización del IDE. Los desarrolladores de OpenDevelop lo probaron en Windows. No probé la lista de familias ni varios elementos seleccionados a la vez.

### Establecer tamaño, posición y márgenes en un solo lugar {#layout-area}

Las primeras líneas de la categoría **Distribución** establecen la disposición del elemento seleccionado, para elementos de WPF y para controles de Windows Forms.

| Línea | WPF | Windows Forms |
|---|---|---|
| Tamaño | Un cuadro para el ancho y otro para el alto. Un cuadro vacío significa `Auto` | Un cuadro con el ancho y el alto |
| Posición | | `Location`, un cuadro con X e Y |
| Alineación | Cuatro botones para `HorizontalAlignment` y cuatro para `VerticalAlignment`. Haga clic en el activo para volver al valor predeterminado | |
| `Margin`, `Padding` | Un cuadro con el valor completo: izquierda, arriba, derecha, abajo | Igual |

- Presione Entrar o salga de la línea para establecer un valor. Esc recupera el anterior. Los números de una línea se establecen juntos.
- Para establecer los cuatro lados a la vez, escríbalos en el cuadro, como `8,4` para izquierda y derecha, y después arriba y abajo.
- El botón situado junto a un valor con varios números despliega un cuadro para cada lado. No lo he probado.
- Windows Forms solo admite números enteros aquí. Lo que no sea un número no cambia nada.
- La marca del final de una línea indica que el propio elemento establece el valor. Haga clic en ella para volver al predeterminado.
- El botón **...** de la primera línea muestra también las propiedades individuales.

Los cuadros del ancho, el alto o el tamaño de fuente en una ventana de WPF tienen flechas y admiten una palabra o una unidad, como `Auto` o `2in`. Un valor incorrecto recibe un borde rojo con el motivo mientras escribe. Todavía no lo he probado.

`BorderThickness` y `CornerRadius` en una ventana de WPF tienen el mismo cuadro en sus propias filas. Las esquinas van en el sentido de las agujas del reloj desde la superior izquierda. Un valor que no son cuatro números, como un enlace de datos, se muestra como texto.

### Elegir colores y pinceles {#brush-area}

Haga clic en el color de una propiedad, como `Background` o `BackColor`, en el panel Propiedades. Se abre un editor bajo la fila y cada cambio aparece de inmediato en el diseño. Vuelva a hacer clic en el color, o en la cruz, para cerrarlo.

Para un elemento de WPF, el editor tiene estas pestañas:

- **Sin pincel** quita el pincel.
- **Color sólido** tiene un campo del que elegir y cuadros para los números del color.
- **Degradado** tiene una barra con los colores del degradado y un pequeño puntero bajo la barra para cada color. Haga clic en la barra para agregar un color. Arrastre su puntero para moverlo, o arrastre el puntero hacia abajo y suéltelo para quitar el color. Elija **Lineal** o **Radial** encima de la barra. Los botones de al lado invierten el degradado o pasan al color anterior o siguiente.
- **Imagen** rellena la propiedad con una imagen.
- **Recursos** tiene los pinceles de los recursos de la ventana y los colores del sistema.

Un control de Windows Forms solo tiene **Color sólido** y **Recursos**. El segundo enumera los colores con nombre, como `Highlight`.

En un cuadro, Esc revierte lo que ha escrito, y después de Entrar sigue en el cuadro.

Mientras busca en el panel, el editor se sigue abriendo bajo la fila. Mientras ordena el panel por nombre, se abre en una ventana propia. En ambos casos, las líneas de disposición vuelven a ser propiedades individuales.

Un solo **Deshacer** revierte un cambio de cualquiera de los editores. Probé las líneas de disposición, un diseño anterior de los cuadros de los cuatro lados, el color sólido y el degradado con un botón y un borde en WPF, y las líneas de disposición y un color con un botón en Windows Forms. Fue en proyectos con OpenAvalon, con una versión de prueba de 6.0.0 en macOS con Apple silicon, mediante la automatización del IDE. No probé la imagen, el arrastre en la barra de degradado ni varios elementos seleccionados a la vez.

### Mostrar valores de ejemplo en una ventana de WPF {#design-data}

El texto que procede de un enlace de datos está vacío en el diseño, porque el programa no se está ejecutando. El diseñador muestra los valores que usted escribe con el prefijo `d:`. El programa los ignora.

```xml
<Window x:Class="Sample.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
        xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:local="clr-namespace:Sample"
        mc:Ignorable="d"
        d:DataContext="{d:DesignInstance Type=local:Person, IsDesignTimeCreatable=True}">
  <StackPanel>
    <TextBlock Text="{Binding Name}" />
    <TextBlock d:Text="A sample text" />
    <ListBox d:ItemsSource="{d:SampleData ItemCount=5}" />
  </StackPanel>
</Window>
```

- `d:DataContext` con `d:DesignInstance` da un objeto a los enlaces. Con `IsDesignTimeCreatable=True`, el diseñador crea un `Person` y muestra sus valores. Sin él, los textos enlazados permanecen vacíos.
- `d:` delante de otra propiedad, como `d:Text`, establece su valor solo en el diseño.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` llena una lista con elementos inventados. Encajan con los enlaces de la plantilla de elementos o de las columnas.
- Un elemento como `<d:Button>` solo está en el diseño.

Un `ListBox`, `ListView` o `DataGrid` que arrastre desde el panel Cuadro de herramientas recibe datos de ejemplo de inmediato. Para desactivarlo, desmarque **Mostrar datos de ejemplo en las listas nuevas** en **Herramientas > Opciones > Editor de texto > Editor WPF**.

### Cambiar propiedades comunes en el elemento {#suggested-actions}

Un elemento seleccionado en una ventana de WPF tiene una bombilla al lado. Haga clic en ella, o presione Ctrl+. (la tecla del punto).

- **Propiedades comunes** tiene las propiedades que más se cambian, como `Text`, `FontSize` y `Margin`. En una lista, `ShowSampleData` activa y desactiva los datos de ejemplo.
- **Enlace** enlaza una propiedad a datos. Elija la propiedad, escriba la ruta, como `Name`, y elija **Enlazar**. **Quitar** elimina el enlace.

Probé los valores de ejemplo y la bombilla en una ventana de OpenAvalon, en una compilación de desarrollo en macOS con Apple silicon, mediante la automatización del IDE, no con el mouse ni con el teclado.

### Mover un valor a un recurso {#convert-to-resource}

Puede convertir un valor de un elemento en un recurso de la página y después usarlo en otros elementos.

1. Seleccione el elemento, por ejemplo un botón con un `Background` rojo.
2. En el panel Propiedades, haga clic con el botón derecho en el nombre de la propiedad y elija **Convertir en nuevo recurso...**.
3. Escriba un nombre, como `Accent`.

El diseñador mueve el valor a los recursos de la ventana y hace referencia a él:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

El comando solo aparece cuando el propio elemento establece la propiedad, y no para un enlace de datos ni para un valor que ya sea un recurso. El nombre debe ser nuevo. El recurso va al archivo que está editando, no a `App.xaml`.

### Cambiar la plantilla de un control {#copy-template}

Una plantilla indica cómo se dibuja un control. Puede partir de la que el control tiene ahora: haga clic con el botón derecho en el control en el diseño y elija **Editar plantilla > Editar una copia**. El diseñador escribe la plantilla en los recursos de la ventana, con los pinceles y estilos que usa, y establece el `Template` del control. Después cámbiela en el XAML.

Esto agrega muchas líneas: un botón recibe nueve pinceles y una plantilla. Los nombres llevan un número, como `ButtonTemplate1`. El diseñador rechaza las plantillas que proceden de `App.xaml`, de otro archivo de recursos o de una biblioteca de controles.

Un solo **Deshacer** revierte cualquiera de los dos comandos. Probé ambos en una ventana de OpenAvalon, con una versión de prueba de 6.0.0 en macOS con Apple silicon, mediante la automatización del IDE. Las plantillas eran las de un botón, una casilla, un cuadro combinado editable y un control deslizante, y el programa siguió compilando. No probé WPF de Microsoft, ni los casos en los que el diseñador rechaza una plantilla.

### Windows Forms {#windows-forms}

Los pasos son los mismos con un formulario. Para un formulario, el panel Cuadro de herramientas tiene los grupos que Visual Studio tiene para Windows Forms, como **Controles comunes** y **Contenedores**. Cuando suelta un control de otro proyecto de la solución, el diseñador agrega la referencia de proyecto. No lo he probado. Un botón soltado se convierte en un campo `button1` y en código que lo crea. Un `Text` cambiado se convierte en una línea `button1.Text = "Clear";`, y un evento en una línea como `button1.Click += ClearClicked;`. Estas líneas están en el archivo `.Designer.cs` del formulario. En Visual Basic, el método recibe `Handles Button1.Click` en lugar de esa línea; tampoco lo he probado. Un cambio toca solo sus propias instrucciones en `InitializeComponent`, y están en el orden en que las escribe Visual Studio. No he comparado el resultado con Visual Studio.

Una `Font` en el panel Propiedades se abre en la lista de fuentes instaladas, el tamaño y los estilos, que están [siempre visibles](#font-area). Cuando un formulario nombra una fuente que no está instalada en su computadora, el diseñador conserva ese nombre. No lo probé.

Puede editar las propiedades que un `ToolTip` o un `ErrorProvider` da a los demás controles. Seleccione un control y el panel Propiedades las muestra con el nombre del componente, por ejemplo **ToolTip on toolTip1**. Un texto vacío quita la información sobre herramientas. Lo probé con un botón en un proyecto de C#, en una compilación de desarrollo en macOS con Apple silicon, mediante la automatización del IDE. Los desarrolladores de OpenDevelop dicen que también funciona en proyectos de Visual Basic.

**Imágenes y textos del proyecto.** El diseñador muestra una imagen, un texto o un valor de configuración que el formulario toma de los recursos o la configuración del proyecto, como `Properties.Resources.logo`. No es necesario compilar antes el proyecto. Para elegir una imagen, seleccione un control como un `PictureBox` y haga clic en **...** junto a `Image` en el panel Propiedades. El menú enumera las imágenes de los recursos del proyecto. **Desde archivo...** pone otra imagen en los recursos del formulario, y **(ninguno)** quita la imagen. Si el proyecto no tiene imágenes, el botón abre directamente el cuadro de diálogo de archivos. Probé una imagen y un texto en un proyecto de C#, en una versión de prueba de 6.0.0 en macOS, mediante la automatización del IDE. No probé la configuración, **Desde archivo...** ni Visual Basic.

![Un formulario con un botón nuevo seleccionado y sus propiedades](../../manual/images/designer-properties.png)

**Mover, copiar y pegar.**

- Suelte un control en cualquier contenedor, como una celda de un `TableLayoutPanel` o un panel de un `SplitContainer`, o arrástrelo de un contenedor a otro. El diseñador marca el lugar bajo el mouse.
- Un control pegado conserva su tamaño, y un contenedor copiado conserva su contenido. También puede pegar en otro formulario.
- **Pegar** pone la copia en el contenedor que haya seleccionado.

**Configuración, formatos y máscaras.** La fila **(ApplicationSettings)** del panel Propiedades enlaza una propiedad a un valor de configuración del proyecto. Las filas `FormatString` de una lista y `Mask` de un `MaskedTextBox` tienen un botón que abre un cuadro de diálogo con las opciones habituales.

**Código que cambió a mano.** El diseñador puede cambiar o quitar el código de `InitializeComponent` que no escribe ningún diseñador, como `#if` o un bucle. Su barra de estado nombra la primera línea de ese tipo. Mantenga su propio código en el constructor, después de la llamada a `InitializeComponent`, o en otro método.

Probé esto en una versión de prueba de 6.0.0 en macOS con un formulario de C#, mediante la automatización del IDE: un botón en un `Panel` y una casilla en un `FlowLayoutPanel`, un panel copiado con su botón en otro contenedor, los dos cuadros de diálogo y la advertencia para un `#if`. No probé el arrastre con el mouse, los demás contenedores, pegar en otro formulario ni **(ApplicationSettings)**.

**Cambios externos.** A partir de la versión 6.0.1, cuando otro programa cambia el formulario, el diseño muestra el cambio de inmediato. Mientras el código tenga un error de sintaxis, la última imagen se conserva, atenuada, y la barra de estado indica el archivo y la línea. El diseño regresa cuando el código es correcto.

### Formularios creados para .NET Framework {#net-framework-forms}

.NET usa una fuente predeterminada más grande que .NET Framework. Por eso un programa muestra un formulario antiguo más grande de lo que dice su código, y el diseñador también lo muestra a ese tamaño. Se ve en el código: `AutoScaleDimensions` es `6, 13` en lugar de `7, 15`.

- Abrir el formulario no cambia el archivo.
- Su primer cambio escribe los nuevos tamaños y posiciones de todo el formulario, y la barra de estado lo indica. Cuente con una diferencia grande en cada formulario así. Un solo **Deshacer** lo revierte todo.
- Estos formularios conservan sus números: los formularios localizables, los que derivan de otro formulario, los que tienen una fuente propia y todos los formularios de un proyecto para .NET Framework o con `ApplicationDefaultFont`.

Esto procede del código del programa y de sus pruebas. No lo he probado en el IDE.

### Hacer doble clic en un control {#double-click}

Un doble clic en un control del diseño crea el controlador de su evento predeterminado, o lo encuentra, y abre el código. En un formulario, esto funciona también con un componente situado bajo el formulario, como el evento `Tick` de un `Timer`.

En una ventana de WPF, un botón recibe `Click` y un cuadro de lista `SelectionChanged`. En cambio, el texto de un `TextBlock`, una `Label`, un `TextBox` y un elemento de menú se edita en el propio elemento. Cambie el texto de un botón en el panel Propiedades.

Esto procede del código fuente de los diseñadores. No lo probé con el mouse.

### Qué se probó {#what-was-tried}

En ambos diseñadores, el arrastre y el clic que selecciona se hicieron con entrada real del puntero. El cambio de propiedad y el evento se ejecutaron mediante las acciones de automatización del IDE, no con el mouse en el panel Propiedades.

## Si la vista de diseño está vacía {#if-the-design-view-is-empty}

Compile primero la solución. El diseñador carga el programa que creó la compilación, así que un proyecto que nunca se ha compilado no tiene nada que mostrar.
