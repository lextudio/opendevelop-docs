# Por qué OpenDevelop pregunta si confía en una carpeta

Cuando abre una solución de una carpeta que es nueva para él, OpenDevelop pregunta si confía en esa carpeta. Esta página explica por qué. Cómo responder está en [Su primer proyecto](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Abrir un proyecto que ya tiene](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Abrir un proyecto puede ejecutar su código {#opening-a-project-can-run-its-code}

Una solución es más que texto. Varias cosas que un IDE hace con ella ejecutan código que venía con la solución:

| Tarea | Ejecuta código de la carpeta porque |
|---|---|
| Restaurar y compilar | MSBuild ejecuta los destinos y las tareas que nombran los archivos de proyecto |
| Análisis de código | Los analizadores de Roslyn y los generadores de código fuente se cargan en el IDE |
| Ejecutar, depurar y probar | Se inician el programa y sus pruebas |
| Diseñadores | La vista de diseño carga los ensamblados del proyecto y ejecuta los constructores de sus controles |
| Servicios de lenguaje | La finalización y los errores necesitan las referencias, lo que inicia los hosts de lenguaje |
| Terminal | Se inicia un shell en la carpeta |

Por tanto, una carpeta de origen desconocido puede hacer cualquier cosa en su computadora en cuanto se inicie una de estas.

## Modo restringido {#restricted-mode}

Si no confía en la carpeta, OpenDevelop abre la solución en Modo restringido. No se ejecuta nada de lo anterior: puede leer y editar los archivos, solo con los colores de la gramática, y no se compila ni se inicia nada. El Terminal lo indica en la barra de estado. **Restaurar paquetes** y **Ejecutar sin depurador** comprueban también la confianza.

Una decisión de confianza abarca la carpeta y todo lo que hay debajo. OpenDevelop no le permite confiar en una unidad entera ni en su carpeta de usuario, porque eso abarcaría demasiado.
