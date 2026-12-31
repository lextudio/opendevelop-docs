# Resaltado y finalización de código en Dockerfile

Forma parte del complemento Container Manager, uno de los [complementos adicionales](extra-addins.md), y necesita OpenDevelop 6.0.0 o posterior.

OpenDevelop colorea los Dockerfile solo con el complemento. La finalización de código, la información al pasar el ratón, los problemas, el formato y el esquema necesitan un servidor de lenguaje, que OpenDevelop no instala. No necesita Docker.

## Qué archivos {#which-files}

El complemento reconoce estos nombres, con cualquier combinación de mayúsculas y minúsculas:

- `Dockerfile` y `Dockerfile.*`
- `Containerfile` y `Containerfile.*`
- `*.dockerfile` y `*.containerfile`

Un archivo cuya extensión pertenece a otro lenguaje se queda con ese lenguaje. `Dockerfile.cs` es un archivo de C#.

## Qué le ofrece el servidor de lenguaje {#what-the-language-server-gives-you}

Con el servidor de lenguaje, un Dockerfile tiene lo siguiente:

- Problemas, en la **Lista de errores** y como subrayados ondulados. Desaparecen en cuanto se corrige el texto.
- Finalización de código, a petición y mientras escribe.
- Información al pasar el ratón.
- Ir a la definición. En `COPY --from=build`, va a la fase llamada `build`.
- Formato, que sangra las líneas de continuación.
- Coloreado semántico.
- El panel **Esquema**.
- Cambiar nombre. Ponga el cursor en el nombre de una fase y pulse Ctrl+R, o use el menú **Buscar**. La declaración y sus usos, como `COPY --from=...`, cambian a la vez. El nombre nuevo solo puede contener `-` o `.` si el antiguo los contiene.
- Correcciones rápidas. La bombilla situada en el cursor ofrece las correcciones del servidor, por ejemplo cambiar `from` a mayúsculas.

Buscar referencias no está disponible, porque este servidor no lo ofrece.

## Instalar el servidor de lenguaje {#install-the-language-server}

Necesita dos cosas:

1. [Node.js](https://nodejs.org).
2. El paquete npm `dockerfile-language-server-nodejs`, cuyo comando es `docker-langserver`. Es [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server), con licencia MIT.

Instale Node.js y después ejecute:

```bash
npm install --global dockerfile-language-server-nodejs
```

Después, vuelva a abrir cualquier Dockerfile. No es necesario reiniciar OpenDevelop.

## Dónde busca OpenDevelop {#where-opendevelop-looks}

OpenDevelop busca el servidor en este orden y se detiene en el primer lugar que lo tenga:

1. La variable de entorno `OD_DOCKERFILE_LSP_BIN`, que contiene la ruta completa del servidor. Cuando está establecida, no se busca en ningún otro sitio.
2. El `PATH`.
3. En macOS y Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` y las versiones de `nvm`. En Windows: `%APPDATA%\npm` y `Program Files\nodejs`.

OpenDevelop ejecuta el servidor con el `node` que encuentra a su lado. Así que `nvm` funciona, y no tiene que iniciar OpenDevelop desde un terminal.

## Si no se encuentra {#if-it-is-not-found}

Al abrir un Dockerfile se agrega entonces un mensaje, no un error, a la **Lista de errores**. Su origen es **Container Manager** e indica si falta Node.js o el paquete npm. El coloreado sigue funcionando.

Elija **Abrir vínculo de ayuda** en el menú contextual del mensaje para llegar a esta página. Instale lo que falta, como se indica arriba, y vuelva a abrir un Dockerfile.

## Qué se probó {#what-was-tried}

En macOS con Apple silicon, con `dockerfile-language-server-nodejs` 0.15.0 encontrado en el `PATH`, en el IDE: funcionaron los problemas, la finalización de código, la información al pasar el ratón, Ir a la definición, el formato, el coloreado semántico y el panel **Esquema**, también en un archivo llamado `Dockerfile.dev`. La bombilla aplicó una corrección en el editor. Se cambió el nombre de una fase en su declaración y en su uso. Ese cambio de nombre se hizo a través del servicio de lenguaje; no se probó el propio cuadro de diálogo de cambio de nombre. El mensaje de servidor ausente, su vínculo y la detección del servidor sin reiniciar se probaron con un sustituto del servidor.

En Linux solo se superaron las pruebas de la búsqueda del servidor, en un contenedor. El IDE no se probó allí. En Windows, los desarrolladores vieron los colores, pero nadie ha probado el servidor de lenguaje.
