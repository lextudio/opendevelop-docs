# Usar OpenDevelop en lugar de ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) es el descompilador de .NET de código abierto. OpenDevelop tiene su motor y la mayoría de sus funciones dentro del IDE, así que puede estudiar una biblioteca compilada sin otro programa.

Empiece por [Leer un ensamblado sin su código fuente](assemblies.md): explica cómo abrir un ensamblado, leer su código y guardarlo. Esta página trata de las funciones que conoce de ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Mirar dentro de código sin su fuente](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Qué se ha trasladado en la 6.0 {#moved}

Antes de la 6.0, el descompilador de OpenDevelop tenía su propio panel **Ensamblados**. Ahora:

| En ILSpy y antes de la 6.0 | A partir de la 6.0.0 |
|---|---|
| El árbol de ensamblados | El panel **Proyectos**. Cada ensamblado es un proyecto de solo lectura |
| Espacios de nombres, tipos y miembros en el árbol | [Debajo del ensamblado](assemblies.md#find-a-type) en el panel **Proyectos** |
| Tipos base y tipos derivados en el árbol | Debajo de cada tipo. También **Buscar símbolos base** y **Buscar símbolos derivados** en el menú del editor |
| **Metadata**, **Referencias** y **Recursos** | Debajo del ensamblado en el panel **Proyectos** |
| El menú de un ensamblado | El menú del ensamblado en el panel **Proyectos** |
| Los paneles **Buscar** y **Analizar** | Los mismos paneles |

La barra de herramientas del descompilador tiene la búsqueda, las listas de ensamblados, el lenguaje, la versión de C# y **Opciones...**. **Ventana > Aplicar diseño de ventanas > Diseño del descompilador** pone el panel **Buscar** encima del código y el panel **Analizar** debajo.

## Buscar {#search}

Elija el botón de búsqueda de la barra de herramientas del descompilador y escriba un nombre. Un prefijo acota la búsqueda:

| Prefijo | Encuentra |
|---|---|
| `t:` | tipos, por ejemplo `t:JsonConvert` |
| `m:` | miembros |
| `n:` | espacios de nombres |
| `a:` | ensamblados |
| `c:` | constantes |
| `/.../` | nombres que coinciden con una expresión regular |
| `inassembly:` e `innamespace:` | solo en ese ensamblado o espacio de nombres |

Para la última fila no hace falta escribir: haga clic con el botón derecho en el código y elija **Limitar la búsqueda a este ensamblado** o **Limitar la búsqueda a este espacio de nombres**. Un doble clic en un resultado abre el archivo del proyecto en el lugar correcto.

La búsqueda abarca los ensamblados abiertos. Para incluir las bibliotecas que usa un ensamblado, haga clic con el botón derecho en él y elija **Cargar dependencias**.

## Leer IL {#read-il}

Haga clic con el botón derecho en un tipo o método del código y elija **Mostrar IL**. Para un método, **Mostrar IL con C#** pone además las instrucciones de C# entre las instrucciones de IL.

La lista de lenguajes de la barra de herramientas del descompilador tiene también **C#**, **IL** e **IL con C#**. Cuenta para lo que muestra el propio descompilador; los archivos de un proyecto siguen siendo de C#.

## Averiguar dónde se usa algo {#find-where-something-is-used}

Haga clic con el botón derecho en un tipo o miembro del código y elija **Analizar**. El panel **Analizar** muestra grupos como **Used By**, **Uses**, **Implements** e **Implemented By**; cuáles aparecen depende de lo que haya elegido. Abra un grupo para ejecutar su búsqueda. El grupo muestra entonces el número de resultados y el tiempo, como **Used By (3 in 57ms)**. Un grupo que no encuentra nada se queda vacío y no muestra ningún número.

Un doble clic en un resultado abre el código. Para quitar un símbolo del panel, haga clic con el botón derecho en él y elija **Quitar**.

## Metadatos y recursos {#metadata}

Abra el ensamblado en el panel **Proyectos**. **Metadata** tiene los encabezados y las tablas del archivo, y cada uno se abre como una cuadrícula. **Referencias** indica de qué archivo se cargó cada biblioteca. **Recursos** tiene los archivos incrustados.

Un recurso XAML compilado (`.baml`) se abre como XAML, también en macOS y Linux. Allí el SDK de .NET proporciona los ensamblados de referencia de Microsoft para WPF, y puede que los descargue de NuGet la primera vez. Necesita el SDK de .NET, pero no una red: sin los ensamblados de referencia, el XAML se abre igualmente, solo que con más texto que el original.

Para guardar lo que muestra un elemento, haga clic con el botón derecho en él y elija **Save Code...**. Para varias referencias seleccionadas, **Decompile to new tab** las muestra en un solo documento.

**Save Code...** en el menú de un recurso `.baml` guarda el archivo compilado, no el XAML. Guarde el ensamblado como proyecto para obtener archivos `.xaml`.

## Más en el menú de un ensamblado {#assembly-menu}

| Elemento de menú | Qué hace |
|---|---|
| **Comparar con...** | Compara el ensamblado con otro archivo. Para dos ensamblados abiertos, seleccione ambos y elija **Comparar** |
| **Crear diagrama...** | Escribe un diagrama de los tipos como página web |
| **Generar PDB portable** | Escribe símbolos para un ensamblado que no los tiene |
| **Seleccionar PDB...** | Usa el PDB que elija, y las variables locales reciben sus nombres |
| **Establecer plataforma de destino...** y **Restablecer plataforma de destino** | Indica para qué plataforma se buscan las referencias del ensamblado |
| **Extraer todas las entradas del paquete** | Escribe en una carpeta los archivos que hay dentro de un programa de un solo archivo. **Extract package entry** escribe uno |
| **Abrir carpeta contenedora en el Explorador** y **Abrir en terminal** | Van a la carpeta del archivo |
| **Volver a cargar** | Vuelve a leer el archivo, por ejemplo después de compilar |

## Listas de ensamblados y opciones {#toolbar}

Una lista de ensamblados es un conjunto con nombre de ensamblados abiertos. Elija una en la barra de herramientas del descompilador y OpenDevelop cierra los ensamblados que no están en ella. **Administrar listas de ensamblados** agrega y quita listas.

**Opciones...** abre **Herramientas > Opciones** en la página **Descompilador**.

## Opciones del descompilador {#options}

**Herramientas > Opciones > Descompilador** tiene la versión de C# y todos los modificadores del descompilador, en grupos según la versión de C# que introdujo la característica, seguidos de otros grupos. Escriba en el cuadro **Filtro** para encontrar un modificador. **Restablecer valores predeterminados** pone en la página los valores predeterminados del descompilador, y **Aceptar** los guarda. Después de **Aceptar**, los ensamblados abiertos se vuelven a descompilar.

**Herramientas > Opciones > Descompilador > Presentación** tiene:

- **Sangría**: tabulaciones o espacios, el tamaño de tabulación y el tamaño de sangría;
- **Opciones de la vista de descompilación**: información de los símbolos de depuración, los desplazamientos y bytes sin procesar antes de cada instrucción, y los blobs de atributos personalizados decodificados;
- **Opciones de la vista de árbol**: tokens de metadatos, tablas de metadatos vacías y espacios de nombres anidados;
- **Otras opciones**: ordenamiento de los resultados de la búsqueda por idoneidad.

Los números de línea, el ajuste de línea y opciones similares de ILSpy no están. El código descompilado se abre en el editor del IDE, que tiene sus propias opciones.

## Elegir el idioma de la interfaz {#language}

OpenDevelop toma el idioma de su sistema; también puede elegirlo en **Herramientas > Opciones**. Las funciones del descompilador lo siguen. Las traducciones son automáticas, y ningún hablante nativo las ha revisado.

## No probado {#not-tried}

Probé las funciones en macOS y Linux, sobre todo mediante la automatización del IDE. No probados: los botones de las listas de ensamblados y las tablas de metadatos en Windows.

## Consulte también {#see-also}

- [Leer un ensamblado sin su código fuente](assemblies.md)
- [Depurar código que no tiene código fuente](debugging.md#decompiled-code)
