# Privacidad

Esta página se refiere al sitio web [opendevelop.net](https://opendevelop.net), que gestiona LeXtudio Inc. No se refiere al programa OpenDevelop que usted instala. Última modificación: 26 de diciembre de 2026.

## Google Analytics, solo si acepta {#google-analytics-only-if-you-accept}

Nos gustaría saber qué páginas se leen, para poder mejorarlas. El sitio usa para ello Google Analytics, a través de Google Tag Manager, pero solo después de que elija **Aceptar**. Antes de eso, y si elige **Rechazar**, su navegador no contacta con Google por este sitio y el sitio no instala cookies.

Si acepta:

- Google recibe las páginas que abre, hasta dónde se desplaza, y los vínculos y descargas que elige, con el tipo de su navegador y dispositivo, su ubicación aproximada y su dirección IP.
- Su navegador guarda las cookies `_ga` y `_ga_4NTTFFSEWG` durante un máximo de dos años. Permiten relacionar las visitas del mismo navegador.
- Google puede tratar los datos en los Estados Unidos y en otros países. Consulte [cómo usa Google estos datos](https://policies.google.com/technologies/partner-sites).

Vemos estadísticas, no su nombre.

## Cambiar su elección {#change-your-choice}

Puede cambiar su elección en cualquier momento: <CookieSettings />. Si elige **Rechazar** después de haber aceptado, el sitio detiene Google Analytics y elimina sus cookies.

Su navegador recuerda la elección en su almacenamiento local. No se nos envía. Si elimina los datos de este sitio en su navegador, el sitio vuelve a preguntar.

## Cloudflare {#cloudflare}

Cloudflare sirve este sitio. Como cualquier servidor web, recibe su dirección IP y la dirección de la página que solicita. Consulte la [política de privacidad de Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop en el navegador {#opendevelop-in-the-browser}

La versión web se ejecuta en su navegador en [ide.opendevelop.net](https://ide.opendevelop.net/). El IDE funciona en su navegador y no nos envía su código. Solo cuando usa Git con GitHub, lo que clona y sube pasa por nuestro servidor. Esta sección se refiere solo a esa dirección. Si usa la versión web en [el servidor de otra persona](manual/web-server.md), pregunte a quienes lo gestionan.

- Sus archivos, su configuración y los paquetes que restaura permanecen en este navegador, en el almacenamiento que guarda para esa dirección. Si abre una carpeta de su computadora, OpenDevelop lee y cambia los archivos que contiene, después de que el navegador le haya preguntado.
- Mientras un documento tiene cambios que no ha guardado, el navegador conserva una copia de su texto en el mismo almacenamiento, con los nombres de la solución y los archivos abiertos y la posición del cursor. La copia desaparece cuando guarda o cierra el documento. El texto que no se pudo recuperar tras un fallo permanece hasta que lo elimine.
- Cloudflare sirve la página, igual que este sitio.
- Cuando clona, trae o sube, su navegador envía las peticiones de Git a ide.opendevelop.net, y un pequeño programa allí, que se ejecuta en Cloudflare, las reenvía a GitHub. GitHub no responde directamente a páginas de otros sitios. Los nombres de los repositorios, su contenido y su inicio de sesión pasan por ese programa. El propio programa no tiene código que los almacene ni los registre. Sin embargo, se ejecuta en Cloudflare, que puede conservar registros de las peticiones, con su dirección IP y los nombres de los repositorios: consulte la [política de privacidad de Cloudflare](https://www.cloudflare.com/privacypolicy/). Puede leer [su código](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Usted inicia sesión en la propia página de GitHub, con la GitHub App **OpenDevelop Web**, así que nunca obtenemos su contraseña. GitHub da a la página una clave durante ocho horas como máximo. Está solo en la memoria de la página y desaparece cuando la cierra o recarga. En su configuración de GitHub puede retirar el permiso en cualquier momento. Consulte la [declaración de privacidad de GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Después de iniciar sesión, su navegador obtiene su nombre, su foto y la lista de sus repositorios directamente de GitHub.
- Sin Git no necesita iniciar sesión, y nada de esto ocurre.
- Cuando restaura o busca paquetes, su navegador contacta con nuget.org y con cualquier otro origen de paquetes que haya agregado. Reciben su dirección IP y los nombres de los paquetes. Consulte la [declaración de privacidad de Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) para nuget.org.
- Un programa que ejecute puede contactar él mismo con otros servidores.
- En la versión web no hay Google Analytics. Si lo aceptó en opendevelop.net, su navegador envía además sus dos cookies a ide.opendevelop.net; allí no las usamos.

Para eliminarlo todo, elimine los datos de ide.opendevelop.net en su navegador. Los archivos de las carpetas de su computadora se conservan.

## Preguntas {#questions}

Abra una incidencia en [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Las incidencias son públicas, así que no escriba en ellas datos personales.
