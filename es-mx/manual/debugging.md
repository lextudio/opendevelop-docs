---
description: Depure un programa de .NET en OpenDevelop. Puntos de interrupción, ejecución paso a paso, variables, inspecciones, asociación a un proceso y perfiles de inicio, con los métodos abreviados.
---

# Depuración

Esta página usa un programa pequeño. Para seguir los pasos, cree una aplicación de consola como en [Su primer proyecto](first-project.md) y reemplace el contenido de `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Aprender C#](walkthroughs/learn-csharp.md), [Su primer programa de consola](walkthroughs/first-console-program.md), [Escribir un programa en TypeScript](walkthroughs/first-node-program.md), [Depuración avanzada](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Detenerse en una línea {#stop-at-a-line}

1. Haga clic en el margen a la izquierda de `total += i;`, o ponga el cursor en la línea y presione F9. Una marca roja muestra el punto de interrupción.
2. Presione F5. El programa se inicia y se detiene antes de ejecutar esa línea.
3. Mire el panel **Variables locales**: `total` es 0 e `i` es 1.
   ![El programa está detenido en el punto de interrupción y el panel muestra las variables](../../manual/images/debugging.png)

4. Presione F10 para ejecutar la línea. `total` pasa a ser 1.
5. Presione F5 para continuar hasta llegar de nuevo al punto de interrupción, o Mayús+F5 para terminar el programa.

## Comandos {#commands}

| Para hacer esto | Comando | Método abreviado |
|---|---|---|
| Iniciar en el depurador | **Depurar > Ejecutar** | F5 |
| Iniciar sin el depurador | **Depurar > Ejecutar sin depurador** | Ctrl+F5 (Alt+F5 en macOS) |
| Poner o quitar un punto de interrupción | **Depurar > Alternar punto de interrupción** | F9 |
| Ejecutar la línea | **Depurar > Paso a paso por procedimientos** | F10 |
| Entrar en el método al que llama | **Depurar > Paso a paso por instrucciones** | F11 |
| Terminar el método y detenerse en el que lo llamó | **Depurar > Paso a paso para salir** | Mayús+F11 |
| Ejecutar hasta el siguiente punto de interrupción | **Depurar > Continuar la depuración** | F5 |
| Detener un programa en ejecución donde está | **Depurar > Interrumpir** | |
| Terminar el programa | **Depurar > Detener el proceso** | Mayús+F5 |
| Terminar la depuración y dejar que el programa siga ejecutándose | **Depurar > Desasociar** | |

Mientras el programa está detenido, el menú contextual del editor también tiene **Ejecutar hasta el cursor** y **Establecer la instrucción actual**.

A partir de la versión 6.0.1, Ctrl+F10 (Cmd+F10 en macOS) ejecuta hasta la línea del cursor mientras se depura. También a partir de la 6.0.1, los documentos en ventanas propias y los grupos de pestañas permanecen donde están cuando la depuración empieza o termina, y el teclado vuelve al documento.

## Puntos de interrupción que hacen más {#breakpoints-that-do-more}

Haga clic derecho en un punto de interrupción para cambiar cuándo se detiene:

- **Condicional**: solo si una expresión es verdadera, como `i == 2`.
- **Recuento de aciertos**: solo cuando se llegó a la línea cierto número de veces. Escriba `5`, `>=5` o `%3` para cada tercera vez.
- **Registrar**: no se detiene, sino que escribe un mensaje en la salida.

El panel **Puntos de interrupción** enumera todos los puntos de interrupción. Ahí puede deshabilitar uno sin perderlo.

## Examinar el programa {#look-at-the-program}

Estos paneles están en el menú **Ver > Depurar**:

| Panel | Muestra |
|---|---|
| **Variables locales** | Las variables del método actual |
| **Inspección** | Las expresiones que usted escribe |
| **Pila de llamadas** | Las llamadas que condujeron a la línea actual; haga doble clic en una para ir a ella |
| **Subprocesos** | Los subprocesos del programa |
| **Consola** | Evalúa una expresión que usted escribe |
| **Módulos cargados** | Los ensamblados que están cargados |

## Elegir qué inicia F5 {#choose-what-f5-starts}

F5 inicia el proyecto de inicio, que se establece con **Proyecto > Establecer como proyecto de inicio**. La lista de la barra de herramientas Depurar tiene los perfiles de su archivo `Properties/launchSettings.json`, que establecen argumentos, variables de entorno y direcciones URL. En un proyecto con varias plataformas de destino, también decide cuál se ejecuta.

Una carpeta que [abre sin una solución](projects.md#open-a-folder) se puede depurar mediante su archivo `.vscode/launch.json`. Probé una configuración `node`: el botón **Ejecutar** de la barra de herramientas inició el programa con sus `args` y se detuvo en un punto de interrupción. Esto necesita Node.js. No se probaron otros tipos de configuración.

## Depurar algo que ya está en ejecución {#debug-something-that-already-runs}

**Depurar > Asociar al proceso** conecta el depurador a un programa de .NET en ejecución. **Depurar > Depurar ejecutable** inicia un programa que no forma parte de la solución. También puede asociarse a un proceso mientras ya depura un programa.

Para terminar la depuración, elija una de estas opciones:

| Comando | Un programa al que se asoció | Un programa que inició OpenDevelop |
|---|---|---|
| **Depurar > Detener el proceso** | Sigue ejecutándose | Termina |
| **Depurar > Desasociar** | Sigue ejecutándose | Sigue ejecutándose |

Ambos actúan sobre todos los programas que depura. Un programa asociado también sigue ejecutándose cuando cierra OpenDevelop. Probé los dos comandos en macOS con aplicaciones de consola, no en Windows ni en Linux, y no probé cerrar OpenDevelop.

**Depurar > Volver a asociar al proceso** asocia de nuevo el depurador al último programa, también cuando este se inició otra vez mientras tanto. Lo probé con una aplicación de consola en macOS.

## Depurar varios programas {#debug-several-programs}

El depurador puede depurar más de un programa a la vez, por ejemplo varios [proyectos de inicio](projects.md#the-startup-project), los servicios de una aplicación de [Aspire](aspire.md) o un proceso al que se asocia mientras depura. Cuando un programa se detiene, los demás también se ponen en pausa, y **Continuar** los reanuda todos. Para que los demás sigan ejecutándose, desactive **Interrumpir todos los programas cuando uno de ellos se detenga** en **Herramientas > Opciones > Depuración**. No probé esta pausa.

Los paneles del depurador, **Continuar** y los comandos de ejecución paso a paso siguen a un solo programa. Para elegirlo, use la lista de procesos de la barra de herramientas Depurar, o haga doble clic en él en la ventana **Procesos**. Si otro programa se detiene mientras examina uno detenido, el IDE lo muestra después de que usted continúe.

**Detener** termina la depuración de todos ellos. Aquellos a los que se asoció siguen ejecutándose.

Probé dos proyectos de inicio y dos servicios de una aplicación de Aspire en macOS con Apple silicon, mediante la automatización del IDE: ambos programas aparecían en la lista, se podía elegir cada uno y **Detener** los terminó. También me asocié a un segundo programa: **Detener** terminó el iniciado, y el asociado siguió ejecutándose. No probé que otro programa se detuviera mientras se examina uno.

## Entrar en un paquete {#step-into-a-package}

El depurador puede abrir el código fuente de un paquete NuGet mediante SourceLink, cuando el paquete registra dónde está su código fuente. El código fuente se descarga cuando entra en el paquete paso a paso o selecciona uno de sus marcos de pila. No probé esto.

## Depurar código que no tiene código fuente {#decompiled-code}

Puede depurar una biblioteca sin su código fuente. OpenDevelop la descompila a C#.

1. Ponga el programa en pausa, por ejemplo en un punto de interrupción.
2. La ventana **Pila de llamadas** omite los marcos de pila de las bibliotecas. Haga clic derecho en ella y elija **Mostrar código externo**. El marco descompilado en el que se detuvo el programa siempre está en la lista.
3. Haga doble clic en un marco de la biblioteca. El archivo descompilado se abre en la instrucción que se ejecuta.
4. Ponga puntos de interrupción en ese archivo, mire las variables locales o avance paso a paso.

La pestaña tiene un candado y **[descompilado]** después del nombre, y la biblioteca aparece en el panel **Proyectos**. Puede leer el código, pero no modificarlo. El programa también se detiene en los puntos de interrupción cuando lo inicia de nuevo. Cuando el depurador encuentra los símbolos y el código fuente originales de la biblioteca, los muestra y no descompila.

También puede hacer clic derecho en una biblioteca en la ventana **Módulos cargados** y elegir **Abrir código descompilado**. Consulte [Leer un ensamblado sin su código fuente](assemblies.md).

**Paso a paso por instrucciones** entra en el código de una biblioteca solo cuando **Usar 'Solo mi código' al ejecutar paso a paso** está desactivada en **Herramientas > Opciones > Depuración**. Está activada de forma predeterminada, y entonces **Paso a paso por instrucciones** se queda en su propio código. Con la opción desactivada, el depurador también se detiene en pequeñas funciones auxiliares de .NET; **Paso a paso para salir** lo lleva de vuelta.

Una biblioteca grande tarda la primera vez que se usa: la biblioteca principal de .NET tardó entre 20 y 25 segundos en mi computadora, y más de dos minutos en una máquina virtual lenta. La barra de estado muestra el progreso, y **Cancelar** lo detiene. En ese caso, el código no está disponible hasta que inicie otra vez la depuración.

Si no se abre ningún código:

- **Descompilar el código sin símbolos al depurar** puede estar desactivada en **Herramientas > Opciones > Descompilador**. En ese caso, la barra de estado lo indica.
- Algunas bibliotecas no tienen una entrada de directorio de depuración, y OpenDevelop no puede crear símbolos para ellas. El panel **Salida** lo indica.

Lo probé en macOS y Linux, y los desarrolladores lo probaron en Windows, con bibliotecas de .NET y Newtonsoft.Json.

## Depurar C# y C++ juntos {#native-code}

En Windows x64, una sola sesión de depuración puede abarcar un programa de C# y las bibliotecas de C++ a las que llama.

1. Compile la biblioteca de C++ con información de depuración y conserve su archivo `.pdb`.
2. Abra las opciones del proyecto de C# con **Proyecto > Opciones del proyecto**. En la página **Depurar**, seleccione **Depurar también el código nativo (C++, en Windows x64)**. Está desactivada de forma predeterminada.
3. Ponga puntos de interrupción en los archivos `.cs` y `.cpp`, y presione F5.

La ventana **Pila de llamadas** muestra entonces las llamadas de ambos lenguajes en una sola lista. Las variables locales y los parámetros de las funciones de C++ se muestran con sus estructuras, y **Paso a paso por instrucciones**, **Paso a paso por procedimientos** y **Paso a paso para salir** pasan de C# a C++ y de regreso.

La opción es la propiedad `EnableUnmanagedDebugging` del proyecto. Para activarla en un solo perfil de inicio, escriba esto en `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Lo que no hace:

