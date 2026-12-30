<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Mostrar datos en una ventana WPF

Enlace controles con datos, deles un aspecto común y muestre una lista.

Esta es la guía paso a paso **Mostrar datos en una ventana WPF** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Crear un proyecto WPF {#create}

Elija una aplicación WPF, escriba un nombre y cree la solución. "OpenAvalon WPF Application" funciona en Windows, macOS y Linux.

Botón en el IDE: **Nueva solución**

## 2. Enlazar un control con otro {#bind}

Abra MainWindow.xaml y escriba estas líneas entre \<Grid> y \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Un enlace conecta una propiedad con datos; aquí, el texto sigue lo que alguien escribe en el cuadro de arriba.

## 3. Dar a todos los textos el mismo aspecto {#style}

Agregue estas líneas encima de \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Un estilo sin nombre vale para todos los TextBlock que ponga en la ventana. La lista que agregará más adelante tiene su propia plantilla, a la que el estilo no llega. La vista de diseño muestra el cambio enseguida.

Después marque este paso como hecho.

## 4. Dar datos a la ventana {#data}

Abra el código de la ventana. En C#, agregue las líneas debajo de InitializeComponent; en Visual Basic, agréguelas dentro de la clase.

C#:

```csharp
DataContext = new[] {
    new { Name = "Basil", Height = 40 },
    new { Name = "Mint", Height = 60 }
};
```

Visual Basic:

```vb
Public Sub New()
    InitializeComponent()
    DataContext = {
        New With {.Name = "Basil", .Height = 40},
        New With {.Name = "Mint", .Height = 60}
    }
End Sub
```

Los controles de una ventana buscan sus datos en el DataContext de esta.

Después marque este paso como hecho.

## 5. Mostrarlos en una lista {#list}

En MainWindow.xaml, agregue estas líneas encima de \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

La plantilla indica qué aspecto tiene un elemento. En el diseñador la lista está vacía porque el programa no se está ejecutando.

Después marque este paso como hecho.

## 6. Ejecutar el programa {#run}

Presione F5. Escriba en el cuadro y el texto de abajo cambiará con él. La lista muestra Basil y Mint.

Botón en el IDE: **Iniciar depuración**

## Más información {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
