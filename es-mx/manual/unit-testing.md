# Pruebas unitarias

El panel **Pruebas unitarias** encuentra las pruebas de su solución, las ejecuta y muestra cuáles han pasado. Está a la izquierda, junto al panel **Proyectos**. Si no está visible, ábralo desde el menú **Ver**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Probar su código](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Usar Microsoft.Testing.Platform {#microsoft-testing-platform}

El panel ejecuta las pruebas mediante [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), el ejecutor de pruebas integrado en el propio proyecto de pruebas. El ejecutor VSTest, más antiguo, no se admite. Eso tiene una consecuencia para las plantillas de proyecto: las plantillas **xUnit Test Project**, **MSTest Test Project** y **NUnit Test Project** del SDK de .NET 10 crean proyectos VSTest. El panel enumera sus pruebas a partir del código fuente, pero no puede ejecutarlas y lo indica, con un vínculo a esta sección.

### Un proyecto nuevo {#a-new-project}

Las plantillas de SDK de .NET más recientes pueden ofrecer el ejecutor adecuado como opción en la ventana Nuevo proyecto, como una opción de xUnit v3 o una opción de ejecutor de pruebas para MSTest y NUnit. Elíjala allí. Las plantillas de .NET 10 no tienen esa opción para xUnit y NUnit, así que cambie el archivo de proyecto después de crear el proyecto.

### Un proyecto VSTest existente {#an-existing-vstest-project}

Cambie el archivo de proyecto de la forma siguiente, y establezca `OutputType` en `Exe` en los tres casos:

- **xUnit:** haga referencia a `xunit.v3` en lugar de `xunit`, y establezca `UseMicrosoftTestingPlatformRunner` en `true`. Quite las referencias a `Microsoft.NET.Test.Sdk` y `xunit.runner.visualstudio`.
- **MSTest:** establezca `EnableMSTestRunner` en `true`.
- **NUnit:** establezca `EnableNUnitRunner` en `true`.

Después compile la solución. El panel recoge el proyecto tras la compilación.

En OpenDevelop 6.0.0 y versiones anteriores, el panel no ve el cambio hasta que cierre la solución y la vuelva a abrir.

## Ejecutar pruebas {#run-tests}

![El panel Pruebas unitarias después de una ejecución correcta](../../manual/images/unit-tests.png)

Compile primero la solución, porque el panel enumera las pruebas de la última compilación. Después use el menú **Analizar > Prueba**:

| Para hacer esto | Comando |
|---|---|
| Ejecutar todas las pruebas de la solución | **Analizar > Prueba > Ejecutar todas las pruebas** |
| Ejecutar las pruebas de un proyecto | **Analizar > Prueba > Ejecutar pruebas en el proyecto actual** |
| Detener una ejecución | **Analizar > Prueba > Detener pruebas** |

Los mismos comandos están en la barra de herramientas del panel. Para ejecutar solo algunas pruebas, haga clic con el botón derecho en un proyecto, una clase o una prueba en el panel y elija **Ejecutar pruebas**.

Un círculo verde es una prueba que ha pasado y uno rojo una que ha fallado. La línea de la parte inferior del panel las cuenta. El panel **Salida**, en su categoría **Pruebas unitarias**, tiene el texto de la ejecución, con una línea para cada prueba.

## Depurar una prueba {#debug-a-test}

Haga clic con el botón derecho en una prueba en el panel y elija **Ejecutar con el depurador**. El depurador se detiene en los puntos de interrupción que haya establecido, como hace con un programa, y en la línea de la prueba en la que falla una aserción. Consulte [Depuración](debugging.md).

## Ir a una prueba {#go-to-a-test}

Haga clic con el botón derecho en una prueba en el panel y elija **Ir a definición** para abrir su código fuente.

## Opciones {#options}

**Herramientas > Opciones > Herramientas > Pruebas unitarias** tiene las opciones del panel.
