<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Guardar versiones con Git

Vea lo que ha cambiado, confírmelo y encuéntrelo de nuevo en el historial.

Esta es la guía paso a paso **Guardar versiones con Git** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho.

## 1. Abrir un repositorio {#open}

Abra una solución cuya carpeta sea un repositorio Git. Para una solución nueva, ejecute antes estos comandos en el panel «Terminal»:

```bash
git init
dotnet new gitignore
```

## 2. Cambiar un archivo {#change}

Cambie algunas líneas en el editor y guarde el archivo. El margen muestra qué líneas son nuevas o han cambiado.

## 3. Ver los cambios {#changes}

El panel «Cambios de Git» muestra los archivos que ha cambiado. Haga doble clic en uno para compararlo con el último commit.

Botón en el IDE: **Mostrar cambios de Git**

## 4. Hacer un commit {#commit}

En el panel «Cambios de Git», prepare con el botón más los archivos que van juntos. Escriba en pocas palabras lo que ha hecho y elija «Commit». Después marque este paso como hecho.

## 5. Ver el historial {#history}

Git Workbench muestra todos los commits y ramas. Seleccione un commit para ver qué cambió.

Botón en el IDE: **Abrir Git Workbench**

## 6. Trabajar en una rama {#branch}

En una rama puede probar algo sin tocar la versión principal. En Git Workbench, haga clic con el botón derecho en el commit más reciente y cree una rama. Para volver a otra rama, haga doble clic en su nombre. Después marque este paso como hecho.

## Más información {#read-more}

- [Git](../../../manual/git.md)
