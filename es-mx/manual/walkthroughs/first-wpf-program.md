<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Su primer programa WPF

Diseñe una ventana, haga que un botón haga algo y depúrelo.

Esta es la guía paso a paso **Su primer programa WPF** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo.

## 1. Crear un proyecto WPF {#create}

Elija una aplicación WPF, escriba un nombre y cree la solución. "OpenAvalon WPF Application" funciona en Windows, macOS y Linux.

Botón en el IDE: **Nueva solución**

## 2. Diseñar la ventana {#design}

Abra MainWindow.xaml. Arrastre un Button del panel "Cuadro de herramientas" a la ventana y cambie su Content en el panel "Propiedades".

## 3. Hacer que el botón haga algo {#code}

Haga doble clic en el botón en el diseñador. El editor abre su controlador Click. Escriba en él esta línea:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Ejecutar el programa {#run}

Presione F5 y haga clic en su botón en la ventana que se abre.

Botón en el IDE: **Iniciar depuración**

## 5. Detenerse en un punto de interrupción {#breakpoint}

Haga clic en el margen a la izquierda de la línea con MessageBox.Show para poner un punto de interrupción. Presione F5 y haga clic otra vez en el botón: el programa se detiene en esa línea. F5 continúa, F10 pasa a la línea siguiente.

## Más información {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
