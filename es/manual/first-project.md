---
description: Cree, compile y ejecute su primera aplicación de consola en C# con OpenDevelop, y abra un proyecto que ya tenga.
---

# Su primer proyecto

En esta página se crea una aplicación de consola, se compila y se ejecuta.

Trata de la versión que se instala. La [versión web](web.md) ejecuta menos tipos de proyectos y tiene [sus propios pasos](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Abrir un proyecto que ya tiene](walkthroughs/open-existing-project.md), [Aprender C#](walkthroughs/learn-csharp.md), [Su primer programa de consola](walkthroughs/first-console-program.md), [Aprender Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Crear el proyecto {#create-the-project}

1. Elija **Archivo > Nuevo > Solución**. Se abre la ventana Nuevo proyecto. Puede tardar un momento en llenarse la lista de
   plantillas.
2. Escriba `console` en el cuadro de búsqueda, seleccione **Aplicación de consola** (Console App) y elija **Siguiente**. Las plantillas proceden del SDK de .NET, así que
   en la lista también están las que haya instalado con `dotnet new install`.
3. Escriba el nombre del proyecto, `HelloWorld`, y elija una ubicación. La solución recibe el mismo nombre si no lo cambia.
4. Deje seleccionada la opción **Crear directorio para la solución** y elija **Crear**.

OpenDevelop crea un archivo de solución, `HelloWorld.slnx`, y una carpeta para el proyecto, y abre la solución. El panel
**Proyectos** muestra su contenido, y `Program.cs` se abre en el editor. Si no es así, haga doble clic en él en ese panel; no he probado este paso en la versión final.

![La nueva solución en el panel Proyectos y Program.cs en el editor](../../manual/images/first-project.png)

Una plantilla puede tener opciones propias, como la plataforma de destino. Están en el segundo paso de la
ventana, junto al nombre. [Tipos de proyecto y lenguajes](templates.md) describe ambos pasos.

## Compilar y ejecutar {#build-and-run}

1. Elija **Generar > Generar Solución** o pulse Ctrl+Shift+B (Cmd+Shift+B en macOS). El panel **Salida** muestra lo que hace la compilación. Si encuentra errores en el código, el panel **Lista de errores** los enumera; haga doble clic en uno para ir a él.
2. Elija **Depurar > Ejecutar sin depurador** o pulse Ctrl+F5 (Alt+F5 en macOS). El programa se inicia.
3. Pulse F5 para ejecutarlo en el depurador. [Depuración](debugging.md) muestra lo que puede hacer ahí.

## Abrir un proyecto que ya tiene {#open-a-project-you-already-have}

Elija **Archivo > Abrir > Proyecto/Solución** y seleccione una solución o un archivo de proyecto.
Los proyectos deben ser [de estilo SDK](projects.md#sdk-style); convierta antes los más antiguos.

Si la carpeta es nueva para OpenDevelop, primero pregunta si confía en ella. Compilar un proyecto, abrir un diseñador o ejecutar un
analizador puede ejecutar código de esa carpeta, así que elija **Confiar en la carpeta** solo si sabe de dónde procede. Si no, elija
**Modo restringido**: puede leer y editar los archivos, con colores básicos, pero no compilar, ejecutar, depurar ni probar.

**Herramientas > Confianza del área de trabajo** muestra las carpetas en las que confía, y permite confiar en la carpeta abierta o retirar la confianza.

Una solución que crea en OpenDevelop es de confianza: creé un proyecto de consola y lo compilé enseguida.

## Agregar a la solución {#add-to-the-solution}

- Un archivo o una carpeta nuevos: haga clic con el botón derecho en el proyecto en el panel **Proyectos** y use su menú **Agregar**.
- Otro proyecto: haga clic con el botón derecho en la solución y elija **Agregar**.
- Un paquete NuGet: elija **Proyecto > Administrar paquetes**.

Si la solución tiene varios proyectos que se pueden ejecutar, seleccione en el panel **Proyectos** el que quiera iniciar y elija
**Proyecto > Establecer como Proyecto de Inicio**.
