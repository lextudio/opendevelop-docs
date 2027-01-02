# Manual do utilizador do OpenDevelop

Este manual destina-se a quem utiliza o OpenDevelop para escrever programas. Descreve a versão 6.0.2 em Windows, macOS e Ubuntu, os [sistemas suportados](installation.md#supported-systems). As outras distribuições de Linux são suportadas na base do melhor esforço.

## Comece aqui {#start-here}

1. [Instalar o OpenDevelop](installation.md): transfira-o, inicie-o e escolha um SDK .NET.
2. [O seu primeiro projeto](first-project.md): crie, compile e execute uma aplicação de consola.
3. [Projetos e soluções](projects.md): abra uma solução, adicione ficheiros e referências, e escolha o projeto de arranque.

As páginas abaixo estão agrupadas pelo que precisa: os tutoriais ensinam pela prática, os guias práticos ajudam numa tarefa e as páginas de referência reúnem factos para consulta.

## Tutoriais {#tutorials}

- [O seu primeiro projeto](first-project.md): crie, compile e execute uma aplicação de consola.
- [Vários projetos numa solução](several-projects.md): adicione uma biblioteca de classes, referencie-a e execute.
- [Guias passo a passo](walkthroughs.md): guias curtos para programas C#, de ambiente de trabalho, Web e móveis, depuração, Git, Chat e suplementos.

## Guias práticos {#everyday-work}

### Preparar {#setting-up-the-ide}

- [Instalar o OpenDevelop](installation.md): transfira-o, inicie-o e escolha um SDK .NET.
- [O OpenDevelop no browser](web.md): utilize o IDE no Chrome ou no Edge sem o instalar (pré-visualização), e saiba onde estão os seus ficheiros.
- [Colocar a versão Web no seu servidor](web-server.md): disponibilize-a num endereço próprio.
- [Tipos de letra, cores e temas](appearance.md): o tema do IDE, o tipo de letra do editor e as cores do código.
- [Janelas, painéis e disposições](windows.md): mostre e oculte painéis, guarde e aplique disposições, e saiba onde são guardadas.
- [Suplementos](addins.md): instale, atualize e remova suplementos com o Gestor de suplementos.
- [Suplementos adicionais (pré-visualização)](extra-addins.md): os suplementos do repositório opendevelop-addins.
- [IntelliSense de HTML](html-intellisense.md): instale o servidor de linguagem para ficheiros HTML.
- [Realce e conclusão em Dockerfiles](dockerfile.md): dê cor aos Dockerfiles e instale o respetivo servidor de linguagem.

### Escrever código {#write-code}

- [Projetos e soluções](projects.md): abra uma solução, adicione ficheiros e referências, e escolha o projeto de arranque.
- [Editar código](editor.md): conclusão, navegação, pesquisa, refatorização e formatação.
- [Marcadores](bookmarks.md): marque linhas e salte entre elas.
- [Chat e conclusão de código por IA](chat.md): trabalhe com um agente de programação que instala por si próprio.
- [Traduzir ficheiros .resx](translator.md): edite traduções e verifique-as.
- [Traduzir muitos ficheiros em conjunto](translation-projects.md): uma única lista, com os mesmos termos, para todos os ficheiros de uma aplicação.
- [Pesquisa](search.md): procure texto em ficheiros e leia o painel Resultados da pesquisa.
- [Pacotes NuGet](packages.md): adicione, remova e restaure os pacotes de um projeto.
- [Modelos de texto (T4)](text-templates.md): execute modelos `.tt` que escrevem código ou texto.
- [Designers visuais](designers.md): a vista de design de ficheiros XAML e formulários.
- [Projetos F#](fsharp.md): o que funciona em F#, a ordem dos ficheiros, scripts, testes e depuração.
- [Visual Basic e F# com WPF e Windows Forms](vb-fsharp-desktop.md): modelos, o designer e um limite da compilação.
- [Projetos C++](cpp-projects.md): o que instalar em Windows e o que significam as mensagens de erro.
- [Python](python.md): conclusão de código, execução, depuração e testes para Python (suplemento em pré-visualização).
- [PowerShell](powershell.md): escrever, executar e depurar scripts e testes Pester (suplemento em pré-visualização).
- [Designer .NET MAUI](maui-designer.md): desenhar páginas MAUI em macOS, Windows e Linux (suplemento em pré-visualização).

### Compilar, executar e testar {#build-run-and-test}

- [Compilação](building.md): comandos de compilação, configurações, erros e pacotes.
- [Erros e tarefas](problems.md): os painéis Lista de erros e Lista de tarefas.
- [Depuração](debugging.md): pontos de interrupção, execução passo a passo, variáveis e perfis de arranque.
- [Testes de unidade](unit-testing.md): encontre, execute e depure testes com o painel Testes de unidade.
- [Projetos Web](web-projects.md): crie e execute projetos ASP.NET Core: API Web, Razor Pages, MVC, Blazor, gRPC.
- [SDK Android e emuladores](android.md): o Gestor do SDK Android e o Gestor de dispositivos.
- [Aplicações Android](android-apps.md): compile uma aplicação Android e execute-a no emulador, a partir da linha de comandos e com Depurar.
- [Aplicações iOS](ios-apps.md): compile uma aplicação iOS e execute-a no Simulador, a partir da linha de comandos e com Depurar.
- [Publicar um programa](publishing.md): crie uma imagem de disco, um pacote, uma aplicação Android ou uma pasta para um servidor Web.
- [Ler uma assemblagem sem o código-fonte](assemblies.md): abra um .dll ou .exe como um projeto só de leitura com ficheiros C#.
- [Utilizar o OpenDevelop em vez do ILSpy](ilspy.md): pesquisa, Analisar, metadados, IL, comparação e ficheiros PDB.

### Outras ferramentas {#other-tools}

- [Git](git.md): veja os ficheiros e as linhas alterados, faça commit, compare e leia o histórico.
- [GitHub](github.md): inicie sessão, e clone e abra um repositório.
- [O terminal](terminal.md): uma linha de comandos dentro do IDE.
- [C# Interactive e F# Interactive](interactive.md): execute código à medida que o introduz, sem um projeto.
- [Google Cloud](google-cloud.md): veja serviços e registos do Cloud Run, e implemente no Cloud Run com `gcloud` (suplemento em pré-visualização).
- [AWS Lambda](aws-lambda.md): veja funções e registos do Lambda, e implemente no Lambda com `dotnet lambda` (suplemento em pré-visualização).
- [Azure Functions](azure-functions.md): crie projetos Azure Functions e execute-os localmente com as Core Tools (suplemento em pré-visualização).

### Resolver problemas {#fix-problems}

- [Resolução de problemas](troubleshooting.md): o que fazer quando uma compilação, o designer, os testes ou o editor não funcionam.

## Referência {#reference}

- [Tipos de projeto e linguagens](templates.md): a janela Novo projeto e que modelo serve para cada trabalho.
- [Atalhos de teclado](shortcuts.md): os atalhos dos menus num só lugar.
- [A janela Opções](options.md): para que serve cada página de Ferramentas > Opções, com ligações para as páginas que as explicam.
- [Página inicial e o menu Ajuda](start-page.md): reabra soluções recentes, as ligações Web e a janela Acerca de.

## Explicação {#explanation}

- [O runtime .NET e o SDK .NET](dotnet-sdks.md): que .NET executa o IDE e qual compila os seus projetos.
- [Porque é que o OpenDevelop pergunta se confia numa pasta](workspace-trust.md): o que o Modo restrito impede e porquê.
- [Como o código recebe as suas cores](coloring.md): a gramática, o serviço de linguagem e as definições de cada um.

## Escrever uma página {#write-a-page}

Se faltar uma página ou se alguma estiver errada, consulte [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Obter ajuda {#getting-help}

Perguntas, ideias e comunicações de erros são todas bem-vindas como [issues do GitHub](https://github.com/lextudio/OpenDevelop/issues). Indique que versão utiliza, que encontra em **Ajuda > Acerca de**, e que sistema operativo.

## Convenções {#conventions}

**Compilar > Compilar solução** significa: abra o menu **Compilar** e escolha **Compilar solução**. **Ferramentas > Opções** abre a janela de opções; os nomes que se seguem são a categoria e a página nessa janela.

Os atalhos estão escritos para Windows e Linux. No macOS, Command funciona em vez de Ctrl, pelo que Ctrl+S também é Command+S. O macOS reserva alguns atalhos para si, por isso alguns comandos têm aí outra tecla: **Executar sem depurador** é Alt+F5. Pode alterar qualquer atalho em **Ferramentas > Opções > Geral > Teclado**.

A partir da 6.0.1, as teclas são as do Visual Studio, a menos que escolha outro [esquema de teclado](shortcuts.md).
