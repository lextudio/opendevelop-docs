# Azure Functions

O suplemento Azure Functions cria projetos Azure Functions com as Azure Functions Core Tools (`func`), adiciona funções, executa-as no seu computador e arranca o emulador de armazenamento Azurite. Tudo é executado localmente: não precisa de uma conta Azure e nada é implementado no Azure.

> **Novo e em pré-visualização.** O suplemento faz parte da versão `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o a partir do **Gestor de suplementos**, como descreve [Suplementos adicionais](extra-addins.md).

## O que precisa primeiro {#what-you-need-first}

- As [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), versão 4. O suplemento cria projetos para o modelo de worker isolado com .NET 8, .NET 9 ou .NET 10.
- Um [SDK .NET](dotnet-sdks.md) para a framework que escolher.
- Para executar funções de temporizador, fila e blob, que precisam de uma ligação de armazenamento, o [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), por exemplo a partir de `npm install -g azurite`. As funções HTTP não precisam dele.

## Dizer ao OpenDevelop onde estão as ferramentas {#tell-opendevelop-where-the-tools-are}

Se o `func` ou o Azurite estiverem instalados num sítio onde o suplemento não procura, escolha-os em **Ferramentas > Opções > Ferramentas > Azure Functions**. Cada caixa mostra o que a pesquisa automática encontra; deixe-a vazia para utilizar isso. Um ficheiro que escolha é utilizado em exclusivo: se não existir, a janela do Azure Functions indica-o.

## Criar um projeto {#create-a-project}

1. Escolha **Ferramentas > Azure Functions**. A linha de estado mostra quais de `func`, SDK .NET e Azurite foram encontrados.
2. Escolha **Novo projeto** e preencha o formulário: a pasta onde criar o projeto (**Procurar** escolhe-a), o nome do projeto, a framework de destino (`net8.0`, `net9.0` ou `net10.0`) e o modelo de acionador da primeira função. Escolha **OK**.
3. Aguarde. Um `func init` e um `func new` reais demoraram cada um cerca de 30 segundos num Mac com Apple silicon. A linha no fundo da janela diz "Created" com a pasta do projeto quando termina.
4. Abra o novo `.csproj` com **Ficheiro > Abrir > Solução**.

**Nova função** adiciona uma função ao projeto da solução aberta que tenha um `host.json`.

## Executar {#run-it}

Escolha **Executar (func start)**. Arranca `func start` no painel **Terminal**, na pasta do projeto, e precisa de uma pasta de confiança. O terminal apresenta as funções e os respetivos endereços; uma função HTTP responde em `http://localhost:7071/api/<name>`.

**Iniciar Azurite** executa o Azurite no terminal com os dados na pasta de dados de aplicação local do OpenDevelop. **Utilizar o armazenamento Azurite** define `AzureWebJobsStorage` como `UseDevelopmentStorage=true` no `local.settings.json` do projeto. Um projeto criado por `func init` já tem esse valor, pelo que isto serve para projetos que apontam para outro sítio.

## O que foi experimentado {#what-was-tried}

Todo o percurso foi seguido no OpenDevelop 6.0 em macOS com as Core Tools 4.17.0 e o SDK .NET 11, por um teste que conduz o IDE: **Novo projeto** criou um projeto .NET 10 com uma função HTTP, o projeto foi aberto, **Nova função** adicionou uma função de temporizador, **Utilizar o armazenamento Azurite** manteve a definição e **Executar (func start)** arrancou o projeto no terminal, onde respondeu a `http://localhost:7071/api/Function1` com "Welcome to Azure Functions!". Demorou cerca de três minutos e meio. Uma segunda execução, com o Azurite, criou um projeto com uma função de temporizador, arrancou o Azurite com **Iniciar Azurite** e executou o projeto; o anfitrião comunicou que estava em execução. Uma terceira execução criou um projeto com uma função de fila, colocou uma mensagem na respetiva fila, executou o projeto e a função retirou a mensagem da fila. Sem o Azurite, o mesmo tipo de projeto para no arranque com "Connection refused" na porta 10000. Os outros modelos só foram experimentados à mão fora do IDE, e o Windows e o Linux não foram experimentados.
