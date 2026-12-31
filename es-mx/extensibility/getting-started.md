# Introducción

Esta guía crea una extensión con un comando, la ejecuta y muestra adónde ir después.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Escriba un complemento sencillo](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Antes de empezar {#before-you-start}

Necesita:

- OpenDevelop 6.0.0 o posterior, que contiene la API y las herramientas de compilación para ella;
- el SDK de .NET 11.

No necesita el código fuente de OpenDevelop.

## Crear el proyecto {#create-the-project}

En OpenDevelop, elija **Archivo > Nuevo > Solución** y seleccione la plantilla **OpenDevelop Extension**. Crea tres archivos:

| Archivo | Finalidad |
|---|---|
| El archivo de proyecto | Establece `OpenDevelopUseExtensibility` y busca el OpenDevelop instalado contra el que compilar |
| `ExtensionEntryPoint.cs` | Da nombre a la extensión, su versión y su editor |
| `HelloCommand.cs` | Un comando del menú **Herramientas** |

También puede empezar a partir de una copia del ejemplo [HelloCommand](../../extensibility/samples/HelloCommand). Los ejemplos guardan su configuración de proyecto compartida en [Directory.Build.props](../../extensibility/samples/Directory.Build.props), así que copie también ese archivo.

## Examinar el comando {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` indica a la compilación que esta clase agrega algo al IDE.
- `CommandConfiguration` indica cómo se llama el comando y dónde aparece.
- `ExecuteCommandAsync` se ejecuta cuando el usuario elige el comando.
- `Extensibility` es la vía de acceso a todas las partes de la API. `Shell()` es una de sus áreas.

No hay ningún manifiesto que escribir. La compilación crea el archivo `.addin` a partir de sus clases `[Contribution]`.

## Ejecutarlo y depurarlo {#run-and-debug-it}

Presione **F5** en OpenDevelop. Se inicia un segundo OpenDevelop con su extensión cargada y una configuración propia, de modo que su configuración habitual no se ve afectada. Elija **Herramientas > Say Hello**; el comando de la plantilla tiene un nombre similar.

Sin el IDE, compile el proyecto e inicie OpenDevelop con la carpeta de salida:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

En Windows y Linux, use la ruta de su propio OpenDevelop.

## Si algo no funciona {#if-something-does-not-work}

| Síntoma | Causa |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop no está en la ubicación predeterminada. Establezca `OPENDEVELOP_APP_PATH` en su ejecutable. |
| La compilación encuentra OpenDevelop, pero no `OpenDevelop.Extensibility` | Ese OpenDevelop es demasiado antiguo. Instale 6.0.0 o posterior. |
| El comando no aparece en el menú | La clase no tiene el atributo `[Contribution]`, o su configuración no tiene ubicación. |

## A continuación {#next}

Lea [Cómo funcionan las extensiones](concepts.md) y, después, la guía de la parte que necesite.
