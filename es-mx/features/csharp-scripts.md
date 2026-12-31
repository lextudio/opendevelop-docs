---
title: 'Ejecutar y depurar un solo archivo de C# sin proyecto'
description: Abra un archivo .cs, presione F5 y se ejecuta con puntos de interrupción. Sin necesidad de proyecto. Con las ventanas de C# Interactive y F# Interactive, en Windows, macOS y Linux.
---

# Archivos de C# sin proyecto

Para una herramienta pequeña o una prueba rápida no necesita ni solución ni proyecto. Abra un archivo `.cs` en OpenDevelop y presione F5. El programa se inicia y se detiene en sus puntos de interrupción.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Esta página trata de la versión 6.0.0 y posteriores.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [C# en un solo archivo](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Ejecutar y depurar un archivo {#run}

Abra la carpeta del archivo y, después, el archivo.

| Para hacer esto | Presione |
|---|---|
| Depurar el archivo, con puntos de interrupción y variables | F5 |
| Ejecutarlo en el panel **Terminal** | Ctrl+F5 (Alt+F5 en macOS) |

El archivo necesita instrucciones de nivel superior o un método `Main` estático, y no puede haber ningún proyecto de C# en su carpeta ni en una superior. Se ejecuta como `dotnet run` ejecuta un archivo, por lo que necesita el SDK de .NET 10 o posterior.

### Pasarle argumentos {#arguments}

Elija **Depurar > Configuración de inicio de aplicación basada en archivo**. OpenDevelop escribe un archivo junto a su programa, como `hello.run.json` para `hello.cs`, y lo abre. Ponga los argumentos en `commandLineArgs`. Tanto F5 como Ctrl+F5 los usan, y `dotnet run` también.

### Sin una carpeta {#no-folder}

Sin una carpeta abierta, o mientras hay una solución abierta, haga clic con el botón derecho en el editor y elija **Depurar aplicación basada en archivo** o **Ejecutar aplicación basada en archivo**.

## Probar unas líneas {#interactive}

**Ver > C# Interactive** y **Ver > F# Interactive** abren una ventana que ejecuta el código a medida que lo escribe. También puede quedarse en su archivo: presione **Alt+Entrar** y la línea del cursor se ejecuta en la ventana. Vuelva a presionarlo para la línea siguiente.

```text
> var a = 20;
> a + 1
21
```

[C# y F# Interactive](../manual/interactive.md) tiene los comandos.

## Cuál usar {#choose}

| Si quiere | Use |
|---|---|
| Probar una expresión o unas líneas | C# Interactive o F# Interactive |
| Escribir un programa pequeño y detenerse en puntos de interrupción | Un archivo `.cs` y F5 |
| Trabajar con varios archivos, pruebas o una interfaz de usuario | [Un proyecto](../manual/first-project.md) |

Cuando un archivo se queda pequeño, elija **Compilar > Convertir aplicación basada en archivo en proyecto**. OpenDevelop escribe un proyecto en una carpeta junto al archivo y conserva el archivo.

## Conviene saber {#good-to-know}

- C# Interactive no conoce su proyecto ni sus paquetes.
- F# tiene la ventana interactiva, pero un único archivo de F# no se inicia con F5.
- Probé el programa anterior con un punto de interrupción y un argumento, y las dos ventanas interactivas, en macOS con Apple silicon, mediante la automatización del IDE. No probé Windows ni Linux.

[Aplicaciones de C# basadas en archivos](../manual/projects.md#file-based-apps), en el manual, tiene los detalles. Siguiente paso: [instalar OpenDevelop](../manual/installation.md).
