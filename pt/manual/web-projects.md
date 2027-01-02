# Projetos Web

O OpenDevelop cria, compila e executa os tipos de projeto ASP.NET Core do SDK .NET. Esta página mostra o que cada um lhe dá e como executá-lo. Os passos são os mesmos para todos, por isso vêm primeiro.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [A sua primeira página web](walkthroughs/first-web-page.md), [Escrever uma aplicação Web com Blazor](walkthroughs/first-blazor-app.md), [Escrever uma API Web](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Criar, executar e parar {#create-run-and-stop}

1. Escolha **Ficheiro > Novo > Solução**, procure o modelo (consulte [Tipos de projeto e linguagens](templates.md)), introduza um nome, verifique a localização e escolha **Criar**.
2. Verifique as portas em `Properties/launchSettings.json`. Consulte [Definir as portas](#set-the-ports).
3. Escolha **Compilar > Compilar solução**.
4. Escolha **Depurar > Executar sem depurador**. A aplicação arranca com o `dotnet`. O servidor escreve o endereço em que escuta, por exemplo `Now listening on: http://localhost:5101`. Onde esse texto aparece no IDE não foi verificado para esta página.
5. Abra esse endereço num browser. Se o perfil de arranque em `launchSettings.json` tiver `"launchBrowser": true`, a página abre-se por si assim que o servidor responder. **Depurar > Executar** também o faz. Os programadores do OpenDevelop testaram isto; eu não o experimentei. O browser também se abre quando o programa não escreve nada enquanto arranca. Para fazer com que o servidor execute primeiro a página inicial, de modo que um ponto de interrupção aí pare antes de o browser se abrir, selecione **Pedir a página inicial antes de abrir o browser** na página **Arranque do ASP.NET Core** das opções do projeto. Está desativada por predefinição.

Para parar num ponto de interrupção, arranque antes com **Depurar > Executar**. Consulte [Depurar uma aplicação Web](#debug-a-web-app).

## Definir as portas {#set-the-ports}

`Properties/launchSettings.json` contém os endereços em que a aplicação escuta, uma lista para cada perfil (`http` e `https`). Na versão utilizada para esta página, um projeto criado no OpenDevelop pode obter a porta `0` em todos os endereços:

```json
"applicationUrl": "http://localhost:0"
```

A aplicação para então no arranque com a mensagem "Dynamic port binding is not supported when binding to localhost". Isto foi observado com **ASP.NET Core Web API**. Veja o ficheiro em qualquer projeto Web que criar e substitua um `0` por um número fixo, por exemplo:

```json
"applicationUrl": "http://localhost:5100"
```

No perfil `https`, o valor tem dois endereços, por exemplo `"https://localhost:7100;http://localhost:5100"`. Guarde o ficheiro antes de executar o projeto. Os outros projetos desta página foram executados com portas definidas como números fixos desta forma.

## Os tipos de projeto {#the-project-types}

| Modelo | O que obtém | Execute-o e depois |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` que responde a todos os pedidos com um texto | `GET /` devolve `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` com um endpoint `/weatherforecast`, um ficheiro `.http` e um documento OpenAPI | `GET /weatherforecast` devolve JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` com páginas `.cshtml` e as respetivas classes `.cshtml.cs` | `GET /` devolve a página Home |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` e `Views/` | `GET /` devolve a página Home |
| **Blazor Web App** | `Components/` com `App.razor`, um esquema e páginas como `Counter.razor` | `GET /` devolve a página da aplicação |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; é executada no browser | `GET /` devolve a página que carrega a aplicação |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` e `Services/GreeterService.cs` | responde a clientes gRPC |
| **Worker Service** | `Program.cs` e `Worker.cs`; sem página Web | regista uma linha a cada segundo |

Cada um deles compila e arranca a partir do OpenDevelop. Segue-se uma secção para cada um e depois as funcionalidades que todos partilham.

### Web API {#web-api}

`Program.cs` mapeia `GET /weatherforecast`, que devolve uma lista de cinco previsões em JSON. No ambiente Development, o modelo também disponibiliza um documento OpenAPI em `/openapi/v1.json`. O projeto tem um ficheiro `.http` com um pedido de exemplo.

### Razor Pages e MVC {#razor-pages-and-mvc}

Ambos produzem páginas no servidor. Um projeto Razor Pages mantém cada página como um ficheiro `.cshtml` com uma classe `.cshtml.cs` junto a ele, e um esquema partilhado em `Pages/Shared`. Um projeto MVC tem `HomeController` em `Controllers/` e uma vista para cada ação em `Views/Home`.

### Blazor {#blazor}

Uma **Blazor Web App** apresenta os seus componentes, como `Counter.razor`, no servidor. Uma **Blazor WebAssembly Standalone App** não tem código de servidor próprio: o browser transfere o runtime .NET e executa os componentes. Em ambas, um componente é um ficheiro `.razor` com marcação e um bloco `@code`. O editor trata os ficheiros `.razor` como Razor e os ficheiros `.razor.css` como CSS.

### gRPC {#grpc}

O serviço é descrito em `Protos/greet.proto`, e `Services/GreeterService.cs` implementa-o. Um pedido simples de um browser para o endereço do serviço obtém a resposta `400 Bad Request`, porque o endereço fala gRPC e não HTTP normal. Utilize um cliente gRPC para o chamar. Não foi experimentado nenhum cliente para esta página.

### Worker Service {#worker-service}

Um worker service é um programa executado em segundo plano e sem página Web. `Worker.cs` contém um ciclo que regista a hora uma vez por segundo, e `Program.cs` arranca-o. Execute-o com **Depurar > Executar sem depurador**; as linhas de registo aparecem na saída de consola do programa.

A janela Novo projeto pode apresentar dois modelos com o nome **Worker Service**. Um deles vem do pacote de modelos do Microsoft identity, se esse pacote estiver instalado no seu SDK .NET, e é um projeto mais antigo e diferente. Selecione a entrada cujo nome curto é `worker`; a janela mostra o nome curto abaixo da descrição do modelo.

## Depurar uma aplicação Web {#debug-a-web-app}

Coloque um ponto de interrupção no código que trata um pedido, por exemplo numa linha do handler `/weatherforecast` de um projeto Web API, e escolha **Depurar > Executar**. Quando a aplicação estiver ativa, envie um pedido a partir de um browser ou do ficheiro `.http`. O depurador para na linha e o painel **Variáveis locais** mostra as variáveis do handler. Num projeto Web API experimentado, o painel apresentou `index` e `summaries`. Continue com os comandos descritos em [Depuração](debugging.md).

O código próprio da página é depurado no Chrome, Edge ou Chromium. O Arc não é suportado. Para utilizar outro browser Chromium, defina a variável `CHROME_PATH` com o respetivo programa antes de arrancar o OpenDevelop. Não experimentei isto.

O browser arranca com um perfil novo e vazio, pelo que não tem sessão iniciada em nenhum site. O Edge abre-se como convidado, porque de outro modo inicia sessão com a conta de trabalho do Windows e sincroniza os seus dados. O OpenDevelop elimina o perfil quando a depuração termina. Li isto no código e não o experimentei.

## Depurar no Firefox {#debug-in-firefox}

O suplemento **Depurador do Firefox**, de [Suplementos adicionais](extra-addins.md), depura uma página no Firefox e nos navegadores baseados nele. Precisa do [Node.js](https://nodejs.org/). Destina-se a uma pasta que abriu com o respetivo ficheiro `.vscode/launch.json`. Adicione uma configuração com `"type": "firefox"` e `"request": "launch"`, com `"file"` para uma página em disco, ou `"url"` e `"webRoot"` para uma página de um servidor. Depois escolha **Depurar > Executar**. Uma configuração `attach` não é suportada. Um ponto de interrupção em código executado enquanto a página carrega pode ser falhado da primeira vez. Recarregue a página.

Em Ubuntu, o Firefox é um snap e não consegue ler o perfil temporário. A depuração termina então com "connect ECONNREFUSED" e o Firefox permanece aberto. Defina `"tmpDir"` na configuração para uma pasta na sua área de trabalho.

Os programadores depuraram uma página com uma compilação anterior em macOS com o Zen. Eu não o experimentei.

## Editar os ficheiros de um projeto Web {#editing-the-files-of-a-web-project}

O editor colore os ficheiros `.razor` como Razor, os ficheiros `.razor.css` como CSS e os ficheiros `.cs` como C#. A conclusão de código em ficheiros `.razor` e `.cshtml` e o Hot Reload de uma aplicação Web em execução não foram experimentados para esta página.

## Publicar {#publish}

No painel **Projetos**, clique com o botão direito no projeto Web e escolha **Publicar para pasta**. O comando existe para projetos ASP.NET Core. Os outros programas têm antes [**Publicar**](publishing.md). Segundo o código por trás dele, pede um perfil, uma configuração e uma pasta de saída (a predefinição é `bin/Release/publish`), executa o `dotnet publish` e abre a pasta quando é bem-sucedido. Consegue ler perfis `.pubxml`. Não foi executada uma publicação para esta página. Para outros destinos, como contentores ou serviços na nuvem, execute o `dotnet publish` com as opções de que o destino necessite no [Terminal](terminal.md).

## Não abrangido {#not-covered}

Outros modelos Web da janela Novo projeto, por exemplo os com Microsoft identity, Angular ou React, não foram executados para esta página.
