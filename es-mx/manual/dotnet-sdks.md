# El runtime de .NET y el SDK de .NET

OpenDevelop usa .NET en dos funciones distintas. Esta página las explica para que sepa de qué instalación procede un problema. Para elegir un SDK, consulte [Instalar OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Abrir un proyecto que ya tiene](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## El runtime ejecuta el IDE {#the-runtime-runs-the-ide}

OpenDevelop es en sí un programa .NET. Necesita el runtime de .NET 11 y elige ese runtime cuando se inicia. Esta elección solo decide cómo se ejecuta el IDE. No decide cómo se compilan sus proyectos.

## El SDK compila sus proyectos {#the-sdk-builds-your-projects}

Restaurar, compilar, ejecutar, depurar y probar usan el SDK seleccionado en **Herramientas > Opciones > General > .NET SDK**. Si no seleccionó ninguno, OpenDevelop usa el SDK de la instalación de .NET con la que se inició.

OpenDevelop no busca otro SDK cuando falla una compilación. Si un proyecto necesita un SDK más reciente, selecciónelo en las opciones; es el único lugar donde se hace la elección. Las variables de entorno como `DOTNET_ROOT` tampoco lo sustituyen.

## Por qué se mantienen separados {#why-the-two-are-kept-apart}

Una compilación usa un solo SDK de principio a fin. Cuando se mezclan partes de dos instalaciones en una compilación, MSBuild puede fallar con errores que no apuntan en absoluto a la causa, como `MSB4018` o `MSB4216`. Limitar la compilación al SDK seleccionado lo evita, y hace que una compilación en OpenDevelop se comporte como `dotnet build` con el mismo SDK.
