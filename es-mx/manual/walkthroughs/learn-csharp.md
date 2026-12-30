<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Aprender C#

Escriba un programa pequeño, ejecútelo y obsérvelo paso a paso.

Esta es la guía paso a paso **Aprender C#** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo.

## 1. Crear un programa de consola {#create}

Elija "Aplicación de consola" (Console App), escriba un nombre y cree la solución.

Botón en el IDE: **Nueva solución**

## 2. Escribir las primeras líneas {#write}

Abra Program.cs desde el panel "Proyectos" y sustituya su texto por estas líneas:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Ejecutar el programa {#run}

Presione F5. El programa pregunta su nombre en el panel "Terminal". Haga clic allí, escriba su nombre y presione Entrar.

Botón en el IDE: **Iniciar depuración**

## 4. Repetir algo {#loop}

Agregue un bucle al final y presione F5 otra vez:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Cambie el 3 por otro número y vea qué ocurre. Después marque este paso como hecho.

## 5. Observar el programa en marcha {#breakpoint}

Haga clic en el margen a la izquierda de la línea del bucle para poner un punto de interrupción y presione F5. El programa se detiene allí. Señale i o name para ver su valor y presione F5 para continuar.

## 6. Seguir aprendiendo {#more}

El recorrido por C# de Microsoft explica el lenguaje paso a paso. Puede probar sus ejemplos en este proyecto.

[Abrir el recorrido por C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Más información {#read-more}

- [Su primer proyecto](../first-project.md)
- [Depuración](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
