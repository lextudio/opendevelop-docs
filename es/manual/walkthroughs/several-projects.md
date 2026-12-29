<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Trabajar con varios proyectos

Ponga código en una biblioteca propia y úselo desde su programa.

Esta es la guía paso a paso **Trabajar con varios proyectos** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Crear un programa {#create}

Elija «Aplicación de consola» (Console App), escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Añadir una biblioteca de clases {#library}

Haga clic con el botón derecho en la solución en el panel «Proyectos» y elija Agregar > Nuevo proyecto. Elija «Biblioteca de clases» (Class Library) y llámela Greetings. Su versión de .NET no debe ser más reciente que la del programa.

Después marque este paso como hecho.

## 3. Escribir una clase en ella {#class}

Abra el archivo Class1.cs (Class1.vb) de Greetings y sustituya su texto por estas líneas:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public la hace visible para otros proyectos.

Después marque este paso como hecho.

## 4. Agregar una referencia {#reference}

Haga clic con el botón derecho en el proyecto de su programa y elija «Agregar referencia». En la pestaña «Proyectos», active la casilla de Greetings y elija «Agregar».

Después marque este paso como hecho.

## 5. Usar la biblioteca {#use}

Sustituya el texto de Program.cs (Program.vb) por estas líneas:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Después marque este paso como hecho.

## 6. Ejecutar el programa {#run}

Pulse F5. OpenDevelop compila primero Greetings, porque el programa hace referencia a él, y después inicia el programa. Para iniciar otro proyecto, haga clic con el botón derecho en él y elija «Establecer como Proyecto de Inicio».

Botón en el IDE: **Iniciar depuración**

## Más información {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Proyectos y soluciones](../projects.md)
