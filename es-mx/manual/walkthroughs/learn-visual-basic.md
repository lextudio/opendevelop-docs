<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Aprender Visual Basic

Escriba un programa pequeño, obsérvelo mientras trabaja y dé una ventana al siguiente.

Esta es la guía paso a paso **Aprender Visual Basic** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo.

## 1. Crear un programa de consola {#create}

Elija "Aplicación de consola" (Console App), ponga el lenguaje en VB, escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Escribir las primeras líneas {#write}

Abra Program.vb desde el panel "Proyectos" y reemplace su texto con estas líneas:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Ejecutar el programa {#run}

Presione F5. El programa pregunta su nombre en el panel "Terminal". Haga clic allí, escriba su nombre y presione Entrar.

Botón en el IDE: **Iniciar depuración**

## 4. Repetir algo {#loop}

Agregue un bucle encima de End Sub y presione F5 otra vez:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Cambie el 3 por otro número y vea qué ocurre. Después marque este paso como hecho.

## 5. Observar el programa en marcha {#breakpoint}

Haga clic en el margen a la izquierda de la línea del bucle para poner un punto de interrupción y presione F5. El programa se detiene allí. Señale i o name para ver su valor y presione F5 para continuar.

## 6. Crear un programa con ventana {#window}

Detenga el programa con Mayús+F5. Después cree otra solución: elija "OpenAvalon Windows Forms App" y el lenguaje VB. Funciona en Windows, macOS y Linux.

Botón en el IDE: **Nueva solución**

## 7. Hacer que un botón haga algo {#button}

Abra Form1.vb y arrastre un Button del panel "Cuadro de herramientas" al formulario. Haga doble clic en él: el editor abre el método de su clic. Escriba esta línea encima de End Sub, presione F5 y haga clic en su botón:

```vb
        MessageBox.Show("Hello!")
```

## 8. Seguir aprendiendo {#more}

El manual cuenta más sobre Visual Basic con WPF y Windows Forms.

[Abrir el manual](../../../manual/vb-fsharp-desktop.md)

## Más información {#read-more}

- [Su primer proyecto](../first-project.md)
