<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Traducir un programa

Guarde los textos de un programa en un archivo propio y tradúzcalos en el Traductor.

Esta es la guía paso a paso **Traducir un programa** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Crear un programa {#create}

Elija Archivo > Nuevo > Solución. En la ventana, elija «Aplicación de consola» (Console App), escriba un nombre y cree la solución.

## 2. Poner los textos en un archivo {#texts}

Haga clic con el botón derecho en el proyecto, elija Agregar > Nuevo elemento y cree un archivo de recursos vacío llamado Text.resx. Ábralo como texto y añada estas líneas encima de \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Después marque este paso como hecho.

## 3. Añadir un idioma {#language}

Cree un segundo archivo de recursos vacío llamado Text.fr.resx. Las letras que preceden a .resx indican el idioma; fr es francés.

Después marque este paso como hecho.

## 4. Traducir {#translate}

Abra Text.fr.resx y elija su pestaña «Traductor». Greeting aparece como «Sin traducir». Selecciónelo, escriba la traducción y guarde el archivo:

```text
Bonjour, {0} !
```

Si omite la parte entre llaves, el Traductor informa de un problema.

Después marque este paso como hecho.

## 5. Usar la traducción {#run}

Sustituya el texto de Program.cs (Program.vb) por estas líneas y pulse F5. El programa saluda en francés:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Sin la línea con CurrentUICulture, un programa sigue el idioma del sistema.

## 6. Seguir aprendiendo {#more}

Un proyecto de traducción muestra los textos de muchos archivos en una sola lista, mantiene iguales los términos y registra quién revisó un texto.

[Abrir el manual](../../../manual/translation-projects.md)

## Más información {#read-more}

- [Translate .resx files](../../../manual/translator.md)
