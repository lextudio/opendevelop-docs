# IntelliSense de HTML

O OpenDevelop abre e colore arquivos HTML sem nenhuma configuração. A conclusão de código, a informação ao passar o mouse, os erros, a formatação e a estrutura de tópicos precisam de duas coisas que o OpenDevelop não instala:

1. [Node.js](https://nodejs.org).
2. O pacote npm `vscode-langservers-extracted`, que contém o servidor de linguagem HTML.

Os arquivos Razor usam o mesmo servidor para as partes HTML. O suporte a C# deles funciona sem ele.

## Instalar {#install}

Instale o Node.js e depois execute:

```bash
npm install --global vscode-langservers-extracted
```

Reinicie o OpenDevelop, que procura os dois quando é iniciado.

## Se não for encontrado {#if-it-is-not-found}

Um programa que você inicia pela área de trabalho pode ter um `PATH` diferente do seu terminal. Isso acontece com o `nvm`, por exemplo. Inicie o OpenDevelop em um terminal em que o `node` funcione, ou informe você mesmo o servidor antes de iniciá-lo:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

No Windows, defina a variável com o caminho completo de `vscode-html-language-server.cmd`. `OD_NODE_BIN` indica o programa Node.js do mesmo modo.

O log do OpenDevelop diz o que está faltando: `NodeMissing` significa que o Node.js não foi encontrado, e `LanguageServerMissing`, que o pacote não foi encontrado.
