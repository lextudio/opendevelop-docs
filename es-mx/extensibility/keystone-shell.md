# Keystone Shell: productos creados sobre el host de OpenDevelop {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell es un experimento que recorta OpenDevelop para convertirlo en productos independientes. Un producto es la ventana y el cargador de complementos de OpenDevelop, con su propio nombre e icono, solo las partes del IDE que necesita, y una o varias extensiones. Visual Studio tenía la misma idea en su shell aislado. "Keystone Shell" es un nombre en clave, como el propio Keystone.

Esta página explica cómo funciona y por qué. No explica cómo crear un producto, porque todavía no hay un SDK para ello.

::: warning Estado
El estándar es un borrador y es experimental durante la serie 6.x. Existen tres productos ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) y [OpenProbe](../tools/openprobe.md)), y los compilé y probé solo localmente en macOS con Apple silicon. No hay nada que descargar, y no se han probado Windows ni Linux.
:::

## La idea {#the-idea}

Parte de lo que hace OpenDevelop es útil sin un IDE alrededor: gestionar contenedores, leer una biblioteca compilada, analizar el rendimiento de un programa. En lugar de escribir una segunda aplicación para cada cosa, la extensión que hace el trabajo es la misma que carga el IDE. El producto solo agrega un nombre, un icono y una lista.

De ello se derivan cuatro reglas:

- **Una extensión, dos hogares.** Un producto no contiene código de funciones. Sus funciones están en extensiones que también se cargan en el IDE sin cambios, y una extensión nunca pregunta en qué producto se ejecuta. Pregunta si una capacidad está presente.
- **Solo Keystone.** Las extensiones de un producto usan únicamente la [API de Keystone](concepts.md). El antiguo sistema de complementos expone los elementos internos del host, y un estándar construido sobre él los congelaría.
- **Partes que se activan expresamente.** Un producto muestra las ventanas del host que enumera y nada más. Una parte que agregue un host posterior está desactivada en los productos existentes, así que actualizar el host nunca les agrega menús.
- **Sin estado compartido.** Un producto tiene su propia carpeta de configuración, su propia identidad de instancia única, su propia carpeta temporal y su propio identificador de paquete de macOS. Nunca lee ni escribe la configuración de OpenDevelop, por lo que ambos pueden ejecutarse a la vez.

## Qué es un producto {#what-a-product-is}

Un producto es una carpeta con un archivo `product.json` en la raíz de la aplicación. El host lo lee antes que cualquier otra cosa, incluida la pantalla de presentación. Sin él, el host es OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` es un nombre DNS inverso. De él derivan la carpeta de configuración, la identidad de instancia única y el identificador de paquete, así que nunca cambia.
- `name`, `version`, `publisher` e `icon` se usan en la barra de título, el menú de macOS, los cuadros de mensaje y el cuadro Acerca de. No hay un nombre de reserva: un producto sin él no se compila.
- `extensions` enumera exactamente las extensiones que se cargan. Cualquier otra cosa de la carpeta se ignora.
- `workspace` es el área de trabajo más grande que puede abrir el producto: `none`, `folder` o `solution`. El host todavía no acepta `solution`.
- `updates` es opcional. Sin él, el producto nunca busca actualizaciones y nunca usa la fuente de OpenDevelop.

## Partes {#parts}

Una parte es un componente con nombre de las propias ventanas del host. Un producto nombra partes, nunca rutas de menú ni nombres de clase, así que el host puede mover sus menús y paneles libremente. La primera versión tiene estas:

| Parte | Qué agrega |
|---|---|
| (siempre) | La ventana, la barra de estado y los menús Archivo > Salir, Ver, Ventana y Ayuda > Acerca de |
| `options` | Herramientas > Opciones |
| `themes` | La elección del tema. Sin ella, el producto sigue al sistema |
| `terminal` | El panel Terminal |
| `output` | El panel Salida |
| `editor` | Documentos de texto, y los menús Editar, Formato y Buscar |
| `folders` | Abrir carpeta, la Vista de carpetas y la Confianza del área de trabajo. Necesita `editor` |
| `decompiler` | El explorador de ensamblados y el descompilador del complemento ILSpy, con los propios elementos de menú de ILSpy. Necesita `editor` |

`properties`, `errors`, `projects` y `debugger` también se nombran en el estándar, pero el host aún no las implementa. Un nombre que el host no conoce detiene el inicio con un mensaje.

Un menú sin elementos no se muestra. Un menú al que una extensión de la lista agrega elementos se muestra, aunque sea un menú del host que el producto no tendría de otro modo, como Analizar en OpenProbe.

## Qué carga el host {#what-the-host-loads}

El host carga solo los complementos que hay detrás de las partes y las extensiones enumeradas. Los tres complementos que pertenecen al propio host se filtran por parte. Lo que agregue una extensión es asunto suyo.

Una extensión puede depender de un complemento que pertenece a una parte que el producto omite. El generador de perfiles, por ejemplo, depende del complemento de pruebas unitarias para su comando **Profile Selected Tests**. El host carga entonces la extensión sin ese complemento y omite las referencias a él. Esto se llama una dependencia exonerada. Los comandos que necesitan la parte que falta deben ocultarse.

## Solicitar una parte {#asking-for-a-part}

Una extensión que usa una parte ausente recibe una `ExtensibilityUnavailableException` que nombra la parte. Nunca es un silencio. Para ocultar un comando en un producto que carece de una parte, use la restricción de activación:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Lee el valor de contexto `Shell.AbsentParts`, que enumera las partes que un producto omite. En el IDE están todas las partes, así que el comando se muestra como antes. `ShellPart` es API propia de OpenDevelop, sin equivalente en el modelo de extensibilidad de Visual Studio, por lo que es experimental y lleva el diagnóstico `ODEXT003`.

## Por qué son grandes {#why-they-are-big}

Un producto compilado hasta ahora ocupa de 180 a 200 MB descomprimido y unos 50 MB comprimido. De eso, unos 24 MB son el runtime de .NET que incluye el producto. El propio OpenDevelop ocupa 922 MB.

| Aplicación | Partes | Descomprimido | Comprimido |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` y el generador de perfiles | 180 MB | 48 MB |

Son compilaciones de macOS para Apple silicon a partir de una compilación Debug del host. La mayor parte del ahorro proviene de lo que nunca se carga: .NET carga un ensamblado solo cuando se compila un método que lo usa, así que un host sin proyectos no necesita Roslyn, MSBuild ni NuGet, siempre que ninguna ruta de inicio los toque. No se recorta nada dentro de los ensamblados. El host busca los tipos por su nombre a partir de manifiestos y XAML, así que el enlazador de IL y Native AOT no son aplicables.

## Lo que falta por hacer {#what-is-not-done}

- Windows y Linux. El script de empaquetado está escrito para ellos, pero no se ha ejecutado allí.
- Un SDK para productos: un tipo de proyecto con comprobaciones de compilación, F5, empaquetado y una comprobación de conformidad. Hoy un producto se empaqueta con un script del repositorio de OpenDevelop.
- Las partes que el estándar solo nombra.
- Ninguna versión publicada compila un producto, y el esquema no está congelado. Lo estará después de que se haya creado sobre él un segundo producto distinto.

## Consulte también {#see-also}

- [Cómo funcionan las extensiones](concepts.md)
- [Herramientas independientes](../tools/README.md): qué hacen los tres productos.
- La nota de diseño [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) del repositorio de OpenDevelop, que es el texto autorizado.
