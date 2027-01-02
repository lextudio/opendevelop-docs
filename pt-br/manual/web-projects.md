# Projetos web

O OpenDevelop cria, compila e executa os tipos de projeto ASP.NET Core do SDK do .NET. Esta página mostra o que cada um oferece e como executá-lo. Os passos são os mesmos para todos, portanto vêm primeiro.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Sua primeira página web](walkthroughs/first-web-page.md), [Escrever um aplicativo Web com Blazor](walkthroughs/first-blazor-app.md), [Escrever uma API Web](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Criar, executar e parar {#create-run-and-stop}

1. Escolha **Arquivo > Novo > Solução**, procure o modelo (consulte [Tipos de projeto e linguagens](templates.md)), informe um nome, verifique o local e escolha **Criar**.
2. Verifique as portas em `Properties/launchSettings.json`. Consulte [Definir as portas](#set-the-ports).
3. Escolha **Compilar > Compilar Solução**.
4. Escolha **Depurar > Executar sem depuração**. O aplicativo inicia com `dotnet`. O servidor imprime o endereço em que escuta, por exemplo `Now listening on: http://localhost:5101`. Onde esse texto aparece no IDE não foi verificado para esta página.
5. Abra esse endereço em um navegador. Se o perfil de inicialização em `launchSettings.json` tiver `"launchBrowser": true`, a página abre sozinha assim que o servidor responde. **Depurar > Executar** também faz isso. Os desenvolvedores do OpenDevelop testaram isso; eu não testei. O navegador também abre quando o programa não escreve nada enquanto inicia. Para que o servidor execute primeiro a página inicial, de modo que um ponto de interrupção nela pare antes de o navegador abrir, selecione **Solicitar a página inicial antes de abrir o navegador** na página **Inicialização do ASP.NET Core** das opções do projeto. Ela fica desativada por padrão.

Para parar em um ponto de interrupção, inicie com **Depurar > Executar**. Consulte [Depurar um aplicativo web](#debug-a-web-app).

## Definir as portas {#set-the-ports}

`Properties/launchSettings.json` contém os endereços em que o aplicativo escuta, uma lista para cada perfil (`http` e `https`). Na versão usada nesta página, um projeto criado no OpenDevelop pode receber a porta `0` em todos os endereços:

```json
"applicationUrl": "http://localhost:0"
```

O aplicativo então para na inicialização com a mensagem "Dynamic port binding is not supported when binding to localhost". Isso foi visto com **ASP.NET Core Web API**. Examine o arquivo em qualquer projeto web que você criar e substitua um `0` por um número fixo, por exemplo:

```json
"applicationUrl": "http://localhost:5100"
```

No perfil `https`, o valor tem dois endereços, por exemplo `"https://localhost:7100;http://localhost:5100"`. Salve o arquivo antes de executar o projeto. Os outros projetos desta página foram executados com portas definidas como números fixos dessa forma.

## Os tipos de projeto {#the-project-types}

| Modelo | O que você recebe | Execute-o e depois |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` que responde a toda solicitação com um texto | `GET /` retorna `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` com um ponto de extremidade `/weatherforecast`, um arquivo `.http`, um documento OpenAPI | `GET /weatherforecast` retorna JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` com páginas `.cshtml` e suas classes `.cshtml.cs` | `GET /` retorna a página Home |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` e `Views/` | `GET /` retorna a página Home |
| **Blazor Web App** | `Components/` com `App.razor`, um layout e páginas como `Counter.razor` | `GET /` retorna a página do aplicativo |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; é executado no navegador | `GET /` retorna a página que carrega o aplicativo |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` e `Services/GreeterService.cs` | responde a clientes gRPC |
| **Worker Service** | `Program.cs` e `Worker.cs`; nenhuma página web | registra uma linha a cada segundo |

Cada um deles compila e inicia a partir do OpenDevelop. A seguir há uma seção para cada um e depois os recursos que todos compartilham.

### Web API {#web-api}

`Program.cs` mapeia `GET /weatherforecast`, que retorna uma lista de cinco previsões como JSON. No ambiente Development, o modelo também disponibiliza um documento OpenAPI em `/openapi/v1.json`. O projeto tem um arquivo `.http` com uma solicitação de exemplo.

### Razor Pages e MVC {#razor-pages-and-mvc}

Ambos produzem páginas no servidor. Um projeto Razor Pages mantém cada página como um arquivo `.cshtml` com uma classe `.cshtml.cs` ao lado, e um layout compartilhado em `Pages/Shared`. Um projeto MVC tem `HomeController` em `Controllers/` e uma view para cada ação em `Views/Home`.

### Blazor {#blazor}

Um **Blazor Web App** renderiza seus componentes, como `Counter.razor`, no servidor. Um **Blazor WebAssembly Standalone App** não tem código de servidor próprio: o navegador baixa o runtime do .NET e executa os componentes. Em ambos, um componente é um arquivo `.razor` com marcação e um bloco `@code`. O editor trata arquivos `.razor` como Razor e arquivos `.razor.css` como CSS.

### gRPC {#grpc}

O serviço é descrito em `Protos/greet.proto`, e `Services/GreeterService.cs` o implementa. Uma solicitação simples de um navegador ao endereço do serviço recebe a resposta `400 Bad Request`, porque o endereço fala gRPC e não HTTP comum. Use um cliente gRPC para chamá-lo. Nenhum cliente foi testado para esta página.

### Worker Service {#worker-service}

Um serviço de trabalho é um programa que é executado em segundo plano e não tem página web. `Worker.cs` contém um loop que registra a hora uma vez por segundo, e `Program.cs` o inicia. Execute-o com **Depurar > Executar sem depuração**; as linhas de log aparecem na saída do console do programa.

A janela Novo Projeto pode listar dois modelos com o nome **Worker Service**. Um deles vem do pacote de modelos do Microsoft identity, se esse pacote estiver instalado no seu SDK do .NET, e é um projeto diferente e mais antigo. Selecione a entrada cujo nome curto é `worker`; a janela mostra o nome curto abaixo da descrição do modelo.

## Depurar um aplicativo web {#debug-a-web-app}

Coloque um ponto de interrupção no código que trata uma solicitação, por exemplo em uma linha do manipulador `/weatherforecast` de um projeto Web API, e escolha **Depurar > Executar**. Quando o aplicativo estiver no ar, envie uma solicitação de um navegador ou do arquivo `.http`. O depurador para na linha, e o painel **Variáveis Locais** mostra as variáveis do manipulador. Em um projeto Web API testado, o painel listou `index` e `summaries`. Continue com os comandos descritos em [Depuração](debugging.md).

O código da própria página é depurado no Chrome, no Edge ou no Chromium. O Arc não é suportado. Para usar outro navegador Chromium, defina a variável `CHROME_PATH` com o programa dele antes de iniciar o OpenDevelop. Não testei isso.

O navegador inicia com um perfil novo e vazio, portanto você não está conectado a nenhum site ali. O Edge abre como convidado, porque caso contrário ele se conecta com a conta corporativa do Windows e sincroniza os seus dados. O OpenDevelop exclui o perfil quando a depuração termina. Li isso no código e não testei.

## Depurar no Firefox {#debug-in-firefox}

O suplemento **Depurador do Firefox**, de [Suplementos extras](extra-addins.md), depura uma página no Firefox e em navegadores baseados nele. Ele precisa do [Node.js](https://nodejs.org/). Serve para uma pasta que você abriu com o arquivo `.vscode/launch.json` dela. Adicione uma configuração com `"type": "firefox"` e `"request": "launch"`, com `"file"` para uma página no disco, ou `"url"` e `"webRoot"` para uma página de um servidor. Depois escolha **Depurar > Executar**. Uma configuração `attach` não é compatível. Um ponto de interrupção em código executado enquanto a página carrega pode ser ignorado na primeira vez. Recarregue a página.

No Ubuntu, o Firefox é um snap e não consegue ler o perfil temporário. A depuração então termina com "connect ECONNREFUSED" e o Firefox permanece aberto. Defina `"tmpDir"` na configuração como uma pasta no seu workspace.

Os desenvolvedores depuraram uma página com uma build anterior no macOS com o Zen. Eu não testei.

## Editar os arquivos de um projeto web {#editing-the-files-of-a-web-project}

O editor colore arquivos `.razor` como Razor, arquivos `.razor.css` como CSS e arquivos `.cs` como C#. A conclusão de código dentro de arquivos `.razor` e `.cshtml` e o Hot Reload de um aplicativo web em execução não foram testados para esta página.

## Publicar {#publish}

No painel **Projetos**, clique com o botão direito no projeto web e escolha **Publicar em Pasta...**. O comando existe para projetos ASP.NET Core. Outros programas têm [**Publicar…**](publishing.md). Segundo o código por trás dele, ele pede um perfil, uma configuração e uma pasta de saída (o padrão é `bin/Release/publish`), executa `dotnet publish` e abre a pasta quando tem êxito. Ele consegue ler perfis `.pubxml`. Uma publicação não foi executada para esta página. Para outros destinos, como contêineres ou serviços de nuvem, execute `dotnet publish` no [Terminal](terminal.md) com as opções de que o destino precisa.

## Não abordado {#not-covered}

Outros modelos web da janela Novo Projeto, por exemplo os com Microsoft identity, Angular ou React, não foram executados para esta página.
