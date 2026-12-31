# Plantillas de texto (T4)

Una plantilla T4 es un archivo con la extensión `.tt` que escribe otro archivo: una clase, una lista de constantes, un archivo de texto. El complemento **Text Templating** ejecuta estas plantillas en OpenDevelop. Ejecute todas las plantillas de la solución con **Herramientas > Procesar plantillas T4...**

Estos pasos se probaron en macOS (Apple silicon) con un proyecto de Console App en una versión de prueba de 6.0.0. No probé 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Generar código con una plantilla](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Configurar una plantilla {#set-up-a-template}

El comando solo ejecuta las plantillas cuyo elemento de proyecto nombra un generador. Para obtener una plantilla así, haga clic con el botón derecho en el proyecto en el panel **Proyectos**, elija **Agregar > Nuevo elemento** y seleccione **Text Template (.tt)**. OpenDevelop escribe entonces el generador en el archivo de proyecto. Según el código del programa, **Agregar > Nuevo archivo** no lo hace. No he probado ninguno de los dos.

Escribí las líneas yo, como las escribe Visual Studio:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Sin el elemento `Generator`, el comando omite la plantilla, y el panel **Salida** indica que no tiene una herramienta personalizada. Los generadores son `TextTemplatingFileGenerator`, que ejecuta la plantilla, y `TextTemplatingFilePreprocessor`, que escribe una clase (véase más abajo).

En la prueba, los archivos `.tt` y `.ttinclude` no aparecían en el panel Proyectos, así que ábralos con **Archivo > Abrir**.

A partir de la versión 6.0.1, `$(TargetDir)` y `$(TargetPath)` en una plantilla apuntan a la salida de compilación del proyecto.

## Ejecutar una plantilla {#run-a-template}

La plantilla `Hello.tt` era:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Compilé el proyecto una vez y después elegí **Herramientas > Procesar plantillas T4...** El archivo `Hello.txt` apareció junto a la plantilla con las líneas `Line 1`, `Line 2` y `Line 3`. El texto de registro que OpenDevelop escribe en su consola no tenía ningún error. El archivo de salida empieza con una marca de orden de bytes.

Notas de la prueba:

- El archivo de salida toma la extensión de la directiva `output`. Una plantilla sin esa directiva escribió un archivo `.cs`, la extensión de los archivos de código del proyecto de C#.
- Cuando la plantilla escribió un archivo `.cs`, OpenDevelop lo agregó al archivo de proyecto como un elemento `Compile` con `DependentUpon` de la plantilla y `AutoGen` establecido en `True`, y el archivo apareció en el panel Proyectos.
- Un archivo `.ttinclude` se leyó con `<#@ include file="Common.ttinclude" #>`, y un bloque de características de clase (`<#+ ... #>`) que había en él funcionó: un valor del archivo incluido apareció en la salida.
- El texto `$(ProjectName)` dentro del cuerpo de la plantilla se escribió tal cual. Según el código del programa, los marcadores de posición de proyecto y solución como `$(ProjectDir)` se sustituyen en las rutas de las directivas; solo probé el caso del texto.

## Guardar una plantilla {#saving-a-template}

Abrí `Hello.tt`, cambié `v1` por `v2` y guardé el archivo. `Hello.txt` contenía entonces `v2` sin que volviera a ejecutar el comando.

## Generar una clase que se ejecuta en tiempo de ejecución {#generate-a-class-that-runs-at-run-time}

Con el generador `TextTemplatingFilePreprocessor`, la salida no es el texto sino una clase de C#. Para una plantilla `Pre.tt` escribió `Pre.cs` con el espacio de nombres `T4Demo` y una clase `Pre`, con un método `TransformText()` y una clase base `PreBase`. No compilé ningún programa que la llame.

## Errores en una plantilla {#errors-in-a-template}

Una plantilla con un error de sintaxis (`<# int x = ; #>` en la línea 2) no escribe ningún archivo de salida. Guardar la plantilla puso una entrada en la **Lista de errores**: "Invalid expression term ';'", con el archivo `Broken.tt`, línea 2 y columna 10. La categoría **Herramienta personalizada** del panel **Salida** tenía el mismo mensaje, después de la línea "Custom tool 'TextTemplatingFileGenerator' failed for" y la ruta de la plantilla.

Cuando el error estaba en un archivo incluido (`<#@ include file="Common.ttinclude" #>`), la entrada nombraba `Common.ttinclude` y la línea de ese archivo. Después de corregir el error y guardar de nuevo la plantilla, la entrada desapareció y se escribió el archivo de salida.

## No probado {#not-tried}

- Windows y Linux.
- La plantilla **Text Template (.tt)** de la ventana Nuevo elemento, y los comandos del menú contextual del panel Proyectos para una plantilla.
- Plantillas en Visual Basic, y las directivas `assembly` y `parameter`.
- Una plantilla en un proyecto que no sea una Console App.
