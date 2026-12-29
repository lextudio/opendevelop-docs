<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Mirar dentro de código sin su fuente

Lea cómo funciona una biblioteca y entre en ella con el depurador.

Esta es la guía paso a paso **Mirar dentro de código sin su fuente** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Crear un programa {#create}

Cree un programa de consola y sustituya el texto de Program.cs (Program.vb) por estas líneas:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Abrir el código de una biblioteca {#open}

Mantenga pulsada la tecla Ctrl y haga clic en Join. OpenDevelop vuelve a convertir en C# la biblioteca compilada de .NET y abre el método. La pestaña tiene un candado: puede leer este código, pero no cambiarlo. La biblioteca es grande, así que la primera vez tarda un poco.

Después marque este paso como hecho.

## 3. Echar un vistazo en ella {#browse}

El panel «Proyectos» muestra la biblioteca como un proyecto de solo lectura, con sus espacios de nombres y tipos. «Ir a la definición» y «Buscar Referencias» funcionan en ella como en su propio código. Haga clic con el botón derecho en un método y elija «Mostrar IL» para ver lo que ejecuta el equipo.

Después marque este paso como hecho.

## 4. Permitir entrar en las bibliotecas {#justmycode}

Abra Herramientas > Opciones > Depuración y desactive «Usar 'Just My Code' al pasar por instrucciones». Esta opción mantiene el depurador en su propio código, así que vuelva a activarla después.

Después marque este paso como hecho.

## 5. Entrar en la biblioteca {#step}

Haga clic en el margen a la izquierda de la línea con Join para poner un punto de interrupción y pulse F5. Cuando el programa se detenga, F11 entra en la biblioteca y Mayús+F11 vuelve a salir. La primera vez que se entra en una biblioteca puede tardar un minuto o más.

## 6. Abrir cualquier archivo de .NET {#assembly}

Elija un .dll, un .exe o un paquete NuGet. No hace falta ninguna solución. «Guardar como proyecto de C#», en su menú contextual, escribe todo su código en una carpeta.

Botón en el IDE: **Abrir un ensamblado**

## Más información {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Depuración](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
