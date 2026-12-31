# Realce e conclusão de código em Dockerfile

Isso faz parte do suplemento Container Manager, um dos [suplementos extras](extra-addins.md), e precisa do OpenDevelop 6.0.0 ou mais recente.

O OpenDevelop dá cores aos Dockerfiles apenas com o suplemento. A conclusão de código, a informação ao passar o mouse, os problemas, a formatação e a estrutura de tópicos precisam de um servidor de linguagem, que o OpenDevelop não instala. Você não precisa do Docker.

## Quais arquivos {#which-files}

O suplemento reconhece estes nomes, em qualquer combinação de maiúsculas e minúsculas:

- `Dockerfile` e `Dockerfile.*`
- `Containerfile` e `Containerfile.*`
- `*.dockerfile` e `*.containerfile`

Um arquivo cuja extensão pertence a outra linguagem continua com essa linguagem. `Dockerfile.cs` é um arquivo C#.

## O que o servidor de linguagem oferece {#what-the-language-server-gives-you}

Com o servidor de linguagem, um Dockerfile tem o seguinte:

- Problemas, na **Lista de Erros** e como linhas onduladas. Eles somem quando o texto é corrigido.
- Conclusão de código, sob demanda e enquanto você digita.
- Informação ao passar o mouse.
- Ir para definição. Em `COPY --from=build`, vai para o estágio chamado `build`.
- Formatação, que recua as linhas de continuação.
- Coloração semântica.
- O painel **Estrutura de Tópicos**.
- Renomear. Coloque o cursor no nome de um estágio e pressione Ctrl+R, ou use o menu **Pesquisar**. A declaração e os usos dela, como `COPY --from=...`, mudam juntos. O novo nome só pode conter `-` ou `.` se o antigo contiver.
- Correções rápidas. A lâmpada no cursor oferece as correções do servidor, por exemplo mudar `from` para maiúsculas.

Localizar Referências não está disponível, porque esse servidor não a oferece.

## Instalar o servidor de linguagem {#install-the-language-server}

Você precisa de duas coisas:

1. [Node.js](https://nodejs.org).
2. O pacote npm `dockerfile-language-server-nodejs`, cujo comando é `docker-langserver`. É o [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server), sob licença MIT.

Instale o Node.js e depois execute:

```bash
npm install --global dockerfile-language-server-nodejs
```

Depois disso, abra qualquer Dockerfile novamente. Você não precisa reiniciar o OpenDevelop.

## Onde o OpenDevelop procura {#where-opendevelop-looks}

O OpenDevelop procura o servidor nesta ordem e para no primeiro lugar que o tiver:

1. A variável de ambiente `OD_DOCKERFILE_LSP_BIN`, que contém o caminho completo do servidor. Quando está definida, nada mais é pesquisado.
2. O `PATH`.
3. No macOS e no Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` e as versões do `nvm`. No Windows: `%APPDATA%\npm` e `Program Files\nodejs`.

O OpenDevelop executa o servidor com o `node` que encontra ao lado dele. Assim, o `nvm` funciona, e você não precisa iniciar o OpenDevelop a partir de um terminal.

## Se não for encontrado {#if-it-is-not-found}

Abrir um Dockerfile adiciona então uma mensagem, não um erro, à **Lista de Erros**. A origem dela é **Container Manager**, e ela diz se falta o Node.js ou o pacote npm. A coloração continua funcionando.

Escolha **Abrir Link de Ajuda** no menu de contexto da mensagem para chegar a esta página. Instale o que falta, como acima, e abra um Dockerfile novamente.

## O que foi testado {#what-was-tried}

No macOS com Apple silicon, com o `dockerfile-language-server-nodejs` 0.15.0 encontrado no `PATH`, no IDE: problemas, conclusão de código, informação ao passar o mouse, Ir para definição, formatação, coloração semântica e o painel **Estrutura de Tópicos** funcionaram, também em um arquivo chamado `Dockerfile.dev`. A lâmpada aplicou uma correção no editor. Um estágio foi renomeado na declaração e no uso dele. Essa renomeação passou pelo serviço de linguagem; a própria caixa de diálogo de renomear não foi testada. A mensagem de servidor ausente, o link dela e a localização do servidor sem reiniciar foram testados com um substituto do servidor.

No Linux, apenas os testes da busca do servidor passaram, em um contêiner. O IDE não foi testado ali. No Windows, os desenvolvedores viram as cores, mas ninguém testou o servidor de linguagem.
