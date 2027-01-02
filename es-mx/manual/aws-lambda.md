# AWS Lambda

El complemento AWS Lambda muestra el estado de la herramienta de línea de comandos de AWS (`aws`), enumera sus funciones Lambda y sus registros, e implementa un proyecto en Lambda. Es un front-end de `aws` y de `dotnet lambda`: no contiene ninguno de los dos, y nunca pide ni almacena una contraseña, una clave ni un token.

> **Nuevo y en versión preliminar.** El complemento forma parte de la versión `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) y funciona con OpenDevelop 6.0.0 y posteriores. Instálelo desde el **Administrador de complementos**, como describe [Complementos adicionales](extra-addins.md).

## Lo que necesita primero {#what-you-need-first}

- La [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), con la sesión iniciada (por ejemplo con `aws sso login`) y con una región predeterminada. El complemento busca `aws` en `PATH` y en las carpetas de instalación habituales.
- Para implementar, la herramienta global **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), un rol de IAM existente para la función y un proyecto que haya abierto como carpeta de confianza. Lambda es un servicio de pago, aunque el uso se mantenga dentro de la cuota gratuita.

## Indicar a OpenDevelop dónde está aws {#tell-opendevelop-where-aws-is}

Si `aws` está instalado en un lugar donde el complemento no busca, elíjalo en **Herramientas > Opciones > Herramientas > AWS Lambda**. La página muestra lo que encuentra la búsqueda automática. Un archivo que usted elija se usa en exclusiva: si no existe, la ventana lo indica.

## Examinar sus funciones {#look-at-your-functions}

1. Elija **Herramientas > AWS Lambda...**. La ventana muestra la versión de `aws`, la cuenta, la región y con qué identidad ha iniciado sesión.
2. Si no hay identidad, elija **Iniciar sesión (SSO)...**. Ejecuta `aws sso login` en el panel **Terminal**.
3. La lista muestra las funciones Lambda de la región. Seleccione una para ver su runtime, estado, memoria y ARN, use **Registros** para imprimir la última hora de su registro en la ventana **Salida**, o **Copiar ARN**.

Cuando `aws` reporta un error, como un permiso que falta, la ventana muestra su mensaje en la parte inferior.

## Implementar un proyecto {#deploy-a-project}

Seleccione un proyecto en el panel **Proyectos** y elija **Herramientas > Implementar en Lambda...**. El complemento pide un nombre de función, una región y el **nombre** del rol de IAM (no su ARN), muestra el comando `dotnet lambda deploy-function` exacto y la cuenta que usará, y lo ejecuta en el panel **Terminal** después de que usted lo confirme. El complemento no crea el rol ni ve el resultado: elija **Actualizar** después.

## Qué se probó {#what-was-tried}

La ventana, la lista de funciones, los registros y la línea de error se probaron en OpenDevelop 6.0 en macOS con un sustituto de `aws` que da respuestas fijas. **No** se comprobó la salida de los `aws` y `dotnet lambda` reales: no estaban instalados en la computadora, así que el análisis sigue la documentación de AWS. **Implementar en Lambda...** no se ejecutó contra AWS. No se probaron Windows ni Linux.
