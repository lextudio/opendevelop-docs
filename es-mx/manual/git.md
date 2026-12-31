# Git

OpenDevelop muestra el estado de Git de sus archivos. También tiene dos vistas para un repositorio:

- **[Cambios de Git](#stage-and-commit)** agrega al stage y hace commit de sus cambios.
- **[Git Workbench](#git-workbench)** muestra el grafo de todos los commits, y trabaja con ramas, tags y entradas de stash.

Usan el `git` de su computadora, con su configuración, su inicio de sesión y sus hooks. Si OpenDevelop no lo encuentra, [establezca su ruta](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Guardar versiones con Git](walkthroughs/use-git.md), [Fusionar ramas en Git](walkthroughs/git-branches.md), [Trabajar con GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Lo que muestra el panel Proyectos {#what-the-projects-pad-shows}

Cuando la carpeta de una solución es un repositorio de Git, un archivo que haya cambiado tiene una pequeña marca en su icono en el panel **Proyectos**.

![Un archivo cambiado marcado en el panel Proyectos](../../manual/images/git.png)

## Líneas cambiadas en el editor {#changed-lines-in-the-editor}

En un archivo del que Git hace seguimiento, una barra en el margen a la izquierda del código marca las líneas que difieren del último commit:

| Color | Significado |
|---|---|
| Verde | Líneas que agregó |
| Azul | Líneas que cambió, y la línea superior a las líneas que quitó |
| Amarillo | Líneas que cambió desde la última vez que guardó el archivo |

Una línea agregada junto a una línea cambiada se marca en azul, como parte del cambio. Las barras aparecen también en un archivo que no está en la solución abierta.

Al poner el puntero sobre una barra está previsto que se muestre en una ventana emergente la versión de esas líneas en el último commit; esto no se probó.

## Comandos {#commands}

Haga clic con el botón derecho en una solución, proyecto, carpeta o archivo en el panel **Proyectos**. Estos comandos están al final del menú:

| Para hacer esto | Comando | Qué se abre |
|---|---|---|
| Hacer commit de sus cambios | **Git Commit** | **Cambios de Git** |
| Ver qué ha cambiado | **Git Diff** | La [comparación](#compare-a-file) de un archivo, o **Cambios de Git** para una carpeta |
| Leer el historial | **Git Show Log** | El registro en el panel **Salida** |
| Ver el grafo del repositorio | **Mostrar en Git Workbench** | **Git Workbench** |

## Stage y commit {#stage-and-commit}

Abra **Ver > Cambios de Git**. El panel está a la derecha.

A partir de la 6.0.1, si la solución o la carpeta abierta no está en un repositorio Git, elija **Crear repositorio Git** en el panel. Crea el repositorio en esa carpeta, agrega un `.gitignore` para .NET si no hay ninguno y no confirma nada. La primera rama recibe el nombre que indica su configuración de Git `init.defaultBranch`. El área de trabajo debe ser [de confianza](first-project.md#open-a-project-you-already-have).

1. Ponga el puntero sobre un archivo de **Sin stage** y elija **Agregar al stage**, o **Agregar todo al stage** encima de la lista.
2. Escriba el mensaje del commit.
3. Elija **Commit**, o presione Ctrl+Entrar en el mensaje.

Para corregir el último commit, seleccione antes **Enmendar**. Si el mensaje está vacío, OpenDevelop pone el del último commit.

**Descartar cambios** desecha lo que no está en el stage. OpenDevelop le pregunta dos veces. Los archivos nuevos se eliminan. No puede deshacer esto.

Los botones de la parte superior hacen fetch, pull, push y stash. Un número en **Pull** o **Push** indica cuántos commits esperan.

A partir de la 6.0.1, después de una confirmación el panel muestra su hash y su asunto. En un repositorio sin remoto, **Fetch**, **Pull** y **Push** aparecen en gris.

Un archivo aparece en la lista en cuanto lo guarda, crea, elimina o cambia de nombre en OpenDevelop.

## Comparar un archivo {#compare-a-file}

Haga doble clic en un archivo en **Cambios de Git** o en los detalles de un commit. Una pestaña muestra el archivo completo antes y después, uno junto al otro. Alt+Abajo y Alt+Arriba van al cambio siguiente y al anterior.

![Cambios de Git a la derecha, y la comparación de Program.cs](../../manual/images/git-changes.png)

Para los cambios que no están en un commit, no tiene que tomar el archivo completo:

- **Un cambio:** use los botones situados entre los dos lados para agregarlo al stage, quitarlo del stage o descartarlo.
- **Algunas líneas:** selecciónelas, haga clic con el botón derecho y elija **Agregar líneas seleccionadas al stage**, **Quitar líneas seleccionadas del stage** o **Descartar líneas seleccionadas**.

Un archivo que no es texto UTF-8 solo se puede agregar al stage entero.

## Git Workbench {#git-workbench}

Abra **Ver > Git Workbench**. Una pestaña muestra los 300 commits más recientes con sus ramas, tags y entradas de stash. **Cargar más** obtiene otros más antiguos.

![El grafo de un repositorio pequeño en Git Workbench](../../manual/images/git-workbench.png)

| Para hacer esto | Cómo |
|---|---|
| Ver un commit y sus archivos | Selecciónelo |
| Comparar dos commits | Seleccione ambos |
| Encontrar un commit | Escriba un mensaje, autor, rama, tag o hash en **Buscar commits** y presione Entrar. Solo busca en los commits cargados |
| Mostrar una sola rama, u ocultar las remotas | Use la lista de ramas y **Mostrar ramas remotas** en la barra de herramientas |
| Crear una rama o un tag, hacer cherry-pick, revertir, hacer checkout o restablecer | Haga clic con el botón derecho en un commit |
| Hacer checkout, merge, rebase, push, cambiar el nombre o eliminar una rama | Haga clic con el botón derecho en su nombre en el grafo. Un doble clic hace checkout |
| Aplicar o descartar una entrada de stash | Haga clic con el botón derecho en ella |

Antes de que un comando pierda trabajo, reescriba commits o cambie un remoto, OpenDevelop le pregunta.

Si un archivo abierto tiene texto que no ha guardado, un checkout y un hard reset le preguntan antes. **Cancelar** conserva el texto.

Si el repositorio tiene submódulos, elija uno de ellos en la lista de repositorios.

### Ver qué tags se han enviado {#see-which-tags-are-pushed}

| El grafo muestra | El tag |
|---|---|
| `v1.0 \| origin` | Está en el remoto `origin` |
| `v1.0 \| ↑` | No está en ningún remoto |
| `v1.0 \| origin ≠` | Está en otro commit en `origin` |
| `v1.0` | Desconocido. Elija **Actualizar** para consultar el remoto |

Cuando hace push de una rama, OpenDevelop ofrece los tags que el remoto no tiene, pero no los selecciona: un tag puede iniciar una publicación. Para hacer push o eliminar un solo tag, haga clic con el botón derecho en él.

## Resolver conflictos {#resolve-conflicts}

Cuando un merge, rebase, cherry-pick o revert se detiene en un conflicto, **Cambios de Git** se abre y muestra **Continuar** y **Abortar**.

1. Haga doble clic en un archivo con un conflicto. Los dos lados están arriba y el resultado abajo.
2. En cada conflicto, elija **Izquierda**, **Derecha** o **Ambos** a la izquierda del resultado, o edite el resultado. Alt+Abajo va al conflicto siguiente y Alt+Arriba al anterior.
3. Cuando **Conflictos pendientes** sea 0, elija **Marcar como resuelto**. Esto guarda el archivo, lo agrega al stage y cierra la pestaña.
4. Cuando todos los archivos estén resueltos, elija **Continuar** en **Cambios de Git**. Después de un merge, esto crea el commit de merge.

![Tres conflictos en Plant.cs, con Izquierda, Derecha y Ambos junto a cada uno](../../manual/images/git-merge.png)

Para quedarse con un lado de un archivo completo, haga clic con el botón derecho en él en **Cambios de Git** y elija **Usar un solo lado**. Es también la forma de hacerlo con las imágenes y con un archivo que un lado ha eliminado.

**Abortar** vuelve al estado anterior. Los conflictos que resolvió se pierden.

## Opciones {#options}

En **Herramientas > Opciones > Git AddIn**:

| Opción | Valor predeterminado |
|---|---|
| **Agregar automáticamente los archivos nuevos a Git** | Activada |
| **Quitar automáticamente de Git los archivos eliminados** | Activada |
| **Ruta de git (vacío: buscarlo)** | Vacía |
| **Git Workbench: commits que se cargan a la vez** | 300 |
| **Git Workbench: consultar los tags de los remotos al abrir un repositorio, para mostrar cuáles se han enviado** | Activada |

## Límites {#limits}

- En una carpeta en la que no [confía](workspace-trust.md), puede mirar el repositorio, pero no cambiarlo: `git` puede iniciar programas que nombre el repositorio.
- No hay rebase interactivo, y no se pueden agregar ni editar remotos.
- La [versión web](web.md) también tiene estas vistas, para repositorios de GitHub. No tiene [hooks, SSH ni Git LFS](web.md#git).

Los desarrolladores probaron estas vistas en Windows y macOS, y la pestaña que [resuelve conflictos](#resolve-conflicts) solo en Windows. Yo no las he probado.

## Otro trabajo con Git {#other-git-work}

Para todo lo demás, abra el panel **Terminal** y use `git` allí. **Git Workbench** muestra el resultado por sí solo. El terminal se inicia en la carpeta del proyecto en el que haga clic con el botón derecho con **Abrir en terminal**.

Para clonar un repositorio de GitHub, consulte [GitHub](github.md).
