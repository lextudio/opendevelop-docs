# OpenDecompile {#opendecompile}

OpenDecompile abre ensamblados de .NET y los muestra como C#. Es el complemento del descompilador de OpenDevelop por sí solo, sin el IDE. Lea primero [Herramientas independientes](README.md) para saber en qué estado está: se compiló y probó solo en macOS con Apple silicon, y todavía no hay nada que descargar. El icono procede de [Project Roma](https://github.com/lextudio/project-roma), que tiene licencia MIT.

## Qué puede hacer {#what-you-can-do}

- Abrir un ensamblado y recorrerlo en el panel **Ensamblados**.
- Buscar en él en el panel **Buscar** y averiguar dónde se usa algo en el panel **Analizar**.
- Leer el código descompilado en el editor.
- Usar los menús **Archivo**, **Ver** y **Ventana** del descompilador.
- Elegir el idioma de la interfaz. Sigue al del sistema, como en el IDE, y tiene los mismos idiomas.

Funciona como ILSpy: los ensamblados son un árbol en un panel propio. En el IDE, en cambio, son proyectos, pero las funciones son las mismas. [Usar OpenDevelop en lugar de ILSpy](../manual/ilspy.md) las describe.

## Lo que no tiene {#what-it-does-not-have}

No hay proyectos, ni compilaciones, ni depurador. El editor de texto está solo para mostrar código.

## No probado {#not-tried}

- Windows y Linux.
- Todo lo que [esa página](../manual/ilspy.md#not-tried) enumera como no probado.
