# Suplementos extras (versão prévia)

O repositório [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publica suplementos que não são distribuídos no pacote do OpenDevelop. Instale-os pelo **Gerenciador de Suplementos** quando precisar deles.

> **Menos estáveis, menos suporte.** Esses suplementos são menos estáveis do que os que vêm com o OpenDevelop. Eles também recebem menos suporte. Espere partes ausentes, rótulos não traduzidos e funcionalidades que não funcionam em todas as plataformas. Relate problemas nas [issues do OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Instalá-los {#install-them}

O OpenDevelop 6.0 confia no `lextudio/opendevelop-addins` de fábrica. Os suplementos dele são listados em **Disponíveis**, em **Ferramentas > Gerenciador de Suplementos**. Eles vêm dos lançamentos do GitHub desse repositório como arquivos `.odaddin`.

1. Abra **Ferramentas > Gerenciador de Suplementos**.
2. Selecione um suplemento em **Disponíveis** e escolha **Instalar**. Nenhuma caixa de diálogo de confirmação aparece.
3. Reinicie o OpenDevelop. O suplemento é carregado depois da reinicialização.

O gerenciador oferece o lançamento mais recente do repositório. Se ele ainda mostrar um mais antigo, ou não mostrar um suplemento novo, escolha **Atualizar**: a lista pode vir de uma visita anterior.

O lançamento atual é `v6.0.2` e funciona com o OpenDevelop 6.0.0 e posteriores. Ele adiciona nove suplementos: Python, PowerShell, o depurador do Firefox, o designer do .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud e Copilot CLI for Chat. Os outros suplementos são os mesmos da `v6.0.1`. As notas de lançamento de [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) e [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) listam as mudanças e os problemas conhecidos.

Um suplemento que não oferece suporte ao seu sistema não é instalado. No macOS, **C++ Binding** mostra "Cpp Binding cannot be installed here: it supports only windows, and this is macos." O **File Type Registerer** também não é instalado no macOS.

Os 29 suplementos de `v6.0.2` somam juntos um download de cerca de 330 MB. O designer para Uno e WinUI responde por 117 MB deles, o designer do .NET MAUI por 87 MB e o Stride Game Studio por 70 MB.

## Os suplementos {#the-addins}

Instalei 14 suplementos da `v6.0.1` no OpenDevelop 6.0.1 no macOS (Apple silicon): todos, exceto Profiler, Cobertura de Código, Container Manager, File Type Registerer, Stride Game Studio e C++ Binding. Todos carregaram. Onde a última coluna cita a `v6.0.1`, eu vi o resultado nela. O restante vem de versões de teste e candidatas a lançamento anteriores, no macOS se não citar outro sistema. No Windows, os desenvolvedores instalaram três suplementos do lançamento `v6.0.0-rc12` com o Gerenciador de Suplementos, em uma das últimas versões de teste da 6.0.0: C++ Binding, Reporting e Workflow Designer. Os três carregaram. Compilações um pouco mais antigas dos outros também carregaram ali. No Ubuntu, os desenvolvedores instalaram o Workflow Designer e o Code Coverage com o Gerenciador de Suplementos: usaram o Workflow Designer, com suas caixas de diálogo sobre uma janela flutuante, e o Code Coverage apenas carregou.

| Suplemento | O que faz | Onde encontrá-lo | O que foi observado |
|---|---|---|---|
| [Python](python.md) | Conclusão de código, execução, depuração e testes para Python | Abrir um arquivo `.py` | Cores e a mensagem sobre o ty |
| [PowerShell](powershell.md) | Conclusão de código, execução e depuração de scripts | Abrir um arquivo `.ps1` | A conclusão de código funciona |
| [Depurador do Firefox](web-projects.md#debug-in-firefox) | Depura páginas no Firefox | Uma configuração `launch.json` do tipo `firefox` | É oferecido para uma pasta |
| [Designer do .NET MAUI](maui-designer.md) | Cria o design de páginas MAUI | Abrir um arquivo `.xaml` do MAUI | Funciona, com lacunas |
| [Copilot CLI for Chat](chat.md#github-copilot) | Adiciona o GitHub Copilot ao Chat | **Exibir > Chat** | É listado como agente |
| HTTP Client | Envia solicitações de arquivos `.http` | **Ferramentas > HTTP Client** | Funciona |
| Resource Editor | Edita arquivos `.resx` | Abra um arquivo `.resx` | Funciona |
| Expressões regulares | Testa expressões regulares | **Ferramentas > Expressões regulares** | Funciona |
| [Hex Editor](#hex-editor) | Mostra arquivos binários em hexadecimal | **Abrir com...** em um arquivo em **Projetos** | Funciona |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Cria atividades do Windows Workflow Foundation (CoreWF) | Abra um arquivo `.xaml` de fluxo de trabalho | Funciona |
| MewUI Designer | Cria janelas Aprillz.MewUI | Abra um arquivo `.mxaml` | Funciona |
| [GTK Designer](#gtk-designer) | Cria janelas para GTK 4 | Abra um arquivo `.ui` para GTK 4 | Funciona no Windows; a `v6.0.1` também no macOS |
| [Uno and WinUI Designer](#uno-and-winui-designer) | Cria XAML para Uno Platform e WinUI | Abra um arquivo `.xaml` de um projeto desse tipo | Novo na `v6.0.1` |
| Diagrama de Classes | Desenha os tipos de um projeto | **Diagrama de Classes** no menu de contexto do projeto | Funciona, com lacunas |
| Profiler | Grava perfis de CPU e de alocação | **Análise > Profiler** | Funciona, com lacunas |
| Cobertura de Código | Mostra qual código os testes executaram | **Análise > Teste > Executar todos os testes com cobertura de código** | Funciona, com lacunas |
| Container Manager | Lista contêineres e imagens | **Exibir > Contêineres** | Parcialmente |
| [Google Cloud](google-cloud.md) | Mostra o `gcloud`, os serviços e logs do Cloud Run, e implanta no Cloud Run | **Ferramentas > Google Cloud...** | Abre |
| [AWS Lambda](aws-lambda.md) | Mostra o `aws`, as funções e os logs do Lambda, e implanta no Lambda | **Ferramentas > AWS Lambda...** | Abre |
| [Azure Functions](azure-functions.md) | Cria e executa projetos do Azure Functions localmente | **Ferramentas > Azure Functions...** | Abre |
| [Aspire](aspire.md) | Cria aplicativos Aspire, executa o AppHost e anexa o depurador | **Ferramentas > Aspire...** | Funciona, com lacunas |
| Gerenciador de Banco de Dados | Navega por conexões de banco de dados | **Exibir > Gerenciador de Banco de Dados** | O painel abre |
| Code Quality | Mostra matrizes de dependências de assemblies | **Análise > Analisar Qualidade do Código** | Abre |
| Icon Editor | Edita arquivos `.ico` | Abra um arquivo `.ico` | Funciona no Windows; a `v6.0.1` também mostra um ícone no macOS |
| AddIn Scout | Navega pela árvore de suplementos carregada | **Ferramentas > AddIn Scout** | Funciona na `v6.0.1` |
| File Type Registerer | Registra os tipos de arquivo do OpenDevelop | **Ferramentas > Opções > Geral > Associações com formatos de arquivos** | Somente Windows |
| [Reporting](#report-designer) | Cria relatórios | Abra um arquivo `.srd` | Funciona no Windows, com lacunas; a `v6.0.1` abre um no macOS |
| [Stride Game Studio](#stride-game-studio) | Hospeda os editores de assets e de cenas do Stride | Abra o arquivo `.sdpkg` de um jogo Stride | Funciona, com lacunas |
| [C++ Binding](cpp-projects.md) | Abre e compila projetos C++ | Abra um arquivo `.vcxproj` | Funciona no Windows, com lacunas. Somente Windows |

Quanto aos nove suplementos novos da `v6.0.2`, os desenvolvedores instalaram os nove com o Gerenciador de Suplementos no OpenDevelop 6.0.2 no Ubuntu (ARM64). Todos foram listados e carregados. A última coluna informa o que foi visto lá. As páginas dos suplementos dizem mais.

## Observações por suplemento {#notes-per-addin}

### HTTP Client {#http-client}

Os arquivos `.http` recebem coloração de sintaxe. Coloque o cursor em uma solicitação e escolha **Ferramentas > HTTP Client > Send HTTP Request**, ou o mesmo comando no menu do botão direito. A resposta abre em um novo documento com a linha de status, os cabeçalhos e o corpo.

Todos os comandos desse suplemento estão em **Ferramentas > HTTP Client**.

Isso funciona bem com um projeto ASP.NET Core. O modelo `webapi` cria `Api.http` com uma solicitação `GET {{Api_HostAddress}}/weatherforecast/`:

1. Execute o projeto com **Executar Projeto sem Depurador**. A janela Saída mostra o endereço, como `Now listening on: http://localhost:5104`. O `@Api_HostAddress` no topo de `Api.http` tem o mesmo endereço.
2. Coloque o cursor na linha `GET` e envie-a. A resposta mostra `HTTP/1.1 200 OK` e a previsão em JSON.

O documento de resposta abre sem modificações, portanto **Salvar tudo** e as compilações não pedem para salvá-lo.

Uma solicitação que falha mostra uma janela de erro com o motivo, como "Request failed: Connection refused (127.0.0.1:18766)". Escolha **Continuar** para fechá-la.

### Resource Editor {#resource-editor}

Ele mostra o **Nome**, o **Tipo**, o **Conteúdo** e o **Comentário** de cada recurso, com uma caixa **Filtro**.

### Hex Editor {#hex-editor}

Um arquivo binário abre no editor de texto. Para vê-lo em hexadecimal, clique nele com o botão direito no painel **Projetos**, escolha **Abrir com...** e depois **Hex editor**.

O editor hexadecimal mostra o deslocamento, os bytes e o texto, 16 bytes por linha, com rótulos de coluna de `0` a `F`. Quando o editor é estreito, uma barra de rolagem horizontal move os bytes e o texto, e a coluna de deslocamento fica no lugar.

A coluna de texto mostra um caractere para cada byte: os caracteres ASCII imprimíveis como são, e um ponto para qualquer outro byte.

Arraste sobre bytes em qualquer uma das colunas para selecioná-los. A seleção é realçada nessa coluna e contornada na outra. Clicar em um byte coloca o cursor nele, e uma caixa pontilhada marca o mesmo byte na outra coluna. Ambos funcionam quando a exibição está rolada. A cópia de bytes não foi testada.

### Workflow Designer e MewUI Designer {#workflow-designer-and-mewui-designer}

Os dois abrem com uma exibição **Design** e uma de código-fonte lado a lado, e uma caixa de ferramentas.

- **Workflow Designer:** crie um fluxo de trabalho a partir de um dos seus modelos, ou abra um arquivo `.xaml` que tenha um. Em um projeto de console, a caixa de ferramentas da `v6.0.1` lista 43 atividades, e a linha de status informa o número de atividades no fluxo de trabalho.
- **MewUI Designer:** a versão prévia desenha a janela.

Com a `v6.0.1` no macOS, adicionei um fluxo de trabalho do modelo a um projeto de console, adicionei uma atividade **WriteLine** e o executei até o fim. Também abri um arquivo `.mxaml`.

**Localizar uma falha em um fluxo de trabalho.** Selecione uma atividade e escolha o botão **Breakpoint** acima do design (Ctrl+E, B), depois **Run**. Os botões ao lado continuam:

| Botão | O que faz | Teclas |
|---|---|---|
| **Continue** | Continua até o próximo ponto de interrupção | Ctrl+E, D |
| **Step** | Vai para a próxima atividade, também uma interna | Ctrl+E, S |
| **Step Over** | Vai para a próxima atividade no mesmo nível e executa as internas sem parar | |
| **Step Out** | Executa até sair da atividade ao redor desta | |

Um ponto de interrupção para antes de a atividade dele ser executada e permanece com a atividade quando você altera o fluxo de trabalho. Os passos de um fluxograma que não estão conectados também são mostrados. Os desenvolvedores testaram um ponto de interrupção e **Step Over** com o lançamento `v6.0.0-rc12` no Windows. Os outros botões e o restante deste parágrafo seguem as notas do lançamento e o código-fonte.

O design mostra a atividade em que uma execução para.

O mecanismo que executa o fluxo de trabalho vem do [Rehosted Workflow Designer](/pt-br/openavalon/showcase#rehosted-workflow-designer), de Andrei Oros.

### GTK Designer {#gtk-designer}

Ele adiciona uma guia **Design** a arquivos `.ui` feitos para GTK 4. Arquivos para GTK 3 abrem apenas no editor de texto. O GTK 4 precisa estar instalado no seu computador.

Um objeto que você renomeia no designer recebe o novo nome também no código, e **Desfazer** reverte os dois. Os desenvolvedores abriram uma janela com o designer no Windows. Eu não o testei.

Enquanto você arrasta um controle dentro de uma caixa, uma linha mostra para onde ele vai. Isso precisa do OpenDevelop 6.0.1.

### Designer para Uno e WinUI {#uno-and-winui-designer}

É o designer de XAML para projetos Uno Platform no Windows, no macOS e no Linux, e para projetos WinUI no Windows, com Hot Reload. Compile o projeto antes de abrir o XAML dele. A visualização de um projeto WinUI é sempre clara. Em **Ferramentas > Opções**, mantenha o host Surface, que é o padrão: o host Microsoft WinUI não faz parte do suplemento. Instalei este suplemento, mas não abri um projeto com ele.

### Designer de relatórios {#report-designer}

O suplemento **Reporting** cria relatórios, que são arquivos `.srd`. Escolha **Arquivo > Novo > Arquivo** e pesquise `report` para criar um vazio. Um relatório tem três guias: o design, o XML dele em **XmlView** e uma versão prévia em **WpfPreview**.

Você trabalha com o mouse:

- **Adicionar um item:** arraste-o do painel **Caixa de Ferramentas** para uma seção, ou selecione-o ali e desenhe-o. Há `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` e `Image`.
- **Alterá-lo:** mova-o, também para outra seção, ou arraste as alças dele. Desenhe uma moldura em torno de vários itens para selecioná-los. O painel **Propriedades** mostra o que eles têm em comum.
- **Mais comandos:** clique com o botão direito em um item para **Recortar**, **Copiar**, **Colar**, **Excluir** e **Ver Código**. Em um lugar vazio de uma seção, existe apenas **Colar**. As próprias seções não podem ser excluídas.

Um relatório do SharpDevelop 4 mantém o que este designer não conhece quando você o salva.

**Grupos e classificação** são editados em **Propriedades** ou em uma caixa de diálogo. A visualização mostra linhas de exemplo, não dados do seu banco de dados, e exporta para PDF.

O que não funciona como você talvez espere:

- `sum()` no rodapé da página soma todas as linhas do relatório, não as da página, como no SharpDevelop 4.
- Um item com um texto de mais de 200 caracteres pode não ser excluído.
- **Arquivo > Abrir** pelas teclas, Ctrl+O, não faz nada enquanto o design tem o foco. Clique antes em outro painel.

Com a `v6.0.1` no macOS, abri no designer um relatório criado a partir do modelo. Não o editei.

Os desenvolvedores testaram o restante no Windows com as próprias compilações do OpenDevelop e do suplemento. Com o lançamento `v6.0.0-rc12`, eles moveram um item, salvaram o relatório e abriram o menu do botão direito. Os dois últimos pontos da lista foram vistos com esse lançamento.

### Stride Game Studio {#stride-game-studio}

Os desenvolvedores do OpenDevelop abriram cenas com o lançamento `v6.0.0-rc9` no macOS. Apenas um jogo Stride pode estar aberto por vez.

Um jogo criado com uma versão mais antiga do Stride precisa de uma atualização, por exemplo da 4.3 para a 4.4. O OpenDevelop pergunta antes e lista o que muda:

- **Skip** não altera nada. O jogo não abre.
- **Upgrade** altera o projeto e abre o jogo. O arquivo de projeto original é mantido em uma pasta `.stride-backup-` com o horário, ao lado do jogo.

Uma atualização pode quebrar assets, portanto faça o commit ou copie o jogo antes. Reinicie o OpenDevelop depois de **Skip**: no lançamento `v6.0.0-rc9`, até lá nenhum jogo Stride abre, embora a mensagem diga que você pode fechar o arquivo e abri-lo novamente.

Testei as duas respostas com um jogo pequeno sem assets, em uma versão de teste do OpenDevelop 6.0.0 no macOS com Apple silicon.

### Diagrama de Classes {#class-diagram}

Escolha **Diagrama de Classes** no menu de contexto de um projeto no painel **Projetos**. Isso cria `<project>.cd` e desenha os tipos do projeto. A linha de status conta os tipos e as relações deles.

As propriedades que um `record` declara no construtor primário não são mostradas. Apenas as propriedades no corpo do record aparecem.

### Profiler {#profiler}

**Análise > Profiler > Criar Perfil do Projeto Atual (CPU)** inicia o projeto de inicialização e mostra uma pequena janela, "Collecting samples...". Use o programa e depois escolha **Parar e Mostrar Relatório**. O relatório abre como `cpu.nettrace`, com uma linha do tempo e uma **Árvore de Chamadas**. Os arquivos dele são mantidos na pasta `.od/profiling` da solução.

Em um projeto ASP.NET Core, a maior parte da árvore de chamadas era o processo `dotnet run` (`Microsoft.DotNet.Cli...`), não o aplicativo web. O criador de perfil não foi testado com um projeto de console ou de desktop.

### Cobertura de Código {#code-coverage}

**Análise > Teste > Executar todos os testes com cobertura de código** compila os testes, os executa com o AltCover e abre o painel **Cobertura de Código**.

Com um projeto xUnit feito a partir do modelo `xunit`, o painel listou os assemblies do framework de testes (`xunit.core`, `Microsoft.TestPlatform...`) e informou que nenhum código deles foi visitado. O modelo não tem um projeto em teste. A cobertura de um projeto em teste separado não foi testada.

### Container Manager {#container-manager}

O painel **Contêineres** encontrou a ferramenta de linha de comando `container` da Apple e mostrou a versão dela e uma contagem, como "1 containers (1 running), 8 images". A própria lista ficou vazia. **Ferramentas > Container Manager...** não foi testado.

O suplemento também dá cores a Dockerfiles. Consulte [Realce e conclusão de código em Dockerfile](dockerfile.md).

**Depurar um projeto .NET em um contêiner.** Não testei isso. O projeto precisa ter como destino o .NET 10 ou mais recente.

- **Add Container Launch Profile**, no menu de contexto de um projeto, grava um perfil de inicialização com `"commandName": "Docker"`. Com esse perfil, F5 depura o projeto em um novo contêiner Linux, e Ctrl+F5 o executa ali. O contêiner é removido quando o programa termina.
- **Attach Debugger**, na lista de contêineres, conecta o depurador a um programa .NET em um contêiner em execução.
- O [Hot Reload](debugging.md#change-code-while-it-runs) de C# funciona em um contêiner. Com F5, ele não precisa de nada a mais. Com **Attach Debugger**, o contêiner precisa ter sido iniciado com `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` e precisa executar o mesmo build que está na pasta de saída do projeto. Caso contrário, a saída **Depurar** tem uma linha que começa com "No Hot Reload:" e informa o motivo, e você pode depurar sem ele.
- Logo depois que você abre um projeto, as referências dele ainda estão sendo carregadas. O OpenDevelop pode então pedir que você aplique a alteração novamente daqui a pouco.

O Hot Reload foi testado com um aplicativo de console .NET 10 no `container` da Apple no macOS com Apple silicon. Projetos web, Docker, Podman, Windows e Linux não foram testados.

### Gerenciador de Banco de Dados {#database-explorer-and-chat}

O painel mostra **Adicionar conexão...** e um nó **Bancos de Dados**. Os desenvolvedores fizeram uma conexão com SQLite no Linux e no macOS. Não testei nenhuma.

O [Chat](chat.md) faz parte do OpenDevelop e não é um suplemento que você instala.

### Code Quality {#code-quality}

Ele abre o **Code Quality Analyzer** com uma guia **Matriz de Dependências**, os botões **Adicionar Assembly** e **Adicionar Assembly do Projeto Atual**, e "Please select an assembly". O carregamento de um assembly não foi testado.

### Expressões regulares {#regular-expressions-toolkit}

Ela abre como uma guia de documento. Digite um padrão em **Regex** e um texto na caixa abaixo, depois escolha **Localizar**. As correspondências são listadas com **Valor**, **Índice**, **Fim**, **Comprimento** e **Grupos**. Apenas **Localizar** foi testado.

### AddIn Scout {#addin-scout}

A guia abre com a lista dos suplementos e seus caminhos à esquerda e os detalhes à direita.

### Icon Editor {#addins-that-did-not-work}

Ele mostra as imagens de um ícone em todos os tamanhos e profundidades de cor. Os desenvolvedores testaram no Windows, e eu abri um ícone com a `v6.0.1` no macOS.

### Regras do StyleCop {#stylecop}

O suplemento Source Analysis, que verificava o código com o StyleCop, não é mais lançado. Se você o tiver, remova-o no **Gerenciador de Suplementos**. Ele não é necessário: [adicione o pacote NuGet](packages.md#add-a-package) `StyleCop.Analyzers` ao seu projeto C#. Quando você compila, o compilador relata as regras como avisos com números como SA1300. Testei a versão 1.2.0-beta.556 do pacote com um pequeno projeto de console no macOS e `dotnet build`, não no IDE.

## Remover um suplemento {#remove-an-addin}

Selecione-o em **Instalados**, escolha **Desinstalar** ou **Desabilitar** e reinicie. Consulte [Suplementos](addins.md).
