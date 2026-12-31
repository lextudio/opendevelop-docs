---
title: 'Descompilador y depurador de .NET gratuito para Windows, macOS y Linux'
description: Abra una DLL o un paquete NuGet como un proyecto de C# de solo lectura, recorra sus tipos y depure el código descompilado con puntos de interrupción. Gratuito y de código abierto.
---

# Descompilar y depurar una biblioteca .NET

Abra una biblioteca compilada en OpenDevelop y se convierte en un proyecto de C# de solo lectura junto al suyo. La lee con el mismo editor, busca en ella con los mismos comandos y se detiene en ella con el mismo depurador. El descompilador es el motor de [ILSpy](https://github.com/icsharpcode/ILSpy).

![El programa está detenido en un punto de interrupción del código descompilado de Newtonsoft.Json, con sus tipos a la izquierda y las variables abajo](../../features/images/decompiled-debugging.jpg)

Esta página trata de la versión 6.0.0 y posteriores.

## Abrir una DLL como proyecto {#open}

Elija **Archivo > Abrir > Ensamblado...** y seleccione un `.dll`, un `.exe` o un paquete NuGet. No necesita ninguna solución, y no hay nada que exportar ni configurar. El ensamblado aparece en el panel **Proyectos**.

Allí ve sus espacios de nombres, tipos y miembros, con los tipos base y los tipos derivados de cada tipo. Haga doble clic en uno para abrir su código.

[Leer un ensamblado sin su código fuente](../manual/assemblies.md) tiene los pasos.

## Depurar código cuyo código fuente no tiene {#debug}

Cuando su programa se detenga, abra un marco de una biblioteca en la ventana **Pila de llamadas**. OpenDevelop descompila la biblioteca y muestra la instrucción que se está ejecutando. A partir de ahí, funciona como en su propio código:

- Establezca puntos de interrupción en el archivo descompilado. Se volverán a alcanzar la próxima vez que inicie el programa.
- Ejecute paso a paso las instrucciones.
- Examine las variables locales.

Si el depurador encuentra los símbolos y el código fuente originales de la biblioteca, los muestra en su lugar. [Depurar código que no tiene código fuente](../manual/debugging.md#decompiled-code) explica cómo y qué hacer cuando no se abre ningún código.

## Usar el resto del IDE {#in-the-ide}

- **Ir a definición** en un tipo de una biblioteca abre su código.
- **Buscar referencias** va desde su código a un ensamblado abierto, y viceversa.
- **Analizar** muestra dónde se usa un tipo o un miembro.
- **Mostrar IL** abre el IL, también con las instrucciones de C# entre las instrucciones de IL.
- **Guardar como proyecto de C#...** escribe el código en una carpeta.

También están la búsqueda del descompilador, las tablas de metadatos, los recursos y la comparación de dos ensamblados. Si conoce ILSpy, consulte [Usar OpenDevelop en lugar de ILSpy](../manual/ilspy.md).

## Conviene saber {#good-to-know}

- El código se genera a partir del archivo compilado. Puede parecer distinto del código fuente original, y un proyecto guardado puede no compilar sin cambios.
- Una biblioteca grande tarda cuando se depura por primera vez. La biblioteca principal de .NET tardó de 20 a 25 segundos en mi computadora.
- Los programas para .NET Framework se pueden leer, pero no depurar.

Probé esto en macOS y Linux, sobre todo mediante la automatización del IDE, y los desarrolladores probaron la depuración en Windows. Las páginas del manual indican qué no se probó.

Siguiente paso: [instalar OpenDevelop](../manual/installation.md).
