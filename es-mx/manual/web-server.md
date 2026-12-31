---
description: Ofrezca la versión web de OpenDevelop desde una dirección propia. Cómo implementarla en Cloudflare, qué tiene que enviar otro servidor y cómo actualizarla.
---

# Poner la versión web en su propio servidor

[ide.opendevelop.net](web.md) recibe una versión nueva cuando publicamos una. Para decidir usted cuándo cambia, sirva la versión web desde su propia dirección. Es una carpeta de archivos terminados, en el repositorio [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). El IDE se ejecuta en el navegador del visitante, así que el servidor no necesita .NET ni base de datos. Solo [Git](web.md#git) necesita un pequeño programa en el servidor, que ya está preparado para Cloudflare.

## Elija primero la dirección {#choose-the-address-first}

- Use un nombre de host propio, como `ide.example.com`, con los archivos en su raíz. Los programas que ejecutan sus usuarios tienen la misma dirección que el IDE, así que no ponga otro sitio allí.
- Elija el nombre definitivo antes de que otros lo usen. Los navegadores guardan los proyectos y la configuración de sus usuarios para una dirección, así que no pasan a otra.
- Necesita HTTPS con un certificado en el que confíen los navegadores. Solo `http://localhost`, para probar en su propia computadora, funciona sin él.

## Implementar en Cloudflare {#deploy-to-cloudflare}

1. Haga un fork del repositorio.
2. En `wrangler.jsonc`, cambie `routes` a su dirección, o quítela para usar la dirección que le dé Cloudflare.
3. En el panel de Cloudflare, cree un Worker a partir de su repositorio, con el nombre `opendevelop-web`, sin comando de compilación y con el comando de implementación `npx wrangler deploy`.

Cada push implementa entonces la carpeta `site`. También puede implementar desde una computadora con Node.js 22 o posterior:

```bash
npm install
npx wrangler login
npm run deploy
```

Desactive lo que modifique los archivos por el camino, como Rocket Loader y Email Address Obfuscation.

### Git y el inicio de sesión en GitHub {#github-app}

`server.js`, del repositorio, reenvía las peticiones de Git a GitHub y responde a las direcciones que empiezan por `/open/`. En `wrangler.jsonc`, `GITHUB_APP_ID` y `GITHUB_APP_NAME` nombran la aplicación de ide.opendevelop.net, que no sirve para su dirección. Elija una opción:

- **Sin inicio de sesión:** quite los dos valores. Entonces cualquiera que pueda abrir su sitio puede clonar repositorios públicos a través de él. Los repositorios privados y `git push` no funcionan.
- **Una aplicación propia:** todos tienen que iniciar sesión, y los repositorios privados y `git push` funcionan.
  1. [Registre una GitHub App](https://github.com/settings/apps/new) con la dirección de devolución de llamada `https://<your address>/github/signed-in` y el permiso de repositorio **Contents: Read and write**. Permita que cualquier cuenta la instale, deje activada la caducidad de los tokens de usuario y desactive el webhook.
  2. Ponga su ID de cliente en `GITHUB_APP_ID`, y la última parte de su dirección pública en `GITHUB_APP_NAME`.
  3. Cree un secreto de cliente para la aplicación y agréguelo al Worker en el panel de Cloudflare como el secreto `GITHUB_APP_SECRET`. No lo ponga nunca en un archivo del repositorio.

## Usar otro servidor {#use-another-server}

Cualquier servidor de archivos estáticos sirve si envía la carpeta `site` con estas cabeceras. Están en el archivo `_headers`, que Cloudflare lee y la mayoría de los demás servidores no, así que escríbalas en la configuración de su servidor. `/open/` y Git no funcionan allí, a menos que ejecute `server.js` de algún modo propio.

| Para | Cabecera | Por qué |
|---|---|---|
| Todos los archivos | `Cross-Origin-Opener-Policy: same-origin` | La página comparte memoria con sus workers |
| Todos los archivos | `Cross-Origin-Embedder-Policy: require-corp` | Lo mismo |
| Archivos `.wasm` | `Content-Type: application/wasm` | El navegador los compila mientras llegan |
| `parts` de la carpeta `v-...` | `Content-Encoding: zstd` | Estos archivos ya están comprimidos. El servidor no debe volver a comprimirlos |
| `index.html` | `Cache-Control: no-cache` | El navegador pide una versión nueva cada vez |
| La carpeta `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Sus archivos nunca cambian. Una versión nueva tiene una carpeta nueva |

Un archivo que falte debe obtener la respuesta 404, sin la última cabecera. De lo contrario, el navegador conservaría esa respuesta.

## Compruébelo {#check-it}

Abra su dirección en Chrome o Edge. Si faltan las dos cabeceras `Cross-Origin`, la página lo dice antes de que empiece la descarga grande. Después abra el ejemplo `Menu` y presione Ctrl+F5, como en [Probar un ejemplo](web.md#try-a-sample). Esto prueba además el SDK de .NET, que el navegador solo descarga entonces.

## Actualizar {#update}

Lleve los commits nuevos del repositorio a su fork. En otro servidor, copie primero la carpeta `v-...` nueva y `index.html` al final, para que nadie obtenga una página cuyos archivos todavía no estén. Deje la carpeta antigua un tiempo, para las pestañas que sigan abiertas.

## De qué es responsable {#what-you-are-responsible-for}

Usted gestiona este servidor, así que sus registros y su aviso de privacidad son cosa suya. Con Git, el código y el inicio de sesión de sus usuarios pasan por él. La [página de privacidad](../privacy.md#opendevelop-in-the-browser) de este sitio se refiere solo a ide.opendevelop.net. Los navegadores de sus usuarios contactan además con nuget.org, o con los orígenes de paquetes que hayan agregado, cuando se restauran paquetes.

Las licencias de todo lo que hay en el sitio están en su carpeta `licenses`. Deje esa carpeta en su sitio.

Esta página sigue el README y los archivos del repositorio. No implementé yo mismo una copia.
