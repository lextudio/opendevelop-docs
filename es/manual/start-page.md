# La página de inicio y el menú Ayuda

La **Página de inicio** se abre cuando OpenDevelop se inicia sin una solución o un archivo que abrir. Enumera las soluciones que abrió antes.
El menú **Ayuda** contiene los vínculos a las páginas web del proyecto, la búsqueda de actualizaciones y la ventana Acerca de.

Estas partes se probaron con versiones de prueba de la 6.0.0 en Windows y en macOS (Apple silicon).

## La página de inicio {#the-start-page}

![La página de inicio con cuatro soluciones recientes](../../manual/images/start-page.png)

La página es una pestaña del área de documentos con estas partes:

- Una franja con el logotipo, el nombre del producto, las palabras **The .NET Workbench** y, a la derecha, la versión.
- El cuadro **Elegir proyecto**. Enumera sus soluciones recientes. Cada entrada muestra el nombre, la fecha del último cambio y la ruta. Las soluciones que ya no existen
  en el disco no aparecen.
- Los botones **Abrir solución**, **Nueva solución** y **Abrir repositorio de GitHub...** debajo de la lista. Si ha iniciado sesión en [GitHub](../../manual/github.md), su nombre está junto a ellos.
- La sección **Aprender**. Muestra las primeras [guías paso a paso](walkthroughs.md) que no ha terminado, tantas como quepan en la ventana. Elija una para abrir sus pasos en el panel **Guías paso a paso**, o **Todas las guías** para ver la lista completa. **Ocultar** quita la sección. Para recuperarla, elija **Ayuda > Guías paso a paso** y active **Mostrar en la página de inicio** en la parte inferior del panel.
- Abajo, el aviso de copyright y la indicación de que OpenDevelop se distribuye con la licencia MIT.

### Volver a abrir la página {#open-the-page-again}

Elija **Ver > Mostrar la página de inicio**. Al iniciar, la página solo se abre cuando no se carga nada más. Según el código del programa, una solución o un archivo que
se pasa en la línea de comandos cuenta como cargado, y entonces no hay página de inicio; no lo he probado. No encontré ninguna opción que desactive la página.

### Abrir una solución reciente {#open-a-recent-solution}

Haga clic en el nombre de la solución, o seleccione su entrada y pulse Entrar. La solución se abre y la página de inicio se cierra sola. Si todavía no confía en la carpeta, OpenDevelop pregunta primero si [confía en sus autores](../../manual/workspace-trust.md).

Al hacer clic con el botón derecho en una entrada se abre un menú con dos comandos:

- **Abrir carpeta contenedora en el Explorador** muestra la carpeta de la solución en el administrador de archivos de su sistema.
- **Quitar de la lista de proyectos recientes** saca la entrada de la lista. Los archivos de la solución se conservan.

### Sin probar {#not-tried}

**Abrir carpeta contenedora en el Explorador**, la página después de iniciar sesión en GitHub y la página en Linux.

## El menú Ayuda {#the-help-menu}

El menú tiene estas entradas:

| Entrada | Qué hace |
|---|---|
| Ayuda Contextual (F1) | Atenuada en la prueba, en la que no había nada abierto. No se ha probado en otros casos. |
| Temas de Ayuda (Alt+F1) | Abre `https://github.com/lextudio/OpenDevelop/blob/master/README.md` en el navegador, según la definición del menú. No hice clic en ella. |
| Guías paso a paso | Abre el panel con todas las [guías paso a paso](walkthroughs.md). |
| Web | Una lista de vínculos; vea más abajo. |
| Buscar actualizaciones… | Busca una versión más reciente. Consulte [Instalación](installation.md#updates). |
| Acerca de... | Abre la ventana Acerca de. |

OpenDevelop no tiene un visor de ayuda propio: la entrada **Temas de Ayuda** abre una página web.

### El submenú Web {#the-web-submenu}

Los vínculos son OpenDevelop en GitHub, Documentación, Descargas, Informar de un problema, Contribuir, Avisos de terceros y Patrocinar OpenDevelop, y después
los proyectos en los que se basa OpenDevelop: AvalonEdit, AvalonDock, ILSpy, LibreWPF y SharpDbg. Las entradas y sus direcciones web proceden
de la definición del menú. No las abrí.

### La ventana Acerca de {#the-about-window}

**Ayuda > Acerca de...** abre **Acerca de OpenDevelop**. Su pestaña **Acerca de** dice qué es OpenDevelop y enumera la versión, la versión de .NET,
el sistema operativo, la referencia cultural, si el proceso es de 32 o de 64 bits y la memoria usada. La pestaña **Información de versión** no se abrió.
Debajo de las pestañas muestra la versión y el copyright. Cite esta ventana cuando informe de un problema; consulte
[Solución de problemas](troubleshooting.md).
