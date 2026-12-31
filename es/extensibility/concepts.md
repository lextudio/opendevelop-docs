# Cómo funcionan las extensiones

Cinco ideas explican la mayor parte de la API.

## 1. Las contribuciones se declaran, no se registran {#1-contributions-are-declared-not-registered}

Una extensión consta de clases y propiedades estáticas marcadas con `[Contribution]`: comandos, ventanas de herramientas, configuración, etc. Exactamente una clase deriva de `Extension` y describe la extensión en su conjunto:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

El primer argumento es la identidad de la extensión. Manténgalo igual en todas las versiones, porque OpenDevelop lo usa para reconocer las actualizaciones.

La compilación lee las configuraciones y las escribe en el manifiesto `.addin`. Por tanto, OpenDevelop puede mostrar sus elementos de menú sin cargar su código. Esto tiene una consecuencia: una configuración se evalúa en tiempo de compilación, así que no debe depender de nada que solo se conozca en tiempo de ejecución.

## 2. Una extensión se ejecuta en su propio proceso {#2-an-extension-runs-in-its-own-process}

De forma predeterminada, OpenDevelop inicia su extensión en un proceso independiente cuando se usa por primera vez una de sus contribuciones. Si la extensión falla, el IDE sigue funcionando.

Establezca `RequiresInProcessHosting = true` en la `ExtensionConfiguration` solo si necesita algo que funciona únicamente en el proceso del IDE, como un tipo de proyecto o una vista de diseñador. En ese caso renuncia a esa protección.

La API es la misma en ambos casos.

## 3. Todo es asincrónico {#3-everything-is-asynchronous}

Cada llamada al IDE devuelve un `Task` y acepta un `CancellationToken` como último parámetro. Su código se ejecuta en un subproceso en segundo plano y nunca en el subproceso de la interfaz de usuario del IDE.

- Pase el token que recibió.
- No bloquee con `.Result` ni `.Wait()`.

## 4. Se obtienen instantáneas y se cambian las cosas por lotes {#4-you-get-snapshots-and-you-change-things-in-batches}

La API nunca le entrega un objeto vivo del IDE. Usted lee una *instantánea*, una copia inmutable de un documento o un proyecto en un momento dado. Para cambiar algo, envía un *lote* que hace referencia a la instantánea:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Si el usuario escribió algo después de que usted tomara la instantánea, el lote falla por completo y no cambia nada. Compruebe `response.Succeeded`, tome una nueva instantánea e inténtelo de nuevo si tiene sentido.

## 5. Las restricciones son datos {#5-constraints-are-data}

`EnabledWhen` y `VisibleWhen` deciden cuándo está disponible un comando. Son descripciones que evalúa el propio IDE, no código suyo, así que no es necesario cargar su extensión:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combine las restricciones con `&`, `|` y `!`. `ClientContextKey` enumera los valores que puede comprobar.

## Las áreas de la API {#the-areas-of-the-api}

Dentro de una contribución, `Extensibility` conduce a estas áreas:

| Área | Úsela para |
|---|---|
| `Shell()` | Preguntas, cuadros de diálogo, selectores de archivos, progreso, el portapapeles y ventanas de herramientas |
| `Documents()` | Abrir, guardar y cerrar archivos, y eventos de documentos |
| `Editor()` | El texto, la selección y las opciones de los editores abiertos, y las ediciones |
| `Workspaces()` | [La solución y sus proyectos](projects.md) |
| `Views()` | Canales del panel Salida |
| `Languages()` | Diagnósticos y servidores de lenguaje |
| `Settings()` | Leer y escribir la configuración |
| `Configuration()` | Datos que su extensión almacena para sí misma |

## Sus propios servicios {#your-own-services}

Invalide `InitializeServices` en la clase `Extension` para registrar servicios. Las contribuciones los reciben a través de sus constructores:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versiones {#versions}

La API tiene una versión propia, la *versión del contrato*, que es independiente de la versión de OpenDevelop. Una nueva versión secundaria solo agrega elementos a la API. Una nueva versión principal puede quitar o cambiar partes de ella. Una extensión se ejecuta en cualquier OpenDevelop con la misma versión principal y al menos la versión secundaria con la que se compiló. En caso contrario, OpenDevelop la deshabilita e indica al usuario el motivo. Por tanto, compile contra el OpenDevelop más antiguo que quiera admitir.

Esta promesa no cubre:

- la [API experimental](#experimental-api) que se describe más adelante
- las propias clases del IDE, como la que nombra una `HostContribution`. Son para extensiones con `RequiresInProcessHosting` y pueden cambiar en cada versión de OpenDevelop.
- nombres que usted escribe como texto: las rutas de `CommandPlacement.AtPath` y recursos de imagen como `Icons.16x16.FindIcon`. Use `CommandPlacement.KnownPlacements` e `ImageMoniker.KnownValues` siempre que pueda.

### API experimental {#experimental-api}

Algunos tipos y miembros no tienen ninguna promesa de compatibilidad. El compilador informa de un error cuando los usa, y la [referencia de la API](../../extensibility/reference/README.md) los muestra con la marca **Experimental**:

| Error | Qué marca |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, que agrega diseñadores visuales. Solo los propios diseñadores de OpenDevelop lo usan, porque su forma aún cambia. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` y algunos otros miembros, que el propio IDE implementa y llama. Las extensiones no los necesitan. |
| `ODEXT003` | API propia de OpenDevelop, para la que VisualStudio.Extensibility no tiene nada parecido. Su forma aún no está fijada. |

Pueden cambiar o desaparecer en cualquier versión, incluidas las secundarias. Si quiere publicar un diseñador, [abra una incidencia](https://github.com/lextudio/OpenDevelop/issues) y díganos qué necesita.
