# Leer un ensamblado sin su código fuente {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop muestra un programa o una biblioteca .NET compilados como código C#. Úselo para ver cómo funciona una biblioteca que usa, o para examinar un programa que ha compilado. El descompilador es el motor de [ILSpy](https://github.com/icsharpcode/ILSpy).

Un ensamblado se abre como un proyecto de solo lectura en el panel **Proyectos**. El panel **Ensamblados** de las versiones anteriores ya no existe. Para más funciones del descompilador, como **Analizar**, las tablas de metadatos y la comparación, consulte [Usar OpenDevelop en lugar de ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Mirar dentro de código sin su fuente](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Abrir un ensamblado {#open-an-assembly}

1. Elija **Archivo > Abrir > Ensamblado...**.
2. Seleccione uno o varios archivos `.dll` o `.exe`, un paquete NuGet (`.nupkg`) o un programa publicado como un solo archivo.

No necesita ninguna solución para esto. Si hay una abierta, el ensamblado aparece junto a sus proyectos.

Un paquete puede contener la misma biblioteca para varias versiones de .NET. OpenDevelop pregunta entonces qué **Ensamblados para abrir**, y ya aparece seleccionado el de la versión de .NET más reciente. Si abre dos de ellos, ambos tienen el mismo nombre en el panel **Proyectos**; las primeras líneas de cada archivo indican de cuál procede.

### Otras formas de abrirlos {#other-ways-in}

- **Archivo > Abrir > Abrir desde un proceso en ejecución...** enumera los programas .NET que se ejecutan con su cuenta. Seleccione uno para ver sus ensamblados y, después, agregue los que quiera, o elija **Agregar ensamblado de entrada**.
- **Archivo > Abrir > Abrir ensamblado desde el GAC...** solo está en Windows.
- **Ir a definición** en un tipo o miembro de una biblioteca abre su código cuando no hay código fuente.
- Mientras depura, abra un marco que no tenga código fuente. Consulte [Depurar código que no tiene código fuente](debugging.md#decompiled-code).

Los ensamblados que abrió usted mismo se vuelven a abrir en el siguiente inicio. Los que OpenDevelop abrió para una definición, no. Para cerrar uno, haga clic con el botón derecho en él en el panel **Proyectos** y elija **Cerrar**.

## Encontrar un tipo o un miembro {#find-a-type}

Expanda el ensamblado en el panel **Proyectos** para ver sus espacios de nombres. Expanda un espacio de nombres para ver sus tipos, y un tipo para ver sus miembros. Un tipo tiene además **Tipos base** y, si otros tipos pueden derivar de él, **Tipos derivados**.

- Haga clic una vez en un tipo o miembro para ver qué archivo contiene su código. La carpeta **Código fuente** se abre y un recuadro marca el archivo. El elemento en el que hizo clic sigue seleccionado y no se abre ningún archivo.
- Haga doble clic en un tipo o miembro para abrir su código en la línea correcta.
- Haga clic con el botón derecho en él y elija **Mostrar en el código fuente** para ir al archivo en el panel. El mismo menú tiene **Analizar**, **Descompilar en una pestaña nueva** y **Guardar código...**.

La carpeta **Código fuente** tiene todos los archivos de C# del ensamblado, uno por cada tipo, y al principio está cerrada. El archivo que tiene en el editor también aparece marcado allí.

<a id="the-toolbar"></a>

## Leer el código {#read-the-code}

Abra un tipo, o un archivo de **Código fuente**. Su pestaña tiene un candado y **[decompiled]** después del nombre. Puede leer y copiar el código, pero no cambiarlo.

Las primeras líneas indican de dónde procede el código: el ensamblado y su versión, el archivo o el paquete, y las versiones del motor del descompilador y de OpenDevelop. Cuando el ensamblado tiene un PDB, las variables locales conservan los nombres de su código fuente.

- **Ir a definición** y **Buscar referencias** funcionan como en su propio código. **Buscar referencias** también va entre su código y un ensamblado abierto, en ambos sentidos.
- **Buscar símbolos base** y **Buscar símbolos derivados** enumeran los tipos por encima y por debajo de un tipo.
- **Buscar en Microsoft Docs...** abre la documentación de un tipo o miembro de .NET en su navegador web.
- **Mostrar IL** abre el [IL](ilspy.md#read-il) de un tipo o un método.

Estos elementos están en el menú que abre un clic con el botón derecho en un nombre. La primera vez, el menú puede carecer de **Ir a definición**, **Buscar referencias** y los dos siguientes, porque OpenDevelop todavía está buscando el nombre. Vuelva a abrir el menú.

## Guardarlo como proyecto {#save-as-a-project}

Haga clic con el botón derecho en el ensamblado en el panel **Proyectos**, elija **Guardar como proyecto de C#...** y seleccione una carpeta. OpenDevelop crea en ella una carpeta con el nombre del ensamblado. Si esa carpeta existe y no está vacía, no se guarda nada. Para guardar varios ensamblados juntos, selecciónelos y elija **Guardar como solución...**.

Un mensaje indica cuántas partes no se pudieron descompilar. Los recursos también se guardan, y el XAML compilado vuelve a ser archivos `.xaml`.

El código guardado es un punto de partida, y puede no compilar sin cambios. El proyecto de una biblioteca .NET Standard puede hacer referencia a archivos del runtime de .NET de su computadora. Si no compila, sustituya esas referencias por los paquetes NuGet que usa la biblioteca.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Opciones {#options}

**Herramientas > Opciones > Descompilador** establece la versión de C# y el estilo del código. Después de **Aceptar**, los ensamblados abiertos se vuelven a descompilar. Consulte [las opciones del descompilador](ilspy.md#options).

Desmarque **Descompilar el código sin símbolos al depurar** si no quiere código descompilado durante una sesión de depuración.

## Lo probado y lo no probado {#tried-and-not-tried}

Probé estos pasos en macOS y Linux con Newtonsoft.Json, Serilog, las bibliotecas de .NET y programas míos, sobre todo mediante la automatización del IDE. En Windows, los desarrolladores probaron a abrir desde el GAC y desde un proceso en ejecución.

Probé los tipos y miembros en el panel **Proyectos** con Newtonsoft.Json en una versión de prueba de 6.0.0 en macOS, mediante la automatización, no con un mouse real.
