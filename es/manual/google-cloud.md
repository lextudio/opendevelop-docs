# Google Cloud

El complemento Google Cloud muestra el estado de la herramienta de línea de comandos de Google Cloud (`gcloud`), enumera sus servicios de Cloud Run y sus registros, e implementa un proyecto en Cloud Run. Es un front-end de `gcloud`: no lo contiene, y nunca pide ni almacena una contraseña ni un token.

> **Nuevo y en versión preliminar.** El complemento forma parte de la versión `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) y funciona con OpenDevelop 6.0.0 y posteriores. Instálelo desde el **Administrador de Complementos**, como describe [Complementos adicionales](extra-addins.md).

## Lo que necesita primero {#what-you-need-first}

- La [CLI de Google Cloud](https://cloud.google.com/sdk/docs/install). El complemento busca `gcloud` en `PATH` y en las carpetas de instalación habituales.
- Un proyecto de Google Cloud con la facturación activada, para enumerar o implementar servicios. Cloud Run es un servicio de pago, aunque el uso se mantenga dentro de la cuota gratuita.
- Para implementar, la **Cloud Run Admin API** habilitada en ese proyecto y un proyecto que haya abierto como carpeta de confianza.

## Indicar a OpenDevelop dónde está gcloud {#tell-opendevelop-where-gcloud-is}

Si `gcloud` está instalado en un lugar donde el complemento no busca, elíjalo en **Herramientas > Opciones > Herramientas > Google Cloud**. La página muestra lo que encuentra la búsqueda automática. Deje el cuadro vacío para usar eso. Un archivo que usted elija se usa en exclusiva: si no existe, la ventana Google Cloud lo indica en lugar de usar otro `gcloud`.

## Examinar sus servicios {#look-at-your-services}

Con OpenDevelop 6.0.2 y anteriores, la ventana puede mostrar una indicación antigua al abrirla por primera vez. OpenDevelop 6.0.3 lo corrige.

1. Elija **Herramientas > Google Cloud...**. La ventana muestra la versión de `gcloud`, la cuenta, el proyecto, la región y si existen Application Default Credentials.
2. Si no hay cuenta, elija **Iniciar sesión (gcloud)...**. Ejecuta `gcloud auth login` en el panel **Terminal**, y usted inicia sesión en el navegador como pide `gcloud`.
3. La lista muestra los servicios de Cloud Run del proyecto. Seleccione uno para ver su URL, su estado de disponibilidad y su última revisión, y use **Registros** para imprimir sus líneas de registro más recientes en la ventana **Salida**, o **Copiar URL**.

Cuando `gcloud` informa de un error, como un permiso que falta o una API no habilitada, la ventana muestra su mensaje en la parte inferior.

## Implementar un proyecto {#deploy-a-project}

Seleccione un proyecto en el panel **Proyectos** y elija **Herramientas > Deploy to Cloud Run...**. El complemento pide un nombre de servicio y una región, muestra el comando `gcloud run deploy` exacto y lo ejecuta en el panel **Terminal** después de que usted lo confirme. Responda allí a las preguntas propias de `gcloud`, como si se permiten solicitudes no autenticadas. El complemento no ve el resultado: elija **Actualizar** en la ventana Google Cloud después.

También hay una plantilla de proyecto **Cloud Run Web** para una API mínima de ASP.NET Core que escucha en el puerto que proporciona Cloud Run.

## Qué se probó {#what-was-tried}

La ventana, la lista de servicios, los registros y la línea de error se probaron en OpenDevelop 6.0 en macOS con un sustituto de `gcloud` que da respuestas fijas. El análisis de la salida real de `gcloud` 596.0.0 se comprobó con un `gcloud` real, con la sesión iniciada en un proyecto, y se enumeró un servicio real de Cloud Run y se leyeron sus registros con los mismos comandos. **Deploy to Cloud Run...** no se ejecutó contra Google Cloud desde el IDE. No se probaron Windows ni Linux.
