# Manual do usuário do OpenDevelop

Este manual é para quem usa o OpenDevelop para escrever programas. Ele descreve a versão 6.0.2 no
Windows, no macOS e no Ubuntu, os [sistemas com suporte](installation.md#supported-systems). Em outras distribuições Linux, o suporte é o melhor possível, sem garantia.

## Comece aqui {#start-here}

1. [Instalar o OpenDevelop](installation.md): baixe-o, inicie-o e escolha um SDK do .NET.
2. [Seu primeiro projeto](first-project.md): crie, compile e execute um aplicativo de console.
3. [Projetos e soluções](projects.md): abra uma solução, adicione arquivos e referências e escolha o projeto de inicialização.

As páginas abaixo estão agrupadas pelo que você precisa: os tutoriais ensinam pela prática, os guias de instruções ajudam em uma tarefa e as páginas
de referência reúnem fatos para consulta.

## Tutoriais {#tutorials}

- [Seu primeiro projeto](first-project.md): crie, compile e execute um aplicativo de console.
- [Vários projetos em uma solução](several-projects.md): adicione uma biblioteca de classes, faça referência a ela e execute.
- [Guias passo a passo](walkthroughs.md): guias curtos para C#, programas para desktop, Web e dispositivos móveis, depuração, Git, Chat e suplementos.

## Guias de instruções {#everyday-work}

### Configurar {#setting-up-the-ide}

- [Instalar o OpenDevelop](installation.md): baixe-o, inicie-o e escolha um SDK do .NET.
- [OpenDevelop no navegador](web.md): use o IDE no Chrome ou no Edge sem instalá-lo (versão prévia) e saiba onde estão seus arquivos.
- [Colocar a versão Web no seu próprio servidor](web-server.md): ofereça-a em um endereço próprio.
- [Fontes, cores e temas](appearance.md): o tema do IDE, a fonte do editor e as cores do código.
- [Janelas, painéis e layouts](windows.md): mostre e oculte painéis, salve e aplique layouts, e saiba onde os layouts são armazenados.
- [Suplementos](addins.md): instale, atualize e remova suplementos com o Gerenciador de Suplementos.
- [Suplementos extras (versão prévia)](extra-addins.md): os suplementos do repositório opendevelop-addins.
- [IntelliSense de HTML](html-intellisense.md): instale o servidor de linguagem para arquivos HTML.
- [Realce e conclusão de código em Dockerfile](dockerfile.md): dê cores aos Dockerfiles e instale o servidor de linguagem deles.

### Escrever código {#write-code}

- [Projetos e soluções](projects.md): abra uma solução, adicione arquivos e referências e escolha o projeto de inicialização.
- [Editar código](editor.md): conclusão de código, navegação, pesquisa, refatoração e formatação.
- [Indicadores](bookmarks.md): marque linhas e salte entre elas.
- [Chat e conclusão de código com IA](chat.md): trabalhe com um agente de programação que você mesmo instala.
- [Traduzir arquivos .resx](translator.md): edite traduções e verifique-as.
- [Traduzir muitos arquivos juntos](translation-projects.md): uma única lista, com os mesmos termos, para todos os arquivos de um aplicativo.
- [Pesquisar](search.md): localize texto em arquivos e leia o painel Resultados da Pesquisa.
- [Pacotes NuGet](packages.md): adicione, remova e restaure os pacotes de um projeto.
- [Modelos de texto (T4)](text-templates.md): execute modelos `.tt` que escrevem código ou texto.
- [Designers visuais](designers.md): o modo de design de arquivos XAML e formulários.
- [Projetos F#](fsharp.md): o que funciona em F#, a ordem dos arquivos, scripts, testes e depuração.
- [Visual Basic e F# com WPF e Windows Forms](vb-fsharp-desktop.md): modelos, o designer e uma limitação da compilação.
- [Projetos C++](cpp-projects.md): o que instalar no Windows e o que as mensagens de erro significam.
- [Python](python.md): conclusão de código, execução, depuração e testes para Python (suplemento em versão prévia).
- [PowerShell](powershell.md): escrever, executar e depurar scripts e testes do Pester (suplemento em versão prévia).
- [Designer do .NET MAUI](maui-designer.md): criar o design de páginas MAUI no macOS, no Windows e no Linux (suplemento em versão prévia).

### Compilar, executar e testar {#build-run-and-test}

- [Compilar](building.md): comandos de compilação, configurações, erros e pacotes.
- [Erros e tarefas](problems.md): os painéis Lista de Erros e Lista de Tarefas.
- [Depuração](debugging.md): pontos de interrupção, execução passo a passo, variáveis e perfis de inicialização.
- [Testes de unidade](unit-testing.md): localize, execute e depure testes com o painel Testes de unidade.
- [Projetos Web](web-projects.md): crie e execute projetos do ASP.NET Core: Web API, Razor Pages, MVC, Blazor e gRPC.
- [SDK do Android e emuladores](android.md): o Gerenciador do SDK do Android e o Gerenciador de Dispositivos.
- [Aplicativos para Android](android-apps.md): compile um aplicativo para Android e execute-o no emulador, pela linha de comando e com Depurar.
- [Aplicativos para iOS](ios-apps.md): compile um aplicativo para iOS e execute-o no simulador, pela linha de comando e com Depurar.
- [Publicar um programa](publishing.md): criar uma imagem de disco, um pacote, um aplicativo Android ou uma pasta para um servidor web.
- [Ler um assembly sem o código-fonte](assemblies.md): abra um .dll ou .exe como um projeto somente leitura de arquivos C#.
- [Usar o OpenDevelop no lugar do ILSpy](ilspy.md): pesquisa, Analisar, metadados, IL, comparação e arquivos PDB.

### Outras ferramentas {#other-tools}

- [Git](git.md): veja os arquivos e as linhas alterados, faça commits, compare e leia o histórico.
- [GitHub](github.md): entre na sua conta, e clone e abra um repositório.
- [O terminal](terminal.md): uma linha de comando dentro do IDE.
- [C# e F# Interactive](interactive.md): execute código à medida que o digita, sem um projeto.
- [Google Cloud](google-cloud.md): veja serviços e logs do Cloud Run e implante no Cloud Run com `gcloud` (suplemento em versão prévia).
- [AWS Lambda](aws-lambda.md): veja funções e logs do Lambda e implante no Lambda com `dotnet lambda` (suplemento em versão prévia).
- [Azure Functions](azure-functions.md): crie projetos do Azure Functions e execute-os localmente com o Core Tools (suplemento em versão prévia).

### Resolver problemas {#fix-problems}

- [Solução de problemas](troubleshooting.md): o que fazer quando uma compilação, o designer, os testes ou o editor não funcionam.

## Referência {#reference}

- [Tipos de projeto e linguagens](templates.md): a janela Novo Projeto e qual modelo serve para cada trabalho.
- [Atalhos de teclado](shortcuts.md): os atalhos dos menus em um só lugar.
- [A janela Opções](options.md): para que serve cada página de Ferramentas > Opções, com links para as páginas que as explicam.
- [A Página Inicial e o menu Ajuda](start-page.md): reabra soluções recentes, os links da Web e a janela Sobre.

## Explicação {#explanation}

- [O runtime do .NET e o SDK do .NET](dotnet-sdks.md): qual .NET executa o IDE e qual compila seus projetos.
- [Por que o OpenDevelop pergunta se você confia em uma pasta](workspace-trust.md): o que o Modo Restrito impede, e por quê.
- [Como o código recebe suas cores](coloring.md): a gramática, o serviço de linguagem e as configurações de cada um.

## Escrever uma página {#write-a-page}

Se uma página estiver faltando ou errada, consulte [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Obter ajuda {#getting-help}

Perguntas, ideias e relatos de erros são bem-vindos como
[issues do GitHub](https://github.com/lextudio/OpenDevelop/issues). Diga qual versão você usa, conforme **Ajuda > Sobre**, e qual
sistema operacional.

## Convenções {#conventions}

**Compilar > Compilar Solução** significa: abra o menu **Compilar** e escolha **Compilar Solução**. **Ferramentas > Opções** abre a
janela de opções; os nomes depois disso são a categoria e a página nessa janela.

Os atalhos estão escritos para Windows e Linux. No macOS, Command também funciona no lugar de Ctrl; assim, Ctrl+S é também Command+S. O macOS reserva alguns atalhos para si, por isso alguns comandos têm outra tecla nele: **Executar sem depuração** é Alt+F5. Você pode alterar qualquer atalho em **Ferramentas > Opções > Geral > Teclado**.

A partir da 6.0.1, as teclas são as do Visual Studio, a menos que você escolha outro [esquema de teclado](shortcuts.md).
