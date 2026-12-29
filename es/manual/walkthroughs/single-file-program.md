<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# C# en un solo archivo

Escriba, ejecute y depure un programa sin proyecto.

Esta es la guía paso a paso **C# en un solo archivo** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Cree el archivo {#create}

Elija «C# File-Based App» y guarde el archivo como hello.cs en una carpeta vacía.

Botón en el IDE: **Nuevo archivo**

## 2. Escriba el programa {#write}

Sustituya el texto del archivo por estas líneas y guárdelo:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Ejecútelo {#run}

Haga clic con el botón derecho en el editor y elija «Ejecutar aplicación basada en archivos», o use este botón. La salida aparece en el panel «Terminal».

Botón en el IDE: **Ejecutar aplicación basada en archivos**

## 4. Deténgase en un punto de interrupción {#breakpoint}

Haga clic en el margen a la izquierda de la línea con Console.WriteLine para poner un punto de interrupción y después inicie el depurador con este botón. Cuando el programa se detenga, mire i y name en el panel «Variables locales» (Ver > Depurar > Variables locales). F10 pasa a la línea siguiente y F5 continúa.

Botón en el IDE: **Depurar aplicación basada en archivos**

## 5. Pásele un argumento {#arguments}

Elija Depurar > Configuración de inicio de la aplicación basada en archivos. En el archivo que se abre, defina los argumentos, guárdelo y vuelva a ejecutar el programa:

```json
"commandLineArgs": "Ada"
```

## 6. Use un paquete NuGet {#package}

Ponga estas dos líneas al principio de hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Añada esta línea al final y vuelva a ejecutar el programa:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Conviértalo en un proyecto {#convert}

Cuando el programa ya no quepa en un archivo, este botón escribe un proyecto en una carpeta junto a él. Su archivo se queda como está.

Botón en el IDE: **Convertir aplicación basada en archivos en proyecto**

## Más información {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Proyectos y soluciones](../projects.md#file-based-apps)
