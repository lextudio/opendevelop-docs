<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Use un paquete NuGet

Encuentre una biblioteca escrita por otros, añádala a su programa y úsela.

Esta es la guía paso a paso **Use un paquete NuGet** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho.

## 1. Crear un programa {#create}

Elija Archivo > Nuevo > Solución. En la ventana, elija «Aplicación de consola» (Console App), escriba un nombre y cree la solución.

## 2. Agregar un paquete {#add}

Busque Humanizer.Core en la pestaña «Disponibles» y seleccione la fila «Humanizer Locale (en)». A la derecha se ven el id. Humanizer.Core, quién escribió el paquete y su licencia. Elija «Agregar» en la fila.

Botón en el IDE: **Administrar paquetes**

## 3. Ver qué ha cambiado {#look}

Haga clic con el botón derecho en el proyecto y elija «Editar archivo de proyecto». Una línea con PackageReference indica el paquete y su versión. Todos los que compilan el proyecto obtienen el mismo paquete.

Después marque este paso como hecho.

## 4. Usarlo {#use}

Sustituya el texto de Program.cs (Program.vb) por estas líneas:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Después marque este paso como hecho.

## 5. Ejecutar el programa {#run}

Pulse F5. El programa muestra "3 hours ago" y "5 cases".

## 6. Mantenerlo al día {#update}

«Administrar paquetes» muestra los paquetes del proyecto en la pestaña «Instalados», donde puede quitar cualquiera. La pestaña «Actualizaciones» muestra versiones más recientes.

Después marque este paso como hecho.

## Más información {#read-more}

- [NuGet packages](../../../manual/packages.md)
