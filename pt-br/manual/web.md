---
description: Use o IDE OpenDevelop gratuito no Chrome ou no Edge sem instalá-lo. O que funciona, o que não funciona, onde o navegador guarda os seus arquivos e como não perdê-los.
---

# OpenDevelop no navegador

A versão web é o IDE em uma página web: [ide.opendevelop.net](https://ide.opendevelop.net/). Não há nada para instalar, nem mesmo o .NET. O editor, o compilador e os seus programas são executados no navegador, no seu computador. [Crie um novo projeto](#make-a-project) sempre que quiser experimentar uma ideia. Você também pode [abrir um repositório do GitHub](#open-a-repository) pelo endereço dele.

::: warning Esta é uma versão prévia
É um build de desenvolvimento. Ela pode ser mais nova que o último lançamento e não é tão estável quanto a versão de desktop. Mantenha os projetos importantes em [uma pasta do seu computador](#where-your-files-are) ou envie-os ao GitHub. Para o trabalho diário, [instale o OpenDevelop](installation.md).
:::

## Quando usar a versão de desktop {#desktop-version}

A versão web é boa para experimentar uma ideia em um projeto novo a qualquer momento, para examinar um repositório e para programas pequenos. [Instale a versão de desktop](installation.md) quando você quiser:

- executar programas ASP.NET Core ou executar testes de unidade
- alterar o código enquanto o programa é executado, com Hot Reload
- publicar um programa
- trabalhar com agentes de programação no painel **Chat** ou instalar suplementos
- usar um servidor Git que não seja o GitHub

[Esta tabela](../features/mobile-and-web.md#at-a-glance) compara todas as versões, e [a lista abaixo](#what-does-not-work) tem os detalhes.

## Código aberto, sem servidor oculto {#open-source}

- **Qualquer pessoa pode obter o código.** O OpenDevelop é de código aberto sob a licença MIT, incluindo a versão web: aqui está [o código-fonte dela](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) e aqui está [o site pronto](https://github.com/lextudio/opendevelop-web). Você pode lê-lo, compilá-lo, alterá-lo e [colocá-lo no seu próprio servidor](web-server.md). O histórico do repositório do site informa o commit do OpenDevelop a partir do qual cada atualização foi compilada.
- **Todo o trabalho em um programa, em uma página.** Crie um projeto ou clone um, edite-o, projete as janelas dele, compile, execute e depure, e envie as suas alterações. [A tabela abaixo](#project-types) diz o que funciona para cada projeto.
- **Tudo é executado no sandbox do navegador.** O IDE, os compiladores e os seus programas são WebAssembly no Chrome ou no Edge. Não há nenhuma conta nossa.
- **O servidor faz duas coisas.** Ele envia os arquivos do site. E, quando você usa o Git com o GitHub, ele repassa as solicitações do Git, porque o GitHub não responde a páginas de outros sites. O que você clona ou envia passa por ele, mas ele não tem código que armazene isso. A [página de privacidade](../privacy.md#opendevelop-in-the-browser) diz o que o Cloudflare pode registrar. Você também pode ler [o programa dele](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Você não precisa confiar apenas na nossa palavra. Abra as ferramentas de desenvolvedor do navegador e observe a guia **Network**. Além do próprio site, o IDE acessa o nuget.org e as origens de pacotes que você adicionou, quando você pesquisa ou restaura pacotes. As solicitações do Git vão para o site, em endereços que começam com `/github/`. Um programa que você executa pode acessar outros servidores por conta própria. Consulte a [página de privacidade](../privacy.md#opendevelop-in-the-browser).

## Do que você precisa {#what-you-need}

- Um Chrome ou Edge atual em um computador, com a aceleração gráfica ativada. Firefox, Safari e telefones não funcionam.
- Uma tela de 1440 × 900 ou mais. Para os designers, 1920 × 1080 é melhor. Esses são os tamanhos depois da escala do seu sistema: uma tela de 2880 × 1800 a 200 % conta como 1440 × 900. A página não inicia em uma tela cujo lado menor é inferior a 500.
- Uma boa conexão para a primeira visita: cerca de 90 MB antes de a janela aparecer e cerca de 130 MB a mais quando você abre o primeiro projeto, para o SDK do .NET, o build e o serviço de C#. Esses números são calculados a partir dos arquivos do site. O navegador guarda os arquivos, portanto as visitas posteriores iniciam mais rápido.

Em uma tela menor, abra espaço para o designer: ative a [ocultação automática](windows.md) para painéis como **Saída** e **Alterações do Git**, ou feche-os.

Se o navegador ou a tela não puderem executar o OpenDevelop, a página diz o que falta antes de o download grande começar e traz um link para a versão de desktop.

## Experimentar uma ideia em um projeto novo {#make-a-project}

Quando quiser experimentar algo, crie um projeto novo. Não é preciso login, instalação nem uma pasta do seu computador. Escolha o modelo adequado:

| Para experimentar | Modelo |
|---|---|
| Um trecho de código, um algoritmo ou um pacote NuGet | **Console App** |
| Uma janela com XAML | **OpenAvalon WPF Application** |
| Um formulário com controles | **OpenAvalon Windows Forms App** |
| Código que vários programas compartilham | **Class Library** |

Cada um existe para C#, Visual Basic e F#. [Esta tabela](#project-types) diz o que funciona para cada um.

Para um programa de console, estes são os passos. Eles diferem [dos da versão de desktop](first-project.md).

1. Escolha **Arquivo > Novo > Solução**, selecione **Console App** e escolha **Avançar**. Se a lista for curta, ela só tem os modelos que você usou antes: escolha **Todos os tipos de projeto**.
2. Informe o nome `HelloWorld`. Mantenha o local `/home/OpenDevelop Projects`, que fica no navegador, ou informe uma pasta do seu computador abaixo de `/folders`: consulte [abaixo](#open-a-folder-of-your-computer).
3. Deixe **Criar diretório para a solução** selecionado e escolha **Criar**. Um projeto que fica diretamente em `/home` ou `/folders` não compila.
4. No primeiro projeto, a página baixa o SDK do .NET e diz **Loading the .NET SDK…**. Espere até o projeto aparecer no painel **Projetos**. Então o arquivo-fonte principal dele se abre.
5. Pressione Ctrl+F5. O programa é compilado e executado no painel **Terminal**, pois não há janela de console.
6. Pressione F5 para depurá-lo. O depurador é um feito para o navegador e [consegue fazer menos](#what-does-not-work) que o da versão de desktop.

O Chrome e o Edge reservam alguns atalhos para si, como Ctrl+N, Ctrl+T e Ctrl+W. Use os menus para esses comandos.

Um projeto WPF ou Windows Forms inicia do mesmo modo. A janela ou o formulário dele abre no designer, exceto no caso de um formulário em F#, e [o programa é executado em uma aba própria](#run-a-wpf-program).

Para experimentar um pacote, escolha **Projeto > Gerenciar Pacotes...**. Para manter o projeto, [copie-o para o seu disco ou envie-o](#where-your-files-are).

### Se você está aprendendo C# {#learn-csharp}

Você pode escrever e executar o seu primeiro programa sem preparar um computador para isso. Não precisa de Visual Studio, de Visual Studio Code, de SDK do .NET nem de conta: abra a página, crie um **Console App** e pressione Ctrl+F5. A conclusão, as marcas de erro e um depurador com pontos de interrupção estão disponíveis desde o começo. Isso também ajuda em um computador em que você talvez não possa instalar programas, se ele tiver o Chrome ou o Edge.

O Visual Studio Code também tem uma versão web, mas ela é feita para ler e editar. A [documentação](https://code.visualstudio.com/docs/setup/vscode-web) dele diz que o terminal e o depurador não estão disponíveis ali e recomenda o aplicativo de desktop, o GitHub Codespaces ou um túnel para outro computador para executar código. O OpenDevelop compila, executa e depura o seu programa na própria página, sem nenhum computador por trás.

Antes de começar, saiba disto: a primeira visita é [um download grande](#what-you-need), e os seus programas ficam apenas neste navegador até você [salvá-los em outro lugar](#where-your-files-are).

## Testar um exemplo {#try-a-sample}

1. Escolha **Arquivo > Abrir > Projeto/Solução**. A janela começa na pasta `samples`.
2. Abra `Menu` e selecione `Menu.csproj`. O OpenDevelop pergunta se você confia na pasta; escolha **Confiar na Pasta**.
3. Pressione Ctrl+F5. O programa é compilado e executado no painel **Terminal**, onde ele pede o seu nome.
4. Para depurá-lo, defina um ponto de interrupção em `Program.cs` e pressione F5. Consulte [Depuração](debugging.md).

Os outros exemplos são `FSharp`, `VisualBasic` e `Mouse`.

## Abrir um repositório do GitHub {#open-a-repository}

### A partir do IDE {#from-the-ide}

1. Escolha **Arquivo > Abrir repositório do GitHub**, ou o botão na Página Inicial.
2. [Faça login](#github-sign-in). A janela então lista os seus repositórios.
3. Selecione um, ou informe `owner/name` ou um endereço do github.com em **Repositório**. Você pode escolher outro branch.
4. Escolha **Clonar**. O OpenDevelop clona o repositório com os submódulos e o abre.

### Por um endereço {#by-an-address}

Coloque o proprietário e o nome do repositório depois de `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Abra esse endereço no Chrome ou no Edge. Enquanto o IDE carrega, a página pede que você faça login no GitHub. Escolha **Entrar** e autorize o aplicativo **OpenDevelop Web** na janela que se abre. Consulte [Fazer login no GitHub](#github-sign-in).
2. O repositório é clonado com os submódulos, e a página mostra o progresso. **Cancelar** o interrompe.
3. O OpenDevelop pergunta se você confia na pasta. Depois abre a solução. Se não houver nenhuma, abre um projeto ou o README.

O clone fica em `/home/repos/<owner>/<repository>`, no navegador. Se você abrir o mesmo endereço novamente, o OpenDevelop abre esse clone com as suas alterações e não o baixa de novo. Para obter novos commits, use `git pull`.

### Criar um link para o seu próprio repositório {#link-to-your-repository}

Com um endereço assim no seu README, outras pessoas podem abrir o seu projeto sem instalar nada. Copie esta linha e coloque o proprietário e o nome do seu repositório:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Os visitantes precisam do Chrome ou do Edge em um computador e precisam fazer login no GitHub, também para um repositório público. Informe isso ao lado do link.
- Abra o link você mesmo primeiro e compile o projeto ali. [Nem todo projeto funciona](#project-types).

## Usar o Git {#git}

[Alterações do Git e Git Workbench](git.md) funcionam como na versão de desktop: adicione ao stage, faça commit, compare arquivos e veja o histórico ali. Você também pode digitar comandos `git` no painel **Terminal**. É o [próprio Git](https://github.com/lextudio/web-git), versão 2.98, na página. Antes do seu primeiro commit, diga ao Git quem você é e use o nome e o endereço que os commits devem mostrar:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Depois, na pasta do repositório:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Branches, `merge`, `rebase`, `stash`, `tag`, `submodule` e clones com `--depth` também funcionam. O que precisa de outro programa não funciona: hooks, SSH, Git LFS, um paginador e um editor. Portanto, informe a mensagem de um commit com `-m`.

Quando você e outra pessoa fizeram commits, `git pull` pergunta como juntá-los. Use `git pull --rebase` ou `git pull --no-rebase`.

Para usar o Git em um projeto novo, digite `git init` na pasta dele. Os projetos novos não têm `.gitignore`, portanto crie um com as linhas `bin/`, `obj/` e `.od/` antes do primeiro `git add .`.

- Apenas repositórios do github.com funcionam, por HTTPS. Um endereço SSH do GitHub é usado como um de HTTPS.
- Não há Git em [uma pasta do seu computador](#open-a-folder-of-your-computer), porque o `.git` dela fica fora da página. Use o Git do seu computador ali.
- O repositório inteiro precisa caber na memória do navegador, e um push pode ter no máximo cerca de 100 MB.
- Um repositório que abre pode ainda assim não compilar. Com um projeto Uno Platform, a restauração dos pacotes ficou sem memória.

### Fazer login no GitHub {#github-sign-in}

Tudo o que vai para o GitHub precisa de login: clonar, também de um repositório público, `git pull` e `git push`. A página o pede quando é necessário, e você faz login na própria página do GitHub. Você também pode fazer login por conta própria: escolha **Entrar** na extremidade direita da linha de menus. Uma tabela mostra o que funciona sem login e com ele. Depois, a sua foto e o seu nome aparecem ali, com um menu para gerenciar o acesso e sair.

O **OpenDevelop Web** é um GitHub App, e o site não guarda nenhuma conta nem senha. O login fica apenas na memória da página. Ele termina quando você fecha ou recarrega a página, e depois de oito horas no máximo.

| Para fazer isto | Você precisa de |
|---|---|
| Clonar um repositório público | O login |
| Clonar um repositório privado | O login e o aplicativo instalado para esse repositório |
| Fazer push | O login, o aplicativo instalado para esse repositório e o direito de gravar nele |

Quando o aplicativo não está instalado para um repositório, escolha **Gerenciar acesso aos repositórios** no menu abaixo do seu nome. A mensagem de erro do `git` também tem o endereço. O GitHub permite escolher quais repositórios o aplicativo pode usar. Para alterar o repositório de outra pessoa, faça um fork no GitHub primeiro e abra o seu fork.

Você não precisa de login para projetos novos, para pastas do seu computador, para commits, nem para editar, compilar, executar e depurar.

Os desenvolvedores testaram **Entrar** e **Abrir repositório do GitHub** com um programa que faz o papel do GitHub, ainda não com o próprio GitHub.

## Quais projetos funcionam {#project-types}

**Arquivo > Novo > Solução** oferece todos os tipos desta tabela, exceto os dois últimos. Um programa de console ou biblioteca novo é para o .NET 11, e um programa WPF novo é para o .NET 10, a menos que você escolha outro **Framework**. Os dois tipos são executados.

| Projeto | Editar | Compilar | Projetar | Executar | Depurar |
|---|---|---|---|---|---|
| **Console App** em C#, Visual Basic ou F# | Sim | Sim | | Sim, no painel **Terminal** | Sim |
| **Class Library** em C#, Visual Basic ou F# | Sim | Sim | | A partir de um programa que a usa | A partir de um programa de console que a usa |
| **OpenAvalon WPF Application** em C# ou Visual Basic | Sim | Sim | Sim | Sim, em [uma aba própria](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** em F# | Sim | Sim | Não testado | Sim, em [uma aba própria](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** em C# ou Visual Basic | Sim | Sim | [Sim](#design-a-form) | Sim, em [uma aba própria](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** em F# | Sim | Sim | Não, escreva o formulário em código | Sim, em [uma aba própria](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| Projetos de teste (xUnit, NUnit, MSTest) | Sim | Sim | | Não | Não |
| ASP.NET Core e Node.js | Como texto | Não | | Não | Não |

Você pode abrir projetos existentes dos dois últimos tipos, mas use a [versão de desktop](installation.md) para executá-los.

## Projetar um formulário do Windows Forms {#design-a-form}

Um novo projeto Windows Forms abre o formulário no [designer](designers.md#windows-forms-programs), com o código-fonte abaixo dele. Arraste controles do painel **Caixa de Ferramentas** para o formulário, altere-os no painel **Propriedades** e clique duas vezes em um botão para escrever o manipulador de clique dele.

- **Compile um projeto novo uma vez.** Até então, uma linha abaixo do formulário pode dizer que o tipo `System.ComponentModel.Container` não foi encontrado. A compilação a remove.
- Os controles do seu próprio projeto também aparecem no formulário depois de uma compilação.

## Executar um programa WPF ou Windows Forms {#run-a-wpf-program}

Pressione Ctrl+F5, ou escolha **Depurar > Executar sem depuração**. O programa abre em uma nova aba do navegador.

- Se nenhuma aba abrir, o navegador a bloqueou. Clique no link **Show** com o nome do programa, que então aparece na página do IDE.
- Todas as janelas do programa ficam nessa única aba. O programa termina quando você fecha a última janela dele ou a aba.
- Os arquivos que o programa alterou voltam ao IDE quando ele termina dessa forma. Se você o parar pelo IDE, essas alterações são perdidas.
- Uma aba em segundo plano fica parada, portanto um programa que você não está depurando espera enquanto você olha o IDE.
- Quem desenha as janelas é a versão do OpenAvalon da própria página, não a versão que o seu projeto nomeia.
- No Windows Forms, a aba é a tela: cada formulário tem uma barra de título nela, e você pode mover, redimensionar, maximizar e minimizar o formulário ali, mas não movê-lo para fora. Arrastar e soltar funciona dentro do programa, não de ou para outras janelas.

### Depurar um programa WPF ou Windows Forms {#debug-a-wpf-program}

Pressione F5. O programa abre em uma janela própria do navegador, para que você possa colocá-la ao lado do IDE. Pontos de interrupção, variáveis locais e a execução passo a passo funcionam como em um programa de console, e a janela do programa não recebe entrada enquanto ele está parado. Shift+F5 encerra o programa e fecha a janela dele.

**Depurar > Interromper** só para um programa assim quando algo acontece na janela dele, por exemplo quando você clica em um botão.

Em um projeto F# para WPF, um erro no XAML aparece apenas na saída da compilação. O painel **Lista de Erros** diz somente que a compilação falhou.

## Abrir uma pasta do seu computador {#open-a-folder-of-your-computer}

1. Escolha **Arquivo > Abrir > Projeto/Solução** e depois **Open a folder of this computer...**. Você também pode soltar a pasta sobre a página.
2. O navegador pergunta se a página pode ver e alterar os arquivos. Permita.
3. A pasta agora está em `/folders`, com o próprio nome. Abra o seu projeto ali.

O que você salva vai para o seu disco, e o que outros programas alteram ali chega à página. Se um arquivo mudou dos dois lados, o OpenDevelop pergunta qual manter. Se você excluir mais de dez arquivos, ele pergunta antes de excluí-los no disco.

- `bin`, `obj`, `.git` e `node_modules` não são trocados. Portanto, [não há Git](#git) em uma pasta assim.
- Uma pasta pode ter até 20,000 arquivos e 1 GB. Arquivos com mais de 100 MB são deixados de fora.
- Na próxima visita, o navegador pode pedir a permissão novamente.

## Onde ficam os seus arquivos {#where-your-files-are}

| Arquivos | Onde | Quando somem |
|---|---|---|
| Uma pasta do seu computador que você abriu | No seu disco | Como com qualquer outro programa |
| Todo o resto: projetos novos, clones de repositórios, pacotes, configurações | Neste navegador, neste computador, para este endereço | Quando você exclui os dados do navegador para `ide.opendevelop.net`, ou fecha uma janela privada |

**Limpar os dados do site exclui os seus projetos e clones, com todos os commits dos quais você não fez push.** Nada é armazenado em um servidor nosso, portanto ninguém pode recuperá-los, e outro navegador ou computador não os mostra. Envie os seus commits com `git push`, ou copie o projeto para o seu disco a tempo. Para mover um projeto do navegador para o seu disco, abra uma pasta do seu computador e copie o projeto no painel **Terminal**, por exemplo com `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Use uma única aba. Uma segunda diz que o OpenDevelop está aberto em outra aba e não guarda as suas alterações.

## O que funciona {#what-works}

- Editar C# e Visual Basic com conclusão e marcas de erro. F# tem apenas cores.
- Compilar, executar e depurar programas de console em C#, Visual Basic e F#, com pontos de interrupção condicionais, execução passo a passo, a pilha de chamadas, variáveis e exceções.
- Projetar janelas WPF de projetos que usam o [OpenAvalon](../ui-framework/use-openavalon.md) e [executar e depurar esses programas](#run-a-wpf-program) em C#, Visual Basic e F#. O designer não foi testado com projetos F#.
- [Projetar formulários do Windows Forms](#design-a-form) em C# e Visual Basic e [executar e depurar os programas](#run-a-wpf-program) em C#, Visual Basic e F#, em projetos que usam o OpenAvalon.
- [Clonar um repositório do GitHub](#open-a-repository) e [usar o Git](#git) no IDE e no painel **Terminal**.
- Restaurar pacotes NuGet do nuget.org. Outra origem de pacotes só funciona se permitir que páginas web a leiam (CORS).
- Examinar assemblies com o [descompilador](assemblies.md). Para obter o código, clique com o botão direito na pasta **Código-fonte** do assembly e escolha **Baixar código-fonte (.zip)**. O arquivo tem todos os arquivos C#, mas nenhum arquivo de projeto nem recursos, portanto você não pode compilá-lo como está.
- Usar o painel **Terminal** com um pequeno conjunto de comandos, entre eles `dotnet build` e `dotnet run`. Digite `help` para ver os outros.

## O que a versão de desktop tem e esta não tem {#what-does-not-work}

- **Seu programa:** programas ASP.NET Core não são executados. Um programa não pode iniciar outros nem abrir soquetes de rede. Não há `dotnet publish`: para publicar um programa, use a versão de desktop. Arquivos C# sem um projeto não são executados.
- **Depurador:** sem Hot Reload, sem anexar, sem despejos de memória, sem **Definir a próxima instrução**, sem lambdas em inspeções e sem entrar em código sem símbolos, como o do próprio .NET.
- **Testes:** o painel **Testes de unidade** não os executa.
- **Git:** o único servidor é o [GitHub](#git), e não há hooks, SSH nem Git LFS.
- **Ferramentas:** sem Chat, C# e F# Interactive, ferramentas para Android e iOS ou servidores de linguagem para outras linguagens. Você não pode instalar suplementos.
- **SDK:** a página tem um SDK do .NET 11. Você não pode escolher outro.

## Arquivos de projeto que pedem algo ao sistema {#msbuild}

Um projeto pode ter condições para o sistema operacional e etapas que iniciam outros programas. Na versão web, o MSBuild vê isto:

| Expressão | Valor |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, também com `'Linux'` ou `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

O separador de diretórios é `/`. Não confie em `$(NETCoreSdkRuntimeIdentifier)` aqui: o valor dele não diz nada sobre o navegador e pode mudar.

Portanto, uma condição como `'$(OS)' != 'Windows_NT'` é verdadeira, mas não há shell nem comando do sistema. Uma tarefa `Exec`, ou outra tarefa que inicie um programa como Git ou npm, falha com o erro MSB6003, que diz que `sh` não pôde ser executado. Com `ContinueOnError="true"`, é um aviso, e a compilação continua.

Para deixar essa etapa de fora somente na versão web, pergunte pelo navegador:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

No desktop, a etapa é executada como antes. Verifiquei os valores acima, essa condição e o erro no site público em 26 de dezembro de 2026, com o SDK do .NET 11.0.101, e a condição também no macOS, onde a etapa é executada.

## Execute apenas código em que você confia {#only-run-code-that-you-trust}

Um programa recebe apenas os arquivos da solução aberta. Mas ele é executado no mesmo endereço do IDE, e o código nele que usa as funções do próprio navegador pode ler e alterar tudo o que o navegador guarda para esse endereço: os seus outros projetos ali e as configurações. Portanto, examine um projeto de outra pessoa antes de executá-lo, como faria no desktop. Consulte [Por que o OpenDevelop pergunta se você confia em uma pasta](workspace-trust.md).

## Se ele parar {#if-it-stops}

- Quando o OpenDevelop para por causa de um erro, a página reinicia sozinha. Se isso acontecer duas vezes em três minutos, ela oferece **Start again** e **Start with nothing open**.
- Os arquivos salvos são mantidos. O texto que você não tinha salvado também volta, mesmo depois que você fechou a aba. O texto que não pôde ser recuperado fica em uma pasta `/home/unsaved-` com a hora no nome.
- Quando há uma nova versão do site, a página avisa. **Load it now** mantém os seus arquivos.

## Usar o seu próprio servidor {#use-your-own-server}

Você pode [colocar a versão web no seu próprio servidor](web-server.md), por exemplo para decidir você mesmo quando ela muda.

## Licenças e privacidade {#licenses-and-privacy}

Consulte as [licenças](https://ide.opendevelop.net/licenses/) de tudo o que a página envia. O Git tem uma licença própria, a GPL 2, e [o código-fonte dele também é público](https://github.com/lextudio/web-git). Consulte também a [página de privacidade](../privacy.md#opendevelop-in-the-browser).

## O que foi testado {#what-was-tried}

Em 23 de dezembro de 2026, testei um build de desenvolvimento no Chrome no macOS: o exemplo, a compilação, a execução e os pontos de interrupção nas três linguagens, uma pasta do computador, o descompilador, uma atualização de pacote, arquivos salvos depois de um recarregamento e a segunda aba. Em 26 de dezembro de 2026, testei o site público no macOS, em um navegador baseado no Chromium que faz parte de outro programa: o exemplo em C# com um ponto de interrupção e execução passo a passo, um novo projeto de console, comandos no painel **Terminal** e um novo projeto WPF em C#. Alterei a janela dele no XAML, vi a alteração no designer, executei o programa e o depurei com um ponto de interrupção no manipulador de clique de um botão. Os arquivos ainda estavam lá depois de um recarregamento. Esse navegador não consegue abrir pastas do computador e não abriu a aba do programa por conta própria, portanto não testei essas duas coisas no site público.

Os desenvolvedores também executaram e depuraram um programa WPF em C# no site público, no Ardia, outro navegador baseado no Chromium. Em F#, executaram e depuraram um programa assim no site pronto antes de ele ser publicado. Não depuraram um programa WPF em Visual Basic. O restante desta página vem do código-fonte da versão web e dos desenvolvedores dela, cujos testes automáticos também abrangem o designer do WPF e a execução de um programa WPF. O Edge, o Windows e o Linux não foram testados. Em 27 de dezembro de 2026, testei a versão seguinte no site público, no mesmo navegador: um repositório público aberto pelo endereço, `git status`, `git log` e `git pull`, que não precisavam de login naquela época, `dotnet build` e `dotnet run`, e um novo projeto Windows Forms em C#, que compilou e mostrou o formulário. Mais tarde nesse dia, o login no GitHub foi ativado, e vi a página pedi-lo. Não fiz login.

Na noite daquele dia, testei no site público a versão com o designer do Windows Forms e com o próprio Git: um novo projeto Windows Forms em C# e um em Visual Basic, com um botão arrastado do painel **Caixa de Ferramentas** e, em Visual Basic, o manipulador de clique dele. Em um repositório novo no navegador, testei commits, uma tag, `git stash` e `git rebase` no painel **Terminal**, um commit em **Alterações do Git** e o **Git Workbench**. Não testei `git push`, submódulos, imagens em um formulário, controles do projeto em um formulário, a depuração de um programa Windows Forms, o download do código descompilado nem um login completo: essas partes seguem o código-fonte e os testes dos desenvolvedores. Eles testaram o login e o push apenas com um GitHub simulado.

Os tamanhos de tela vêm de um teste dos desenvolvedores em 28 de dezembro de 2026: um novo projeto WPF com todos os painéis abertos, no site público no Ardia. O designer do Windows Forms e um arquivo C# isolado não foram testados em tamanhos diferentes.
