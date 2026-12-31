# IntelliSense de HTML

O OpenDevelop abre e colore ficheiros HTML sem qualquer configuração. A conclusão, as informações ao passar o rato, os erros, a formatação e a estrutura precisam de duas coisas que o OpenDevelop não instala:

1. [Node.js](https://nodejs.org).
2. O pacote npm `vscode-langservers-extracted`, que contém o servidor de linguagem HTML.

Os ficheiros Razor utilizam o mesmo servidor para as partes em HTML. O suporte para C# funciona sem ele.

## Instalar {#install}

Instale o Node.js e depois execute:

```bash
npm install --global vscode-langservers-extracted
```

Reinicie o OpenDevelop, que procura ambos quando arranca.

## Se não for encontrado {#if-it-is-not-found}

Um programa que arranca a partir do ambiente de trabalho pode ter um `PATH` diferente do do seu terminal. Isto acontece, por exemplo, com o `nvm`. Arranque o OpenDevelop a partir de um terminal onde o `node` funcione, ou indique você mesmo o servidor antes de o arrancar:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Em Windows, defina a variável com o caminho completo de `vscode-html-language-server.cmd`. `OD_NODE_BIN` indica da mesma forma o programa Node.js.

O registo do OpenDevelop diz o que falta: `NodeMissing` significa que o Node.js não foi encontrado, e `LanguageServerMissing` que o pacote não foi encontrado.
