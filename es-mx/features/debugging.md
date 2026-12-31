---
title: 'Depurador de C# y .NET gratuito y de código abierto en un IDE'
description: Depure programas .NET en Windows, macOS y Linux con puntos de interrupción condicionales, mensajes de registro, asociación a un proceso, código descompilado y varios programas a la vez.
---

# Depurar programas .NET

OpenDevelop depura programas .NET en Windows, macOS y Linux. Su depurador es [SharpDbg](https://github.com/MattParkerDev/sharpdbg), un proyecto de código abierto de Matt Parker escrito en C#. OpenDevelop usa [una bifurcación](https://github.com/lextudio/sharpdbg) con cambios propios.

![Un programa detenido en un punto de interrupción, con sus variables](../../manual/images/debugging.png)

## Qué puede hacer {#what-you-can-do}

- Detenerse en una línea, solo si se cumple una condición o después de un número de aciertos. Un punto de interrupción también puede escribir un mensaje y no detenerse.
- Ejecutar paso a paso, ejecutar hasta el cursor y establecer la siguiente línea que se va a ejecutar.
- Examinar variables, inspecciones, la pila de llamadas y los subprocesos, y evaluar una expresión.
- Asociarse a un programa .NET que ya se está ejecutando.
- Abrir código descompilado cuando una biblioteca no tiene símbolos.
- Iniciar con los perfiles de `launchSettings.json`.

## Encontrar la herramienta adecuada {#jobs}

| Si quiere | Use |
|---|---|
| Ver los valores mientras lee el código | El programa está en pausa: aparecen después de las líneas que los usan, y un valor cambiado tiene otro color |
| Detenerse solo cuando importe | Un punto de interrupción con una condición, con un recuento de aciertos o que espere a otro punto de interrupción |
| Examinar una biblioteca sin su código fuente | [Código descompilado](decompiler.md), con puntos de interrupción |
| Seguir un programa que ya se ejecuta | **Depurar > Asociar al proceso** |
| Depurar un cliente y su servidor | [Varios proyectos de inicio](../manual/several-projects.md) |
| Averiguar por qué ha fallado un programa | **Depurar > Depurar volcado de memoria** |
| Depurar un solo archivo | [Archivos de C# sin proyecto](csharp-scripts.md) |
| Depurar en un teléfono | [Aplicaciones para Android e iOS](mobile.md) |

Las dos primeras, el volcado de memoria y el código descompilado necesitan la versión 6.0.0 o posterior.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Novedades de la versión 6.0.0 {#new-in-6-0-0}

Probé la mayoría de estas funciones en versiones de prueba de la 6.0.0 en macOS. [Depuración](../manual/debugging.md#more-debugger-windows) indica qué funcionó y qué no. En Linux solo se ha comprobado la depuración básica.

- Depurar varios programas a la vez, como [varios proyectos de inicio](../manual/several-projects.md).
- Detenerse en el código de una página Blazor WebAssembly, en un navegador Chromium.
- Depurar los servicios de una aplicación [Aspire](../manual/aspire.md), con el complemento Aspire.

- Más ventanas del depurador: Automático, Tareas, Pilas en paralelo, Inspección en paralelo, Memoria, Registros, Desensamblado, Inspección rápida y Explorador de seguimientos de la pila.
- El árbol visual activo de un programa de WPF en ejecución.
- Cambiar un valor mientras depura, en las ventanas de variables y en la información sobre herramientas.
- Puntos de interrupción en funciones, temporales y dependientes, grupos de puntos de interrupción, puntos de instantánea, Entrar en específico, Ejecutar hasta clic y Forzar ejecución hasta el cursor.
- Volver a asociarse al último programa con Volver a asociar al proceso.
- Una tarjeta de excepción bajo la línea, PerfTips, información sobre datos anclada y visualizadores para JSON e imágenes.
- Los símbolos y el código fuente originales de una biblioteca, antes que el descompilador.
- Abra un volcado de memoria desde **Depurar > Depurar volcado de memoria**.
- [Depurar código que no tiene código fuente](../manual/debugging.md#decompiled-code): establezca puntos de interrupción y ejecute paso a paso en una biblioteca descompilada.

[Depuración](../manual/debugging.md), en el manual, tiene los comandos y los métodos abreviados.

## No se admite {#not-supported}

Programas para .NET Framework.
