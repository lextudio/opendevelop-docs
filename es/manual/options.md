# La ventana Opciones

**Herramientas > Opciones** abre la ventana con la configuración de OpenDevelop. Un árbol a la izquierda enumera las páginas, agrupadas en categorías, y la página que seleccione se muestra a la derecha. En este manual, **Herramientas > Opciones > Editor de Texto > General** significa: abra la ventana, seleccione **Editor de Texto** y después **General**.

Qué páginas ve depende de su sistema y de los [complementos](addins.md) que tenga. **Ventana de macOS**, por ejemplo, solo está en macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Conocer OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## General {#general}

| Página | Qué establece |
|---|---|
| **Idioma de la interfaz** | El idioma de los menús y las ventanas. A partir de la 6.0.1, cada idioma tiene su propio nombre en la lista. A partir de 6.0.2, un [botón en la fila de menús](installation.md#language-of-the-ide) ofrece la misma elección. |
| **Apariencia** | El estilo visual, la barra de estado y las barras de herramientas, y dónde están las pestañas de los documentos. |
| **Tema del IDE** | El tema claro, oscuro o azul de las ventanas. Consulte [Fuentes, colores y temas](appearance.md). |
| **Teclado** | Los métodos abreviados y, a partir de la 6.0.1, el esquema de teclado. Consulte [Métodos abreviados de teclado](shortcuts.md). |
| **Proyectos y Soluciones** | Cómo se compilan los proyectos. Consulte [Compilar](building.md#build-options). |
| **.NET SDK** | El SDK que compila, depura y prueba sus proyectos. Consulte [Instalar OpenDevelop](installation.md#choose-the-net-sdk). |
| **Cargar/Guardar** | La carga de los datos de usuario, la detección de cambios hechos fuera del IDE, la codificación de archivos predeterminada y si los archivos eliminados van a la [papelera de reciclaje](projects.md#delete). |
| **Ventana de Salida** | El formato, el ajuste de línea y la fuente del panel **Salida**. |
| **Lista de tareas** | Las etiquetas de comentario que recoge el panel **Lista de tareas**. |
| **Actualizaciones** | La búsqueda de versiones más recientes. Consulte [Instalar OpenDevelop](installation.md#updates). |

Un **Idioma de la interfaz** nuevo se aplica sin reiniciar a la barra de menús, los títulos de los paneles, la barra de estado, el explorador de ensamblados y el panel **Chat**. Cambié entre inglés, chino simplificado y japonés en macOS. Algunos textos conservan el idioma antiguo hasta que reinicie, como el mensaje de Modo restringido que ya se muestra en la barra de estado y el total del panel **Pruebas unitarias**.

**Ventana de macOS** y **Terminal** se describen en [Fuentes, colores y temas](appearance.md). La categoría tiene además **Características en vista previa**.

## Codificación {#coding}

**Generación de código**, **Editar Encabezados Estándar** y **Plantillas de código**. Las plantillas se describen en [Editar código](editor.md#code-templates).

## Editor de Texto {#text-editor}

**Completación de Código**, **General**, **Marcadores y Reglas** y **Comportamiento** se describen en [Editar código](editor.md#display-options). **Tema de sintaxis** y **Resaltado de texto** se describen en [Fuentes, colores y temas](appearance.md). La categoría tiene además **Fuentes y colores**, **Opciones XML**, **Esquemas XML** y **Editor WPF**.

## Herramientas {#tools}

**Firma de iOS**, **Firma de Android** y **Firma de Windows** guardan sus equipos, claves y certificados. Consulte [Publicar un programa](publishing.md#signing) y [Firmar una aplicación para iOS](ios-apps.md#sign-the-app).

**Herramientas externas** enumera los programas que inicia desde OpenDevelop. **Referencias de servicio** establece la ruta de la herramienta que crea referencias de servicio. **Pruebas unitarias** tiene las opciones del [panel Pruebas unitarias](unit-testing.md).

## Administración de paquetes {#package-management}

**General** y **Orígenes de paquetes**. Consulte [Compilar](building.md#packages).

## Complementos {#addins}

**General** y **Repositorios de confianza**. Consulte [Complementos](addins.md).

## Depuración {#debugging}

**General** puede aplicar los cambios de Recarga activa cada vez que guarda; consulte [Depuración](debugging.md#change-code-while-it-runs). La categoría tiene además **Símbolos**.

## Diseñadores y control de versiones {#designers-and-version-control}

**Diseñador de Windows Forms** tiene las páginas **General**, **Opciones de rejilla** y **Modelo de Localización**. **Superficie del diseñador** tiene las opciones del diseñador de WPF, y **Git AddIn** las de los comandos de Git. Consulte [Diseñadores visuales](designers.md) y [Git](git.md).
