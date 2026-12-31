---
description: Utilize o IDE gratuito OpenDevelop no Chrome ou no Edge sem o instalar. O que funciona, o que não funciona, onde o browser guarda os seus ficheiros e como não os perder.
---

# OpenDevelop no browser

A versão Web é o IDE numa página Web: [ide.opendevelop.net](https://ide.opendevelop.net/). Não há nada a instalar, nem sequer o .NET. O editor, o compilador e os seus programas são executados no browser, no seu computador. [Crie um projeto novo](#make-a-project) sempre que quiser experimentar uma ideia. Também pode [abrir um repositório do GitHub](#open-a-repository) pelo respetivo endereço.

::: warning Esta é uma versão de pré-visualização
É uma compilação de desenvolvimento. Pode ser mais recente do que o último lançamento e não é tão estável como a versão de ambiente de trabalho. Guarde os projetos que importam numa [pasta do seu computador](#where-your-files-are) ou envie-os (push) para o GitHub. Para o trabalho diário, [instale o OpenDevelop](installation.md).
:::

## Quando utilizar a versão de ambiente de trabalho {#desktop-version}

A versão Web é boa para experimentar uma ideia num projeto novo em qualquer altura, para espreitar um repositório e para programas pequenos. [Instale a versão de ambiente de trabalho](installation.md) quando quiser:

- executar programas ASP.NET Core ou testes de unidade
- alterar o código enquanto o programa é executado, com Hot Reload
- publicar um programa
- trabalhar com agentes de programação no painel **Chat**, ou instalar suplementos
- utilizar um servidor Git diferente do GitHub

[Esta tabela](../features/mobile-and-web.md#at-a-glance) compara todas as versões, e [a lista abaixo](#what-does-not-work) tem os detalhes.

## Código aberto, sem servidor escondido {#open-source}

- **Qualquer pessoa pode obter o código.** O OpenDevelop é de código aberto sob a Licença MIT, incluindo a versão Web: aqui está [o respetivo código-fonte](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) e aqui está [o site pronto](https://github.com/lextudio/opendevelop-web). Pode lê-lo, compilá-lo, alterá-lo e [colocá-lo no seu próprio servidor](web-server.md). O histórico do repositório do site indica o commit do OpenDevelop a partir do qual cada atualização foi compilada.
- **Todo o trabalho num programa, numa só página.** Crie um projeto ou clone um, edite-o, desenhe as suas janelas, compile, execute e depure-o, e envie (push) as suas alterações. [A tabela abaixo](#project-types) diz o que funciona em cada projeto.
- **Tudo é executado na sandbox do browser.** O IDE, os compiladores e os seus programas são WebAssembly no Chrome ou no Edge. Não há nenhuma conta nossa.
- **O servidor faz duas coisas.** Envia os ficheiros do site. E, quando utiliza o Git com o GitHub, encaminha os pedidos do Git, porque o GitHub não responde a páginas de outros sites. O que clona ou envia passa então por ele, mas não há código que o armazene. A [página de privacidade](../privacy.md#opendevelop-in-the-browser) diz o que o Cloudflare pode registar. Também pode ler [o respetivo programa](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Não precisa de acreditar na nossa palavra. Abra as ferramentas de programador do browser e veja o separador **Network**. Além do próprio site, o IDE contacta o nuget.org e as origens de pacotes que adicionou, quando procura ou restaura pacotes. Os pedidos do Git vão para o site, em endereços que começam por `/github/`. Um programa que execute pode ele próprio contactar outros servidores. Consulte a [página de privacidade](../privacy.md#opendevelop-in-the-browser).

## O que é necessário {#what-you-need}

- Um Chrome ou Edge atual num computador, com a aceleração gráfica ativada. O Firefox, o Safari e os telemóveis não funcionam.
- Um ecrã de 1440 × 900 ou superior. Para os designers, 1920 × 1080 é melhor. Estes são os tamanhos após o dimensionamento do seu sistema: um ecrã de 2880 × 1800 a 200 % conta como 1440 × 900. A página não arranca num ecrã cujo lado menor seja inferior a 500.
- Uma boa ligação para a primeira visita: cerca de 90 MB antes de a janela aparecer, e cerca de 130 MB mais quando abre o primeiro projeto, para o SDK .NET, a compilação e o serviço C#. Estes números são calculados a partir dos ficheiros do site. O browser guarda os ficheiros, pelo que as visitas posteriores arrancam mais depressa.

Num ecrã mais pequeno, arranje espaço para o designer: ative a [ocultação automática](windows.md) de painéis como **Saída** e **Alterações Git**, ou feche-os.

Se o browser ou o ecrã não puder executar o OpenDevelop, a página diz o que falta antes de a transferência grande começar e tem uma ligação para a versão de ambiente de trabalho.

## Experimentar uma ideia num projeto novo {#make-a-project}

Quando quiser experimentar algo, crie um projeto novo. Não precisa de início de sessão, instalação nem de uma pasta do seu computador. Escolha o modelo adequado:

| Para experimentar | Modelo |
|---|---|
| Um excerto de código, um algoritmo ou um pacote NuGet | **Console App** |
| Uma janela com XAML | **OpenAvalon WPF Application** |
| Um formulário com controlos | **OpenAvalon Windows Forms App** |
| Código partilhado por vários programas | **Biblioteca de classes** |

Cada um existe para C#, Visual Basic e F#. [Esta tabela](#project-types) diz o que funciona em cada um.

Para um programa de consola, são estes os passos. Diferem [dos da versão de ambiente de trabalho](first-project.md).

1. Escolha **Ficheiro > Novo > Solução**, selecione **Console App** e escolha **Seguinte**. Se a lista for curta, só tem os modelos que utilizou antes: escolha **Todos os tipos de projeto**.
2. Introduza o nome `HelloWorld`. Mantenha a localização `/home/OpenDevelop Projects`, que está no browser, ou introduza uma pasta do seu computador abaixo de `/folders`: consulte [abaixo](#open-a-folder-of-your-computer).
3. Deixe **Criar diretório para a solução** assinalado e escolha **Criar**. Um projeto que fique diretamente em `/home` ou `/folders` não compila.
4. Com o primeiro projeto, a página transfere o SDK .NET e diz **Loading the .NET SDK…**. Aguarde até o projeto estar no painel **Projetos**. Depois abre-se o respetivo ficheiro de código principal.
5. Prima Ctrl+F5. O programa é compilado e executado no painel **Terminal**, pois não há janela de consola.
6. Prima F5 para o depurar. O depurador é um feito para o browser e [pode fazer menos](#what-does-not-work) do que o da versão de ambiente de trabalho.

O Chrome e o Edge reservam alguns atalhos para si, como Ctrl+N, Ctrl+T e Ctrl+W. Utilize os menus para esses comandos.

Um projeto WPF ou Windows Forms arranca da mesma forma. A respetiva janela ou formulário abre-se no designer, exceto um formulário em F#, e [o programa é executado num separador próprio](#run-a-wpf-program).

Para experimentar um pacote, escolha **Projeto > Gerir pacotes**. Para guardar o projeto, [copie-o para o seu disco ou envie-o (push)](#where-your-files-are).

### Se está a aprender C# {#learn-csharp}

Pode escrever e executar o seu primeiro programa sem preparar um computador para isso. Não precisa do Visual Studio, do Visual Studio Code, do SDK .NET nem de uma conta: abra a página, crie uma **Console App** e prima Ctrl+F5. A conclusão, as marcas de erro e um depurador com pontos de interrupção estão lá desde o início. Isto também ajuda num computador onde não possa instalar programas, se tiver o Chrome ou o Edge.

O Visual Studio Code também tem uma versão Web, mas é feita para ler e editar. A sua [documentação](https://code.visualstudio.com/docs/setup/vscode-web) diz que o terminal e o depurador não estão disponíveis aí e recomenda a aplicação de ambiente de trabalho, o GitHub Codespaces ou um túnel para outro computador para executar código. O OpenDevelop compila, executa e depura o seu programa na própria página, sem nenhum computador por trás.

Antes de começar, fique a saber isto: a primeira visita é [uma transferência grande](#what-you-need), e os seus programas estão apenas neste browser até os [guardar noutro sítio](#where-your-files-are).

## Experimentar um exemplo {#try-a-sample}

1. Escolha **Ficheiro > Abrir > Projeto/Solução**. A janela começa na pasta `samples`.
2. Abra `Menu` e selecione `Menu.csproj`. O OpenDevelop pergunta se confia na pasta; escolha **Confiar na pasta**.
3. Prima Ctrl+F5. O programa é compilado e executado no painel **Terminal**, onde pede o seu nome.
4. Para o depurar, defina um ponto de interrupção em `Program.cs` e prima F5. Consulte [Depuração](debugging.md).

Os outros exemplos são `FSharp`, `VisualBasic` e `Mouse`.

## Abrir um repositório do GitHub {#open-a-repository}

### A partir do IDE {#from-the-ide}

1. Escolha **Ficheiro > Abrir repositório do GitHub**, ou o botão na Página inicial.
2. [Inicie sessão](#github-sign-in). A janela apresenta então os seus repositórios.
3. Selecione um, ou introduza `owner/name` ou um endereço de github.com em **Repositório**. Pode escolher outro ramo.
4. Escolha **Clonar**. O OpenDevelop clona o repositório com os respetivos submódulos e abre-o.

### Através de um endereço {#by-an-address}

Coloque o proprietário e o nome do repositório depois de `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Abra esse endereço no Chrome ou no Edge. Enquanto o IDE carrega, a página pede-lhe que inicie sessão no GitHub. Escolha **Iniciar sessão** e permita a aplicação **OpenDevelop Web** na janela que se abre. Consulte [Iniciar sessão no GitHub](#github-sign-in).
2. O repositório é clonado com os respetivos submódulos, e a página mostra o progresso. **Cancelar** interrompe-o.
3. O OpenDevelop pergunta se confia na pasta. Depois abre a solução. Se não houver nenhuma, abre um projeto ou o README.

O clone está em `/home/repos/<owner>/<repository>`, no browser. Se abrir novamente o mesmo endereço, o OpenDevelop abre esse clone com as suas alterações e não o transfere de novo. Para obter novos commits, utilize `git pull`.

### Ligar para o seu próprio repositório {#link-to-your-repository}

Com um endereço desses no seu README, outros podem abrir o seu projeto sem instalar nada. Copie esta linha e coloque o proprietário e o nome do seu repositório:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Os visitantes precisam do Chrome ou do Edge num computador e têm de iniciar sessão no GitHub, também para um repositório público. Diga-o junto à ligação.
- Abra primeiro você a ligação e compile o projeto lá. [Nem todos os projetos funcionam](#project-types).

## Utilizar o Git {#git}

[Alterações Git e Git Workbench](git.md) funcionam como na versão de ambiente de trabalho: aí pode preparar, fazer commit, comparar ficheiros e ver o histórico. Também pode escrever comandos `git` no painel **Terminal**. É o [próprio Git](https://github.com/lextudio/web-git), versão 2.98, na página. Antes do seu primeiro commit, diga ao Git quem é e utilize o nome e o endereço que os commits devem mostrar:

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

Os ramos, `merge`, `rebase`, `stash`, `tag`, `submodule` e os clones com `--depth` também funcionam. O que precisa de outro programa não: hooks, SSH, Git LFS, um paginador e um editor. Por isso, indique a mensagem de um commit com `-m`.

Quando você e outra pessoa tiverem ambos feito commits, `git pull` pergunta como os juntar. Utilize `git pull --rebase` ou `git pull --no-rebase`.

Para utilizar o Git num projeto novo, escreva `git init` na respetiva pasta. Os projetos novos não têm `.gitignore`, por isso crie um com as linhas `bin/`, `obj/` e `.od/` antes do primeiro `git add .`.

- Só funcionam repositórios do github.com, através de HTTPS. Um endereço SSH do GitHub é utilizado como um de HTTPS.
- Não há Git numa [pasta do seu computador](#open-a-folder-of-your-computer), porque o respetivo `.git` fica fora da página. Utilize aí o Git do seu computador.
- O repositório completo tem de caber na memória do browser, e um push pode ter no máximo cerca de 100 MB.
- Um repositório que abre pode mesmo assim não compilar. Com um projeto da Uno Platform, o restauro dos pacotes esgotou a memória.

### Iniciar sessão no GitHub {#github-sign-in}

Tudo o que vai para o GitHub precisa de início de sessão: clonar, também um repositório público, `git pull` e `git push`. A página pede-o quando é necessário, e inicia sessão na própria página do GitHub. Também pode iniciar sessão você mesmo: escolha **Iniciar sessão** na extremidade direita da linha de menus. Uma tabela mostra o que funciona sem início de sessão e com ele. Depois, a sua imagem e o seu nome ficam aí, com um menu para gerir o acesso e terminar a sessão.

**OpenDevelop Web** é uma GitHub App, e o site não guarda nenhuma conta nem palavra-passe. O início de sessão fica apenas na memória da página. Termina quando fecha ou recarrega a página, e ao fim de oito horas no máximo.

| Para fazer isto | Precisa de |
|---|---|
| Clonar um repositório público | O início de sessão |
| Clonar um repositório privado | O início de sessão e a aplicação instalada para esse repositório |
| Fazer push | O início de sessão, a aplicação instalada para esse repositório e o direito de escrever nele |

Quando a aplicação não está instalada para um repositório, escolha **Gerir o acesso aos repositórios** no menu abaixo do seu nome. A mensagem de erro do `git` também tem o endereço. O GitHub permite-lhe escolher que repositórios a aplicação pode utilizar. Para alterar o repositório de outra pessoa, faça primeiro um fork dele no GitHub e abra o seu fork.

Não precisa de início de sessão para projetos novos, para pastas do seu computador, para commits, nem para editar, compilar, executar e depurar.

Os programadores testaram **Iniciar sessão** e **Abrir repositório do GitHub** com um programa que substitui o GitHub, ainda não com o próprio GitHub.

## Que projetos funcionam {#project-types}

**Ficheiro > Novo > Solução** oferece todos os tipos desta tabela menos os dois últimos. Um novo programa de consola ou biblioteca é para o .NET 11, e um novo programa WPF para o .NET 10, a menos que escolha outra **Framework**. Ambos os tipos funcionam.

| Projeto | Editar | Compilar | Desenhar | Executar | Depurar |
|---|---|---|---|---|---|
| **Console App** em C#, Visual Basic ou F# | Sim | Sim | | Sim, no painel **Terminal** | Sim |
| **Biblioteca de classes** em C#, Visual Basic ou F# | Sim | Sim | | A partir de um programa que a utilize | A partir de um programa de consola que a utilize |
| **OpenAvalon WPF Application** em C# ou Visual Basic | Sim | Sim | Sim | Sim, num [separador próprio](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** em F# | Sim | Sim | Não experimentado | Sim, num [separador próprio](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** em C# ou Visual Basic | Sim | Sim | [Sim](#design-a-form) | Sim, num [separador próprio](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** em F# | Sim | Sim | Não, escreva o formulário em código | Sim, num [separador próprio](#run-a-wpf-program) | [Sim](#debug-a-wpf-program) |
| Projetos de teste (xUnit, NUnit, MSTest) | Sim | Sim | | Não | Não |
| ASP.NET Core e Node.js | Como texto | Não | | Não | Não |

Pode abrir projetos existentes dos dois últimos tipos, mas utilize a [versão de ambiente de trabalho](installation.md) para os executar.

## Desenhar um formulário Windows Forms {#design-a-form}

Um novo projeto Windows Forms abre o respetivo formulário no [designer](designers.md#windows-forms-programs), com o código-fonte abaixo. Arraste controlos do painel **Caixa de ferramentas** para o formulário, altere-os no painel **Propriedades** e faça duplo clique num botão para escrever o respetivo handler de clique.

- **Compile um projeto novo uma vez.** Até lá, uma linha abaixo do formulário pode dizer que o tipo `System.ComponentModel.Container` não foi encontrado. A compilação remove-a.
- Os controlos do seu próprio projeto também aparecem no formulário após uma compilação.

## Executar um programa WPF ou Windows Forms {#run-a-wpf-program}

Prima Ctrl+F5, ou escolha **Depurar > Executar sem depurador**. O programa abre-se num novo separador do browser.

- Se não se abrir nenhum separador, o browser bloqueou-o. Clique na ligação **Mostrar** com o nome do programa, que aparece então na página do IDE.
- Todas as janelas do programa estão nesse único separador. O programa termina quando fecha a sua última janela ou o separador.
- Os ficheiros que o programa alterou regressam ao IDE quando termina dessa forma. Se o parar a partir do IDE, essas alterações perdem-se.
- Um separador em segundo plano fica parado, pelo que um programa que não esteja a depurar espera enquanto olha para o IDE.
- É a versão do OpenAvalon da própria página que desenha as janelas, não a versão que o seu projeto indica.
- Para Windows Forms, o separador é o ecrã: cada formulário tem nele uma barra de título, e pode movê-lo, redimensioná-lo, maximizá-lo e minimizá-lo aí, mas não movê-lo para fora. Arrastar e largar funciona dentro do programa, não a partir de ou para outras janelas.

### Depurar um programa WPF ou Windows Forms {#debug-a-wpf-program}

Prima F5. O programa abre-se numa janela de browser própria, para que a possa colocar ao lado do IDE. Os pontos de interrupção, as variáveis locais e a execução passo a passo funcionam como num programa de consola, e a janela do programa não aceita entradas enquanto o programa está parado. Shift+F5 termina o programa e fecha a janela.

**Depurar > Interromper** só para um programa desses quando algo acontece na sua janela, por exemplo quando clica num botão.

Num projeto F# para WPF, um erro no XAML só aparece na saída da compilação. O painel **Lista de erros** apenas diz que a compilação falhou.

## Abrir uma pasta do seu computador {#open-a-folder-of-your-computer}

1. Escolha **Ficheiro > Abrir > Projeto/Solução** e depois **Abrir uma pasta deste computador**. Também pode largar a pasta na página.
2. O browser pergunta se a página pode ver e alterar os ficheiros. Permita-o.
3. A pasta está agora em `/folders`, com o seu próprio nome. Abra aí o seu projeto.

O que guarda vai para o seu disco, e o que outros programas lá alteram chega à página. Se um ficheiro tiver sido alterado em ambos os lados, o OpenDevelop pergunta qual manter. Se eliminar mais de dez ficheiros, pergunta antes de os eliminar no disco.

- `bin`, `obj`, `.git` e `node_modules` não são trocados. Por isso, [não há Git](#git) numa pasta dessas.
- Uma pasta pode ter até 20 000 ficheiros e 1 GB. Os ficheiros com mais de 100 MB ficam de fora.
- Na visita seguinte, o browser pode voltar a pedir a permissão.

## Onde estão os seus ficheiros {#where-your-files-are}

| Ficheiros | Onde | Quando desaparecem |
|---|---|---|
| Uma pasta do seu computador que abriu | No seu disco | Como com qualquer outro programa |
| Tudo o resto: projetos novos, clones de repositórios, pacotes, definições | Neste browser, neste computador, para este endereço | Quando elimina os dados do browser para `ide.opendevelop.net`, ou fecha uma janela privada |

**Limpar os dados do site elimina os seus projetos e clones, com todos os commits de que não fez push.** Nada é armazenado num servidor nosso, pelo que ninguém os pode recuperar, e outro browser ou computador não os mostra. Envie os seus commits com `git push`, ou copie o projeto para o seu disco a tempo. Para mover um projeto do browser para o seu disco, abra uma pasta do seu computador e copie o projeto no painel **Terminal**, por exemplo com `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Utilize um único separador. Um segundo diz que o OpenDevelop está aberto noutro separador e não guarda as suas alterações.

## O que funciona {#what-works}

- Editar C# e Visual Basic com conclusão e marcas de erro. O F# só tem cores.
- Compilar, executar e depurar programas de consola em C#, Visual Basic e F#, com pontos de interrupção condicionais, execução passo a passo, a pilha de chamadas, variáveis e exceções.
- Desenhar janelas WPF de projetos que utilizem o [OpenAvalon](../ui-framework/use-openavalon.md), e [executar e depurar esses programas](#run-a-wpf-program) em C#, Visual Basic e F#. O designer não foi experimentado com projetos F#.
- [Desenhar formulários Windows Forms](#design-a-form) em C# e Visual Basic, e [executar e depurar os programas](#run-a-wpf-program) em C#, Visual Basic e F#, em projetos que utilizem o OpenAvalon.
- [Clonar um repositório do GitHub](#open-a-repository) e [utilizar o Git](#git) no IDE e no painel **Terminal**.
- Restaurar pacotes NuGet do nuget.org. Outra origem de pacotes só funciona se permitir que páginas Web a leiam (CORS).
- Consultar assemblagens com o [descompilador](assemblies.md). Para obter o código, clique com o botão direito na pasta **Código-fonte** da assemblagem e escolha **Transferir código-fonte (.zip)**. O ficheiro tem todos os ficheiros C#, mas nenhum ficheiro de projeto nem recursos, pelo que não o pode compilar tal como está.
- Utilizar o painel **Terminal** com um pequeno conjunto de comandos, entre eles `dotnet build` e `dotnet run`. Escreva `help` para ver os outros.

## O que a versão de ambiente de trabalho tem e esta não {#what-does-not-work}

- **O seu programa:** os programas ASP.NET Core não funcionam. Um programa não pode arrancar outros nem abrir sockets de rede. Não há `dotnet publish`: para publicar um programa, utilize a versão de ambiente de trabalho. Os ficheiros C# sem um projeto não funcionam.
- **Depurador:** sem Hot Reload, sem anexação, sem despejos de memória, sem **Definir a próxima instrução**, sem lambdas nas inspeções e sem entrada em código sem símbolos, como o próprio .NET.
- **Testes:** o painel **Testes de unidade** não os executa.
- **Git:** o único servidor é o [GitHub](#git), e não há hooks, SSH nem Git LFS.
- **Ferramentas:** sem Chat, C# e F# Interactive, ferramentas Android e iOS nem servidores de linguagem para outras linguagens. Não pode instalar suplementos.
- **SDK:** a página tem um SDK .NET 11. Não pode escolher outro.

## Ficheiros de projeto que perguntam pelo sistema {#msbuild}

Um projeto pode ter condições para o sistema operativo e passos que arrancam outros programas. Na versão Web, o MSBuild vê isto:

| Expressão | Valor |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, também com `'Linux'` ou `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

O separador de diretórios é `/`. Não confie aqui em `$(NETCoreSdkRuntimeIdentifier)`: o respetivo valor não diz nada sobre o browser e pode mudar.

Portanto, uma condição como `'$(OS)' != 'Windows_NT'` é verdadeira, mas não há shell nem comandos de sistema. Uma tarefa `Exec`, ou outra tarefa que arranque um programa como o Git ou o npm, falha com o erro MSB6003, que diz que não foi possível executar o `sh`. Com `ContinueOnError="true"` é um aviso, e a compilação prossegue.

Para omitir um passo desses apenas na versão Web, pergunte pelo browser:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

No ambiente de trabalho, o passo é executado como antes. Verifiquei os valores acima, esta condição e o erro no site público a 26 de dezembro de 2026, com o SDK .NET 11.0.101, e a condição também em macOS, onde o passo é executado.

## Execute apenas código em que confie {#only-run-code-that-you-trust}

Um programa só obtém os ficheiros da solução aberta. Mas é executado no mesmo endereço que o IDE, e o código nele que utilize as funções do próprio browser pode ler e alterar tudo o que o browser guarda para esse endereço: os seus outros projetos aí e as definições. Por isso, veja um projeto de outra pessoa antes de o executar, como faria no ambiente de trabalho. Consulte [Por que motivo o OpenDevelop pergunta se confia numa pasta](workspace-trust.md).

## Se parar {#if-it-stops}

- Quando o OpenDevelop para devido a um erro, a página arranca de novo por si. Se isso acontecer duas vezes em três minutos, oferece **Arrancar de novo** e **Arrancar sem nada aberto**.
- Os ficheiros guardados são mantidos. O texto que não tinha guardado também regressa, mesmo depois de ter fechado o separador. O texto que não foi possível recuperar está numa pasta `/home/unsaved-` com a hora no nome.
- Quando há uma nova versão do site, a página indica-o. **Carregar agora** mantém os seus ficheiros.

## Utilizar o seu próprio servidor {#use-your-own-server}

Pode [colocar a versão Web no seu próprio servidor](web-server.md), por exemplo para decidir você mesmo quando muda.

## Licenças e privacidade {#licenses-and-privacy}

Consulte as [licenças](https://ide.opendevelop.net/licenses/) de tudo o que a página envia. O Git tem uma licença própria, a GPL 2, e [o respetivo código-fonte também é público](https://github.com/lextudio/web-git). Consulte também a [página de privacidade](../privacy.md#opendevelop-in-the-browser).

## O que foi experimentado {#what-was-tried}

A 23 de dezembro de 2026, experimentei uma compilação de desenvolvimento no Chrome em macOS: o exemplo, a compilação, execução e pontos de interrupção nas três linguagens, uma pasta do computador, o descompilador, uma atualização de pacote, ficheiros guardados após recarregar e o segundo separador. A 26 de dezembro de 2026, experimentei o site público em macOS, num browser baseado no Chromium que faz parte de outro programa: o exemplo C# com um ponto de interrupção e execução passo a passo, um novo projeto de consola, comandos no painel **Terminal** e um novo projeto WPF em C#. Alterei a respetiva janela no XAML, vi a alteração no designer, executei o programa e depurei-o com um ponto de interrupção no handler de clique de um botão. Os ficheiros continuavam lá após recarregar. Esse browser não consegue abrir pastas do computador e não abriu por si o separador do programa, pelo que não experimentei estas duas coisas no site público.

Os programadores também executaram e depuraram um programa WPF em C# no site público, no Ardia, outro browser baseado no Chromium. Em F#, executaram e depuraram um programa desses no site pronto antes de ser publicado. Não depuraram um programa WPF em Visual Basic. O resto desta página vem do código-fonte da versão Web e dos respetivos programadores, cujos testes automáticos também abrangem o designer de WPF e a execução de um programa WPF. O Edge, o Windows e o Linux não foram experimentados. A 27 de dezembro de 2026, experimentei a versão seguinte no site público no mesmo browser: um repositório público aberto através do respetivo endereço, `git status`, `git log` e `git pull`, que não precisavam de início de sessão nessa altura, `dotnet build` e `dotnet run`, e um novo projeto Windows Forms em C#, que compilou e mostrou o formulário. Mais tarde nesse dia o início de sessão no GitHub foi ativado, e vi a página pedi-lo. Não iniciei sessão.

À noite desse dia, experimentei a versão com o designer de Windows Forms e com o próprio Git no site público: um novo projeto Windows Forms em C# e um em Visual Basic, com um botão arrastado do painel **Caixa de ferramentas** e, em Visual Basic, o respetivo handler de clique. Num repositório novo no browser, experimentei commits, uma tag, `git stash` e `git rebase` no painel **Terminal**, um commit em **Alterações Git** e o **Git Workbench**. Não experimentei `git push`, submódulos, imagens num formulário, controlos do projeto num formulário, depuração de um programa Windows Forms, a transferência de código descompilado nem um início de sessão completo: essas partes seguem o código-fonte e os testes dos programadores. Eles experimentaram o início de sessão e o push apenas com um GitHub simulado.

Os tamanhos de ecrã vêm de um teste dos programadores a 28 de dezembro de 2026: um novo projeto WPF com todos os painéis abertos, no site público no Ardia. O designer de Windows Forms e um ficheiro C# isolado não foram testados em tamanhos diferentes.
