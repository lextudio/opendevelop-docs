# IntelliSense de HTML

OpenDevelop abre y colorea archivos HTML sin ninguna configuración. La finalización de código, la información al pasar el mouse, los errores, el formato y el esquema necesitan dos cosas que OpenDevelop no instala:

1. [Node.js](https://nodejs.org).
2. El paquete npm `vscode-langservers-extracted`, que contiene el servidor de lenguaje HTML.

Los archivos Razor usan el mismo servidor para sus partes de HTML. Su compatibilidad con C# funciona sin él.

## Instalación {#install}

Instale Node.js y después ejecute:

```bash
npm install --global vscode-langservers-extracted
```

Reinicie OpenDevelop, que busca ambos al iniciarse.

## Si no se encuentra {#if-it-is-not-found}

Un programa que se inicia desde el escritorio puede tener un `PATH` distinto del de su terminal. Ocurre con `nvm`, por ejemplo. Inicie OpenDevelop desde un terminal en el que `node` funcione, o indique usted mismo el servidor antes de iniciarlo:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

En Windows, establezca la variable en la ruta completa de `vscode-html-language-server.cmd`. `OD_NODE_BIN` indica el programa de Node.js del mismo modo.

El registro de OpenDevelop indica qué falta: `NodeMissing` significa que no se encontró Node.js, y `LanguageServerMissing` que no se encontró el paquete.
