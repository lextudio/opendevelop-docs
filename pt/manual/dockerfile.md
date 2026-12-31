# Realce e conclusão de Dockerfile

Isto faz parte do suplemento Container Manager, um dos [suplementos adicionais](extra-addins.md), e precisa do OpenDevelop 6.0.0 ou mais recente.

O OpenDevelop colore os Dockerfiles só com o suplemento. A conclusão, as informações ao passar o rato, os problemas, a formatação e a estrutura precisam de um servidor de linguagem, que o OpenDevelop não instala. Não precisa do Docker.

## Que ficheiros {#which-files}

O suplemento aceita estes nomes, em maiúsculas ou minúsculas:

- `Dockerfile` e `Dockerfile.*`
- `Containerfile` e `Containerfile.*`
- `*.dockerfile` e `*.containerfile`

Um ficheiro cuja extensão pertença a outra linguagem continua com essa linguagem. `Dockerfile.cs` é um ficheiro C#.

## O que o servidor de linguagem lhe dá {#what-the-language-server-gives-you}

Com o servidor de linguagem, um Dockerfile tem o seguinte:

- Problemas, na **Lista de erros** e como sublinhados ondulados. Desaparecem quando o texto é corrigido.
- Conclusão, a pedido e enquanto escreve.
- Informações ao passar o rato.
- Ir para a definição. Em `COPY --from=build`, vai para a fase chamada `build`.
- Formatação, que indenta as linhas de continuação.
- Coloração semântica.
- O painel **Estrutura**.
- Renomear. Coloque o cursor num nome de fase e prima Ctrl+R, ou utilize o menu **Procurar**. A declaração e as suas utilizações, como `COPY --from=...`, mudam em conjunto. O novo nome só pode conter `-` ou `.` se o antigo os contiver.
- Correções rápidas. A lâmpada no cursor oferece as correções do servidor, por exemplo mudar `from` para maiúsculas.

Localizar referências não está disponível, porque este servidor não o oferece.

## Instalar o servidor de linguagem {#install-the-language-server}

Precisa de duas coisas:

1. [Node.js](https://nodejs.org).
2. O pacote npm `dockerfile-language-server-nodejs`, cujo comando é `docker-langserver`. É o [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server), com licença MIT.

Instale o Node.js e depois execute:

```bash
npm install --global dockerfile-language-server-nodejs
```

Depois disso, abra novamente qualquer Dockerfile. Não precisa de reiniciar o OpenDevelop.

## Onde o OpenDevelop procura {#where-opendevelop-looks}

O OpenDevelop procura o servidor por esta ordem e para no primeiro local que o tiver:

1. A variável de ambiente `OD_DOCKERFILE_LSP_BIN`, que contém o caminho completo do servidor. Quando está definida, nada mais é pesquisado.
2. O `PATH`.
3. Em macOS e Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` e as versões do `nvm`. Em Windows: `%APPDATA%\npm` e `Program Files\nodejs`.

O OpenDevelop executa o servidor com o `node` que encontrar ao lado dele. Assim, o `nvm` funciona e não precisa de arrancar o OpenDevelop a partir de um terminal.

## Se não for encontrado {#if-it-is-not-found}

Ao abrir um Dockerfile, é então adicionada uma mensagem, não um erro, à **Lista de erros**. A origem é **Container Manager** e indica se falta o Node.js ou o pacote npm. A coloração continua a funcionar.

Escolha **Abrir ligação de ajuda** no menu de contexto da mensagem para vir a esta página. Instale o que falta, como acima, e abra um Dockerfile novamente.

## O que foi experimentado {#what-was-tried}

Em macOS com Apple silicon, com o `dockerfile-language-server-nodejs` 0.15.0 encontrado no `PATH`, no IDE: os problemas, a conclusão, as informações ao passar o rato, Ir para a definição, a formatação, a coloração semântica e o painel **Estrutura** funcionaram, também num ficheiro chamado `Dockerfile.dev`. A lâmpada aplicou uma correção no editor. Uma fase foi renomeada na declaração e na utilização. Essa mudança de nome passou pelo serviço de linguagem; a própria caixa de diálogo de mudar o nome não foi experimentada. A mensagem para um servidor em falta, a respetiva ligação e a descoberta do servidor sem reiniciar foram experimentadas com um substituto do servidor.

Em Linux, só passaram os testes da pesquisa do servidor, num contentor. O IDE não foi experimentado aí. Em Windows, os programadores viram as cores, mas ninguém experimentou o servidor de linguagem.
