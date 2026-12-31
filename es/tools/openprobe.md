# OpenProbe {#openprobe}

OpenProbe genera perfiles de programas de .NET. Es el complemento Profiler de OpenDevelop por sí solo, sin el IDE. Lea primero [Herramientas independientes](README.md) para saber en qué estado está: se compiló y probó solo en macOS con Apple silicon, y todavía no hay nada que descargar.

## Qué puede hacer {#what-you-can-do}

- **Generar perfil de programa:** iniciar un programa, con sus argumentos y directorio de trabajo, y registrarlo desde su primera instrucción. El programa es un ejecutable, un app host o un `.dll` de .NET. Elija la generación de perfiles de **CPU** o de **asignaciones**. El IDE también tiene ahora este comando, en **Analizar > Generador de perfiles**.
- **Asociar a un proceso en ejecución,** para generar perfiles de CPU o de asignaciones.
- Usar un **puerto de diagnóstico** para esperar a un programa que usted mismo inicie.
- Tomar una **instantánea del montón** o un **volcado de memoria** de un proceso.
- Abrir archivos `.nettrace`, `.gcdump` y de volcado, y leerlos con Insights.

## Lo que no tiene {#what-it-does-not-have}

Los comandos que necesitan un proyecto o el depurador están ocultos en OpenProbe. En el IDE, **Profile Selected Tests** es un ejemplo.

## No probado {#not-tried}

- Windows y Linux.
- Esta página no dice de qué programas y runtimes puede generar perfiles. No lo probé para esta página.

## Consulte también {#see-also}

- [Complementos adicionales](../manual/extra-addins.md): el generador de perfiles en el IDE y qué funciona allí.
