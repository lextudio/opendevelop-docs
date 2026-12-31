# Extensibilidad

Documentación y ejemplos de `OpenDevelop.Extensibility`, la API para escribir complementos para [OpenDevelop](https://github.com/lextudio/OpenDevelop).

La API es asincrónica en su totalidad y, de forma predeterminada, una extensión se ejecuta en su propio proceso, por lo que no puede hacer que el IDE falle ni que se quede bloqueado. Su diseño sigue el modelo VisualStudio.Extensibility de Microsoft, pero es una API independiente: [Si viene de Visual Studio](from-visual-studio.md) explica las diferencias.

La API está disponible a partir de OpenDevelop 6.0.0. Esa versión también declara obsoleta la API del árbol de complementos heredada de SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` y otras). Si tiene un complemento de ese tipo, lea [Pasar de la API del árbol de complementos](from-addin-tree.md).

## Guías {#guides}

### Tutorial {#tutorial}

- [Introducción](getting-started.md): cree, ejecute y depure su primera extensión.

### Guías prácticas {#how-to-guides}

- [Comandos](commands.md): menús, barras de herramientas, métodos abreviados y contexto.
- [La solución y sus proyectos](projects.md): leer y cambiar la solución, compilar y ejecutar.
- [Editor y documentos](editor.md): leer y cambiar texto.
- [Ventanas de herramientas y cuadros de diálogo](tool-windows.md): muestre su propia interfaz de usuario.
- [Configuración](settings.md): opciones que OpenDevelop almacena y muestra por usted.
- [Empaquetado y publicación](publishing.md): publique un paquete `.odaddin`.
- [Pasar de la API del árbol de complementos](from-addin-tree.md): portar un complemento existente de SharpDevelop u OpenDevelop.
- [Si viene de Visual Studio](from-visual-studio.md): nombres y diferencias.

### Explicación {#explanation}

- [Cómo funcionan las extensiones](concepts.md): contribuciones, procesos, instantáneas y restricciones.

### Referencia {#reference}

La [referencia de la API](../../extensibility/reference/README.md) enumera todos los tipos públicos. También cubre áreas que aún no tienen guía, como los servidores de lenguaje, los visualizadores del depurador, los márgenes del editor, las lentes de código, los editores personalizados y las consultas de proyectos.

## Ejemplos {#samples}

| Ejemplo | Muestra |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Un comando del menú Herramientas, una pregunta y una opción de configuración |
| [InsertGuid](../../extensibility/samples/InsertGuid) | La edición del documento activo, un método abreviado y una restricción de habilitación |
| [WordCount](../../extensibility/samples/WordCount) | Una ventana de herramientas con un contexto de datos y un botón |

Compílelos contra un OpenDevelop instalado con el SDK de .NET 11:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Si OpenDevelop no está en su ubicación predeterminada, establezca primero `OPENDEVELOP_APP_PATH` en su ejecutable.
