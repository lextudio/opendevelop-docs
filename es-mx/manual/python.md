# Python

El complemento Python añade finalización de código, comprobaciones, ejecución, depuración y pruebas para archivos y proyectos de Python.

> **Nuevo y en versión preliminar.** El complemento forma parte de la versión `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) y funciona con OpenDevelop 6.0.0 y posteriores. Instálelo desde el **Administrador de complementos**, como describe [Complementos adicionales](extra-addins.md).

## Qué necesita {#what-you-need}

El complemento no contiene Python ni sus herramientas. Instálelas usted:

- **Python.**
- **ty**, para la finalización de código, la comprobación de tipos y la navegación: `uv tool install ty`. Sin él, un archivo de Python aparece coloreado y la **Lista de errores** dice que se necesita ty.
- **Ruff**, para las correcciones de lint y el formato. Sin él, ty funciona solo y nada indica que falta Ruff.
- **debugpy**, para depurar, instalado en el Python que ejecuta su programa: `python -m pip install debugpy`.
- **pytest**, para las pruebas.

OpenDevelop usa el entorno virtual (`.venv` o `venv`) que está junto a su archivo o por encima de él y, si no, `python3` del `PATH`. Elija otro en **Herramientas > Opciones > Python**.

## Ejecutar y depurar un archivo {#run-and-debug-a-file}

Abra un archivo `.py` y elija **Depurar > Run Python File** para ejecutarlo en el terminal, o **Depurar > Debug Python File** para depurarlo con puntos de interrupción, ejecución paso a paso, **Pila de llamadas**, **Variables locales** e **Inspección**. Ambos están también en el menú contextual del editor.

**Depurar > Attach to debugpy...** se conecta a un programa que usted inició con `python -m debugpy --listen 5678 app.py`.

La página **Herramientas > Opciones > Python** contiene el intérprete, los argumentos de su programa, **Just My Code**, adónde va la salida y si se instalan los paquetes de un proyecto al abrirlo.

## Proyectos {#projects}

La ventana Nuevo proyecto tiene una plantilla **Python Application**. Crea un proyecto `.pyproj` con un `main.py`. **F5** lo depura y **Ctrl+F5** lo ejecuta. En el menú **Proyecto**, **Create Python Environment** crea un entorno virtual y **Select Python Interpreter** elige el intérprete del proyecto.

## Pruebas {#tests}

El panel **Pruebas unitarias** enumera las pruebas de pytest de los proyectos de Python y de las carpetas que tienen un archivo de proyecto de pytest o de Python. Consulte [Pruebas unitarias](unit-testing.md).

## Qué se probó {#what-was-tried}

Los desarrolladores instalaron el complemento con el Administrador de complementos en OpenDevelop 6.0.2 en Ubuntu (ARM64). Un archivo `.py` se abrió con colores y, sin ty, la **Lista de errores** lo pedía. La finalización de código, la depuración, las pruebas y la plantilla `.pyproj` no se probaron con esta versión. Yo no he probado este complemento.
