---
description: Abra y compile proyectos de C++ y C++/CLI en OpenDevelop en Windows. Qué hay que instalar, cómo comprobarlo y qué significan los mensajes de error.
---

# Proyectos de C++

En Windows, el complemento **C++ Binding** abre y compila proyectos de C++ (`.vcxproj`). Esta página indica qué hay que instalar para ello, cómo lo encuentra OpenDevelop y cómo localizar el fallo cuando un proyecto no se carga o no se compila.

Necesita OpenDevelop 6.0.0 o posterior y el [complemento](extra-addins.md). Los proyectos de C++ no se pueden abrir en macOS ni en Linux.

## Qué necesita {#what-you-need}

| Su solución contiene | Instale con el Instalador de Visual Studio |
|---|---|
| Solo proyectos de C#, Visual Basic o F# | Nada. Basta con el SDK de .NET |
| Un proyecto de C++ | La carga de trabajo **Desarrollo para el escritorio con C++** |
| Un proyecto de C++/CLI (compilado con `/clr`) | La misma carga de trabajo, y el componente individual **Compatibilidad con C++/CLI** para su versión de las herramientas de compilación de C++ |

Tanto Visual Studio como las más pequeñas **Build Tools para Visual Studio** los tienen. OpenDevelop no los incluye. Microsoft ofrece ambos en su [página de descargas](https://visualstudio.microsoft.com/downloads/), cada uno con sus propios [términos de licencia](https://visualstudio.microsoft.com/license-terms/). Las Build Tools bastan por sí solas, también para un proyecto de C# para .NET 11 que use una biblioteca de C++/CLI. Para agregar algo más adelante, consulte [Modificar Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Después elija **Archivo > Nuevo > Solución** y busque `C++`. Las plantillas son **C++ Console Program**, **C++ Static Library** y **C++/CLI Class Library**. El proyecto nuevo se abre con su archivo de código fuente, `main.cpp` o `MyClass.cpp`.

Los archivos de C y C++ reciben sus colores del complemento. Para tener finalización de código y problemas mientras escribe, instale además el componente individual **Herramientas de C++ Clang para Windows**, o LLVM: el complemento usa entonces su servidor de lenguaje `clangd`. Reinicie OpenDevelop después. Sin `clangd` no hay finalización de código, los errores solo aparecen después de compilar, y OpenDevelop no dice por qué.

## Cómo funciona {#how-it-works}

Un archivo `.vcxproj` importa archivos de reglas que solo vienen con las herramientas de compilación de C++. Sin ellos, OpenDevelop ni siquiera puede leer el proyecto. Por eso no se abre, aunque no haya iniciado una compilación.

| Proyecto | Qué lo compila |
|---|---|
| Un proyecto de C++ | `MSBuild.exe` de las herramientas de compilación de C++ |
| Un proyecto .NET que hace referencia a un proyecto de C++, directamente o a través de otros | El mismo `MSBuild.exe`, porque la compilación también lee el proyecto de C++ |
| Todos los demás proyectos .NET, también en la misma solución | El SDK de .NET que eligió en **Herramientas > Opciones > .NET SDK**, o el MSBuild de Visual Studio si [eligió eso](installation.md#build-tools) |

Así que un proyecto de C# que hace referencia a un proyecto de C++ no se compila necesariamente con el SDK de .NET de las opciones. Por el mismo motivo, `dotnet build` falla con él.

OpenDevelop pregunta a `vswhere`, un programa del Instalador de Visual Studio, por las instalaciones de su computadora. De forma predeterminada, toma la más reciente que tenga todo lo que necesita. Una versión final tiene preferencia sobre una versión preliminar. También puede seleccionar una, o una carpeta, en **Herramientas > Opciones > .NET SDK**; consulte [Build Tools en Windows](installation.md#build-tools). El complemento sigue esta elección con OpenDevelop 6.0.1 o posterior.

## Localizar el fallo {#find-the-fault}

Haga estas comprobaciones en este orden. Los comandos son para PowerShell.

### 1. ¿Hay alguna instalación? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Esto muestra las carpetas de todas las instalaciones. Si la lista está vacía, o `vswhere.exe` no existe, no se instaló nada con el Instalador de Visual Studio. No se encuentra una carpeta copiada desde otra computadora.

### 2. ¿Tiene las herramientas de compilación de C++? {#check-the-tools}

Ponga en la primera línea una carpeta de la lista:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Las tres tienen que decir `True` en al menos una instalación. Si no, agregue la carga de trabajo **Desarrollo para el escritorio con C++** en el Instalador de Visual Studio.

### 3. ¿Tiene C++/CLI? {#check-cpp-cli}

Solo para proyectos que se compilan con `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Para otras plataformas, escriba `x86` o `arm64` en lugar de `x64`. La ruta contiene la versión de las herramientas de compilación de C++. Si tiene varias versiones, el archivo se necesita en la que compila su proyecto.

### 4. ¿Se compila el proyecto fuera de OpenDevelop? {#build-outside}

Compile el mismo proyecto con el mismo programa:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

La segunda línea es para un proyecto de C# que hace referencia al proyecto de C++.

- **También falla aquí:** el fallo está en el proyecto o en las herramientas instaladas. El mensaje es el mismo que en cualquier otra herramienta, así que puede buscarlo.
- **Funciona aquí, pero no en OpenDevelop:** [repórtelo](https://github.com/lextudio/OpenDevelop/issues), con el texto del panel **Salida**.

### 5. Después de instalar algo {#after-an-installation}

Cierre la solución y vuelva a abrirla. Si OpenDevelop no había encontrado herramientas antes, las vuelve a buscar, así que no es necesario reiniciarlo. Si ya había encontrado una instalación, sigue usando esa: reinicie OpenDevelop para usar un Visual Studio más reciente que haya instalado después, o [selecciónelo en las opciones](installation.md#build-tools).

## Mensajes {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

No se cargó el proyecto. OpenDevelop no encontró ninguna instalación que tenga el compilador de C++, sus archivos de reglas y `MSBuild.exe`.

1. Instale la carga de trabajo **Desarrollo para el escritorio con C++** con el Instalador de Visual Studio.
2. Vuelva a abrir la solución.
3. Si el mensaje vuelve a aparecer, haga la [primera](#check-the-installation) y la [segunda comprobación](#check-the-tools).

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

Las herramientas de compilación de C++ están, pero falta la parte para `/clr` en la plataforma que compila.

1. En el Instalador de Visual Studio, elija **Modificar** y después **Componentes individuales**.
2. Busque `C++/CLI` y seleccione la compatibilidad para la versión de sus herramientas de compilación de C++.
3. Vuelva a compilar. Si el mensaje vuelve a aparecer, haga la [tercera comprobación](#check-cpp-cli). Fíjese en la versión que aparece en la ruta.

### MSB4278 {#msb4278}

Indica que un archivo importado no existe y parece formar parte de un componente de Visual Studio. El SDK de .NET intentó leer un proyecto de C++. Lo ve cuando usa `dotnet build` con un proyecto de C++, o con un proyecto que haga referencia a uno. Use `MSBuild.exe` como en la [cuarta comprobación](#build-outside).

Si aparece en el propio OpenDevelop, compruebe que tiene la versión 6.0.0 o posterior.

### NETSDK1145 {#netsdk1145}

Indica que falta un paquete del SDK de .NET. Con un proyecto de C++, la razón habitual es la plataforma: sin ella, el proyecto de C++ cuenta como un proyecto para Win32, y el SDK de .NET no tiene ese paquete para él. Indique la plataforma, por ejemplo `-p:Platform=x64`.

OpenDevelop indica la plataforma él mismo. Si ve el mensaje allí, o persiste con una plataforma, busque una segunda razón: Microsoft dice que a menudo se debe a un SDK de .NET más reciente que el de Visual Studio, en proyectos de C++/CLI. Su [página sobre NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) explica qué hacer.

## Qué no funciona {#limits}

- Los proyectos de C++ solo funcionan en Windows.
- No se puede depurar un programa de C++ puro con F5. Ejecútelo con Ctrl+F5. Sí puede depurar la [biblioteca de C++ de un programa de C#](debugging.md#native-code).
- Una solución nueva de C++ puede abrirse con una pestaña que dice que se creó con una versión anterior. No hay nada que actualizar: cierre la pestaña.
- C++/CLI es para bibliotecas. .NET no admite programas de C++/CLI.
- El editor de C# completa los tipos de una biblioteca de C++/CLI después de haberla compilado por primera vez.

Los desarrolladores probaron en Windows un proyecto de C# para .NET 11 con una referencia a un proyecto de C++/CLI, con Build Tools 2026 18.11 y el SDK de .NET 11.0.100, sin Visual Studio. Se compiló, se ejecutó y se detuvo en puntos de interrupción del código de C# con F5, y el editor de C# completó los tipos de la biblioteca. No se probaron versiones anteriores. También compilaron un programa de consola y una biblioteca estática en Debug y Release, ejecutaron el programa e hicieron doble clic en errores del compilador en la **Lista de errores**. Con el complemento de la versión `v6.0.0-rc12`, compilaron el programa de consola en una computadora sin `clangd`: los colores y la **Lista de errores** funcionaron. El resto de esta página, incluido el propio `clangd`, procede del código fuente del complemento. No lo he probado yo.
