<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Generar código con una plantilla

Deje que una plantilla T4 escriba código que sería tedioso escribir a mano.

Esta es la guía paso a paso **Generar código con una plantilla** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo. No está en la versión web.

## 1. Crear un programa {#create}

Elija Archivo > Nuevo > Solución. En la ventana, elija "Aplicación de consola" (Console App), escriba un nombre y cree la solución.

## 2. Escribir la plantilla {#template}

Haga clic derecho en el proyecto en el panel "Proyectos" y elija Agregar > Nuevo elemento. Elija "Text Template (.tt)", póngale el nombre Planets.tt y reemplace el texto del archivo con estas líneas:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

El texto entre \<# y #> es código de C# que se ejecuta. Todo lo demás pasa al resultado.

Guarde el archivo y después marque este paso como hecho.

## 3. Ejecutar la plantilla {#process}

El comando ejecuta todas las plantillas de la solución y escribe Planets.cs junto a Planets.tt. Guardar la plantilla hace lo mismo.

Botón en el IDE: **Procesar plantillas T4**

## 4. Usar el código generado {#use}

Reemplace el texto de Program.cs con esta línea y presione F5. El programa muestra Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Agregue un planeta a la plantilla y guárdela, y la clase también lo tendrá. No cambie nunca Planets.cs a mano.

## Más información {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