- Solo funciona en Windows x64. En otros sistemas, solo se depura el código de C#.
- Es para programas que inicia con F5, no para **Asociar al proceso**.
- Puede ver los valores de las variables de C++, pero no modificarlos. Una inspección solo puede nombrar variables, miembros y elementos, como `a.b->c[1]`.
- Un punto de interrupción en código de C++ no puede tener una condición.
- Hot Reload está desactivado. La salida **Depurar** lo indica.
- El programa termina cuando detiene la depuración. No puede desasociarse de él.
- El código de C++ sin símbolos no tiene código fuente en el que detenerse.

Las bibliotecas de C++/CLI, que se compilan con `/clr`, no necesitan la opción: su código administrado se depura como C#.

Los desarrolladores lo probaron en el IDE en Windows x64, con una versión de prueba de la 6.0.0 y el depurador que incluye. Yo no lo probé.

Para abrir y compilar también la biblioteca de C++ en OpenDevelop, consulte [Proyectos de C++](cpp-projects.md).

## Cambiar el código mientras se ejecuta {#change-code-while-it-runs}

**Depurar > Iniciar Hot Reload** inicia el programa con Hot Reload, si el tipo de proyecto lo admite. Edite el código y después elija **Depurar > Aplicar cambios de Hot Reload**. En **Herramientas > Opciones > Depuración > General** se puede hacer que los cambios se apliquen cada vez que guarda. Hot Reload está desactivado mientras [depura también código de C++](#native-code).

Hot Reload de C# funciona también después de **Depurar > Asociar al proceso** si el programa se inició con la variable de entorno `DOTNET_MODIFIABLE_ASSEMBLIES=debug` y es la compilación que está en la carpeta de salida de su proyecto. Lo probé en macOS con una aplicación de consola: se aplicó un cambio sin guardar. No se ha ejecutado en Linux. Cuando el programa no puede aceptar cambios, por ejemplo porque falta la variable, la salida **Depurar** tiene una línea que empieza con “No Hot Reload:” y da el motivo. Para los contenedores, consulte [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Más ventanas y comandos {#more-debugger-windows}

Probé esta parte en una versión de prueba de la 6.0.0 en macOS con Apple silicon, con una pequeña aplicación de consola, mediante la automatización del IDE. Lo que no probé está indicado. Las pruebas del propio proyecto para estas funciones se ejecutan en Windows y macOS. En Linux solo se comprueba la depuración básica.

**Más ventanas.** **Automático**, **Pilas paralelas**, **Memoria**, **Registros** y **Desensamblado** son nuevas. **Inspección rápida** (Mayús+F9) evalúa una expresión y la sigue mientras avanza paso a paso. En la ventana **Subprocesos** puede congelar subprocesos, cambiar de uno a otro y marcar los que quiera volver a encontrar; no probé las marcas.

- **Tareas** enumera las tareas sin terminar del programa: los métodos `async` que esperan en un `await` y las tareas que ejecuta un subproceso. La lista en la parte superior de **Pilas paralelas** cambia entre subprocesos y tareas.
- **Inspección paralela** muestra los valores de sus expresiones en cada llamada del método actual, en todos los subprocesos.
- **Explorador de seguimiento de pila** acepta un seguimiento de pila que usted pega, por ejemplo de un registro. Haga doble clic en una línea para ir a su código en la solución abierta. Una ruta de otra computadora se relaciona por el nombre del archivo.
- **Árbol visual dinámico** y **Explorador de propiedades dinámicas** muestran los elementos de un programa de WPF en ejecución y sus propiedades. Inicie el programa con Hot Reload. **Seleccionar elemento** le permite hacer clic en un elemento del programa para encontrarlo en el árbol, y ahí puede cambiar un valor local. Mientras el programa está en pausa, no muestran nada nuevo. No probé estas dos ventanas.

  A partir de la 6.0.1, cuando señala el distintivo de Hot Reload en la barra de título del programa en ejecución, muestra dos botones para ellas. **Árbol visual dinámico** trae el IDE al frente con esa ventana, y **Seleccionar elemento** inicia o termina la selección de un elemento.

La ventana **Registros** tiene también los registros vectoriales y los de control de punto flotante: de `V0` a `V31` en ARM64 y de `XMM0` a `XMM15` en x64. Un programa x86 de 32 bits no tiene ninguno. Solo se muestran mientras está seleccionado el marco superior de la pila de llamadas. La información sobre herramientas de un registro vectorial lo interpreta como valores double, float y enteros. Vi de `V0` a `V31` en macOS con Apple silicon; x64 no se probó.

**Programas de consola en el terminal.** Un programa de consola que depura se ejecuta en el panel **Terminal**, donde puede escribir su entrada. El panel permanece al frente mientras depura y después de que termina el programa. Para tener la salida en la salida **Depurar**, desactive **Ejecutar los programas de consola en la ventana Terminal, que recibe su entrada** en **Herramientas > Opciones > Depuración**. Si el programa no se pudo iniciar, pasa al frente la salida **Depurar**, con el motivo. No probé un programa que no se pueda iniciar.

En macOS y Linux, un programa de consola que inicia sin el depurador (Ctrl+F5, en macOS Alt+F5) también se ejecuta en el panel **Terminal**, según la misma opción. En Windows conserva su propia ventana de consola. **Detener el proceso** (Mayús+F5) no está disponible para un programa así: presione Ctrl+C en su pestaña o cierre la pestaña.

**Cambiar un valor.** En la ventana **Variables locales**, dé un nuevo valor a una variable local. Ahí también puede cambiar los miembros y los elementos de matriz de un valor expandido. No se probó cambiarlos en **Inspección**, en **Inspección rápida** ni en la información sobre herramientas.

**Buscar un valor.** **Variables locales**, **Automático** e **Inspección** tienen una barra de búsqueda que busca un nombre, un valor o un tipo, también dentro de los valores expandidos. Está oculta hasta que la necesite: presione Ctrl+F (Cmd+F en macOS) en el panel, o haga clic derecho junto a las filas y elija **Buscar** en el menú. Esc la cierra y vuelve a mostrar todos los valores. **Mostrar valores en hexadecimal**, en el menú contextual de un valor, cambia cómo se muestran todos los números.

**Colecciones.** El visualizador de una lista o una matriz muestra una fila por cada elemento y una columna por cada uno de sus miembros. Puede filtrar y ordenar las filas y exportarlas a un archivo CSV. No lo probé.

**Puntos de interrupción que hacen más.** Haga clic derecho en un punto de interrupción para hacerlo **Temporal**, de modo que se quite en cuanto detenga el programa, para limitarlo a un subproceso o proceso con **Filtro**, o para que deba **Esperar a** otro punto de interrupción. Asigne **Etiquetas** a los puntos de interrupción para agruparlos en la ventana **Puntos de interrupción**. La casilla de un grupo activa o desactiva todos sus puntos de interrupción. **Exportar puntos de interrupción** e **Importar puntos de interrupción** los guardan en un archivo y los vuelven a leer. No probé **Filtro** ni **Esperar a**.

**Moverse por el programa.** **Forzar ejecución hasta el cursor** va a la línea del cursor e ignora los puntos de interrupción del camino. **Mostrar la instrucción siguiente** regresa a la instrucción que se ejecuta a continuación, después de que usted miró otro código. La barra de herramientas **Depurar** enumera los subprocesos y los marcos de pila mientras el programa está en pausa. Solo probé el primero de estos tres.

**Una segunda instancia.** **Depurar > Iniciar nueva instancia**, en el menú contextual de un proyecto, lo inicia otra vez junto a los programas que ya depura.

**Generadores de código fuente.** Un proyecto de generador o analizador con un perfil de inicio `DebugRoslynComponent` se inicia con F5, y la ejecución se detiene en los puntos de interrupción que contiene. No lo probé.

**Puntos de interrupción y ejecución paso a paso.** Un punto de interrupción de función se detiene en un método por su nombre: **Depurar > Nuevo punto de interrupción de función**. Un punto de instantánea registra las variables sin detener el programa, en la ventana **Instantáneas**. **Depurar > Paso a paso por instrucciones específico** enumera las llamadas de la línea, y usted elige en cuál entrar. **Ejecutar hasta aquí** muestra una flecha junto a una línea mientras el programa está en pausa, y un clic lo ejecuta hasta ella. No se probó la opción que mantiene suspendidos los demás subprocesos durante la ejecución paso a paso.

**En el editor.** Mientras el programa está en pausa, los valores de las variables aparecen en pequeñas burbujas de color después de las líneas que las usan: gris azulado para un valor, anaranjado para uno que cambió desde la última parada y verde claro para el tiempo que tardó un paso. Un valor que no cabe en el ancho del editor se acorta o se omite, así que un editor más ancho muestra más. Para desactivar los valores, desmarque **Mostrar los valores de las variables al final de cada línea durante la depuración** en **Herramientas > Opciones > Depuración**.

PerfTips muestra cuánto tardó un paso, y la información sobre datos se puede anclar a su línea. Las cadenas JSON tienen un visualizador que las muestra como un árbol. Los de HTML e imágenes no se probaron.

**Excepciones.** Cuando una excepción detiene el programa, una tarjeta debajo de la línea muestra su tipo y su mensaje, en lugar de un cuadro de diálogo.

**Bibliotecas.** El depurador busca los símbolos originales de una biblioteca en sus carpetas de símbolos y, si usted lo activa, en servidores de símbolos. Muestra el código fuente original antes de recurrir a la [descompilación](#decompiled-code). Lo probé con Newtonsoft.Json. También se muestra el código fuente incrustado en un PDB; eso no se probó.

**Volcados de memoria.** **Depurar > Depurar volcado de memoria** abre un archivo de volcado, para que pueda leer sus subprocesos, pilas y variables. El volcado debe provenir del mismo sistema operativo y la misma arquitectura que el IDE. Abrí un volcado que el runtime de .NET escribió cuando un programa falló (`DOTNET_DbgEnableMiniDump=1`) y otro que guardé en un punto de interrupción con **Depurar > Guardar volcado como**.

**Just My Code.** La opción en **Herramientas > Opciones > Depuración** está activada al principio. Con la opción desactivada, **Paso a paso por instrucciones** entra [en las bibliotecas](#decompiled-code).

## Si el programa no se detiene en un punto de interrupción {#if-a-breakpoint-is-not-hit}

- Compile la configuración Debug. El código de Release está optimizado, así que es posible que una línea ya no exista por separado.
- Compile de nuevo si el código cambió desde la última compilación.
