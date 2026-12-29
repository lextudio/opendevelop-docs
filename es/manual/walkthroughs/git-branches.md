<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Fusionar ramas en Git

Trabaje en dos ramas, fusiónelas y resuelva un conflicto.

Esta es la guía paso a paso **Fusionar ramas en Git** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Abrir un repositorio para practicar {#open}

Abra una solución en un repositorio Git en el que pueda hacer pruebas, con todo en un commit. La guía «Guardar versiones con Git» muestra cómo crear uno.

## 2. Crear una rama {#branch}

Haga clic con el botón derecho en el commit más reciente, elija «Crear rama» y llame idea a la rama. OpenDevelop muestra en el gráfico la rama en la que está.

Botón en el IDE: **Abrir Git Workbench**

## 3. Hacer commit en la rama {#first}

Asegúrese de que idea es la rama actual: si no lo es, haga doble clic en su nombre en el gráfico. Cambie una línea de un archivo, guárdelo y haga commit en el panel «Cambios de Git».

Después marque este paso como hecho.

## 4. Cambiar la misma línea en la rama principal {#second}

Haga doble clic en el nombre de la rama principal en el gráfico. El archivo vuelve a tener su texto anterior. Cambie la misma línea de otra manera, guarde y haga commit.

Después marque este paso como hecho.

## 5. Fusionar {#merge}

Haga clic con el botón derecho en idea en el gráfico y elija «Fusionar en la rama actual». Las dos ramas cambiaron la misma línea, así que Git no puede decidir y el panel «Cambios de Git» muestra un conflicto. «Abortar» le devolvería al punto en que estaba.

Después marque este paso como hecho.

## 6. Resolver el conflicto {#resolve}

Haga doble clic en el archivo en el panel «Cambios de Git». Arriba están las dos versiones y abajo, el resultado. Elija «Izquierda», «Derecha» o «Ambos», o escriba la línea usted mismo. Después elija «Marcar como resuelto» y, en el panel «Cambios de Git», «Continuar».

Después marque este paso como hecho.

## 7. Ver el resultado {#look}

El gráfico muestra cómo se unen las dos ramas. Ya no necesita idea: haga clic con el botón derecho en su nombre para eliminarla. Sus commits se conservan.

Botón en el IDE: **Abrir Git Workbench**

## Más información {#read-more}

- [Git](../../../manual/git.md)
