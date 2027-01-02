# Azure Functions

O suplemento Azure Functions cria projetos do Azure Functions com o Azure Functions Core Tools (`func`), adiciona funções, as executa no seu computador e inicia o emulador de armazenamento Azurite. Tudo é executado localmente: você não precisa de uma conta do Azure, e nada é implantado no Azure.

> **Novo e em versão prévia.** O suplemento faz parte do lançamento `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o pelo **Gerenciador de Suplementos**, como [Suplementos extras](extra-addins.md) descreve.

## Do que você precisa primeiro {#what-you-need-first}

- O [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), versão 4. O suplemento cria projetos para o modelo de trabalho isolado com .NET 8, .NET 9 ou .NET 10.
- Um [SDK do .NET](dotnet-sdks.md) para o framework que você escolher.
- Para executar funções de temporizador, fila e blob, que precisam de uma conexão de armazenamento, o [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), por exemplo com `npm install -g azurite`. As funções HTTP não precisam dele.

## Informar ao OpenDevelop onde as ferramentas estão {#tell-opendevelop-where-the-tools-are}

Se o `func` ou o Azurite estiver instalado em um lugar em que o suplemento não procura, escolha-o em **Ferramentas > Opções > Ferramentas > Azure Functions**. Cada caixa mostra o que a busca automática encontra; deixe-a vazia para usar isso. Um arquivo que você escolher é usado sozinho: se ele não existir, a janela Azure Functions informa isso.

## Criar um projeto {#create-a-project}

1. Escolha **Ferramentas > Azure Functions...**. A linha de status mostra quais de `func`, o SDK do .NET e o Azurite foram encontrados.
2. Escolha **New Project...** e preencha o formulário: a pasta em que o projeto será criado (**Browse...** a seleciona), o nome do projeto, a estrutura de destino (`net8.0`, `net9.0` ou `net10.0`) e o modelo de gatilho da primeira função. Escolha **OK**.
3. Espere. Um `func init` e um `func new` reais levaram cada um cerca de 30 segundos em um Mac com Apple silicon. A linha na parte inferior da janela diz "Created" com a pasta do projeto quando termina.
4. Abra o novo `.csproj` com **Arquivo > Abrir > Solução**.

**New Function...** adiciona uma função ao projeto da solução aberta que tem um `host.json`.

## Executar {#run-it}

Escolha **Run (func start)**. Isso inicia `func start` no painel **Terminal**, na pasta do projeto, e precisa de uma pasta confiável. O terminal lista as funções e os endereços delas; uma função HTTP responde em `http://localhost:7071/api/<name>`.

**Start Azurite** executa o Azurite no terminal, com os dados dele na pasta de dados de aplicativo local do OpenDevelop. **Use Azurite Storage** define `AzureWebJobsStorage` como `UseDevelopmentStorage=true` no `local.settings.json` do projeto. Um projeto criado pelo `func init` já tem esse valor, portanto isso é para projetos que apontam para outro lugar.

## O que foi testado {#what-was-tried}

O caminho inteiro foi seguido no OpenDevelop 6.0 no macOS com o Core Tools 4.17.0 e o SDK do .NET 11, por um teste que controla o IDE: **New Project...** criou um projeto .NET 10 com uma função HTTP, o projeto foi aberto, **New Function...** adicionou uma função de temporizador, **Use Azurite Storage** manteve a configuração e **Run (func start)** iniciou o projeto no terminal, onde ele respondeu a `http://localhost:7071/api/Function1` com "Welcome to Azure Functions!". Levou cerca de três minutos e meio. Uma segunda execução, com o Azurite, criou um projeto com uma função de temporizador, iniciou o Azurite com **Start Azurite** e executou o projeto; o host informou que estava em execução. Uma terceira execução criou um projeto com uma função de fila, colocou uma mensagem na fila dele, executou o projeto, e a função retirou a mensagem da fila. Sem o Azurite, o mesmo tipo de projeto para na inicialização com "Connection refused" na porta 10000. Os outros modelos foram testados apenas à mão fora do IDE, e Windows e Linux não foram testados.
