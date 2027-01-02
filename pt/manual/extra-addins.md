# Suplementos adicionais (pré-visualização)

O repositório [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publica suplementos que não são distribuídos no pacote do OpenDevelop. Instale-os a partir do **Gestor de suplementos** quando precisar deles.

> **Menos estáveis, menos suporte.** Estes suplementos são menos estáveis do que os que vêm com o OpenDevelop. Também têm menos suporte. Conte com partes em falta, etiquetas por traduzir e funcionalidades que não funcionam em todas as plataformas. Comunique problemas nas [issues do OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Instalá-los {#install-them}

O OpenDevelop 6.0 confia de origem em `lextudio/opendevelop-addins`. Os respetivos suplementos aparecem em **Disponíveis** em **Ferramentas > Gestor de suplementos**. Vêm das GitHub Releases desse repositório como ficheiros `.odaddin`.

1. Abra **Ferramentas > Gestor de suplementos**.
2. Selecione um suplemento em **Disponíveis** e escolha **Instalar**. Não aparece nenhuma caixa de confirmação.
3. Reinicie o OpenDevelop. O suplemento é carregado após o reinício.

O gestor oferece a versão mais recente do repositório. Se ainda mostrar uma mais antiga, ou não mostrar um suplemento novo, escolha **Atualizar**: a lista pode vir de uma visita anterior.

A versão atual é a `v6.0.2` e funciona com o OpenDevelop 6.0.0 e posteriores. Acrescenta nove suplementos: Python, PowerShell, o depurador do Firefox, o designer .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud e Copilot CLI for Chat. Os restantes suplementos são os mesmos da `v6.0.1`. As notas de versão da [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) e da [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) indicam as alterações e os problemas conhecidos.

Um suplemento que não suporte o seu sistema não é instalado. Em macOS, o **C++ Binding** mostra "Cpp Binding cannot be installed here: it supports only windows, and this is macos." O **File Type Registerer** também não é instalado em macOS.

Os 29 suplementos da `v6.0.2` são em conjunto uma transferência de cerca de 330 MB. O designer para Uno e WinUI representa 117 MB, o designer .NET MAUI 87 MB e o Stride Game Studio 70 MB.

## Os suplementos {#the-addins}

Instalei 14 suplementos da `v6.0.1` no OpenDevelop 6.0.1 em macOS (Apple silicon): todos exceto Profiler, Code Coverage, Container Manager, File Type Registerer, Stride Game Studio e C++ Binding. Todos se carregaram. Onde a última coluna refere a `v6.0.1`, vi-o nessa versão. O resto vem de compilações de teste e versões candidatas anteriores, em macOS se não indicar outro sistema. Em Windows, os programadores instalaram três suplementos da versão `v6.0.0-rc12` com o Gestor de suplementos, numa versão de teste tardia da 6.0.0: C++ Binding, Reporting e Workflow Designer. Os três carregaram-se. Compilações ligeiramente mais antigas dos outros também se carregaram aí. No Ubuntu, os programadores instalaram o Workflow Designer e o Code Coverage com o Gestor de suplementos: utilizaram o Workflow Designer, com as suas caixas de diálogo sobre uma janela flutuante, e o Code Coverage apenas foi carregado.

| Suplemento | O que faz | Onde encontrar | O que se viu |
|---|---|---|---|
| [Python](python.md) | Conclusão de código, execução, depuração e testes para Python | Abrir um ficheiro `.py` | Cores e a mensagem sobre o ty |
| [PowerShell](powershell.md) | Conclusão de código, execução e depuração de scripts | Abrir um ficheiro `.ps1` | A conclusão de código funciona |
| [Depurador do Firefox](web-projects.md#debug-in-firefox) | Depura páginas no Firefox | Uma configuração `launch.json` do tipo `firefox` | É oferecido para uma pasta |
| [Designer .NET MAUI](maui-designer.md) | Desenha páginas MAUI | Abrir um ficheiro `.xaml` do MAUI | Funciona, com lacunas |
| [Copilot CLI for Chat](chat.md#github-copilot) | Acrescenta o GitHub Copilot ao Chat | **Ver > Chat** | Aparece listado como agente |
| HTTP Client | Envia pedidos a partir de ficheiros `.http` | **Ferramentas > HTTP Client** | Funciona |
| Resource Editor | Edita ficheiros `.resx` | Abra um ficheiro `.resx` | Funciona |
| Regular Expressions Toolkit | Testa expressões regulares | **Ferramentas > Ferramentas de expressões regulares** | Funciona |
| [Hex Editor](#hex-editor) | Mostra ficheiros binários em hexadecimal | **Abrir com...** num ficheiro em **Projetos** | Funciona |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Desenha atividades do Windows Workflow Foundation (CoreWF) | Abra um ficheiro `.xaml` de fluxo de trabalho | Funciona |
| MewUI Designer | Desenha janelas Aprillz.MewUI | Abra um ficheiro `.mxaml` | Funciona |
| [GTK Designer](#gtk-designer) | Desenha janelas para GTK 4 | Abra um ficheiro `.ui` para GTK 4 | Funciona em Windows; a `v6.0.1` também em macOS |
| [Uno and WinUI Designer](#uno-and-winui-designer) | Desenha XAML para Uno Platform e WinUI | Abra um ficheiro `.xaml` de um projeto deste tipo | Novo na `v6.0.1` |
| Class Diagram | Desenha os tipos de um projeto | **Diagrama de classes** no menu de contexto do projeto | Funciona, com lacunas |
| Profiler | Regista perfis de CPU e de alocações | **Análise > Profiler** | Funciona, com lacunas |
| Code Coverage | Mostra que código os testes executaram | **Análise > Teste > Executar todos os testes com cobertura de código** | Funciona, com lacunas |
| Container Manager | Lista contentores e imagens | **Ver > Contentores** | Parcialmente |
| [Google Cloud](google-cloud.md) | Mostra o `gcloud`, os serviços e registos do Cloud Run, e implementa no Cloud Run | **Ferramentas > Google Cloud...** | Abre-se |
| [AWS Lambda](aws-lambda.md) | Mostra o `aws`, as funções e registos Lambda, e implementa no Lambda | **Ferramentas > AWS Lambda...** | Abre-se |
| [Azure Functions](azure-functions.md) | Cria e executa projetos Azure Functions localmente | **Ferramentas > Azure Functions...** | Abre-se |
| [Aspire](aspire.md) | Cria aplicações Aspire, executa o AppHost e anexa o depurador | **Ferramentas > Aspire...** | Funciona, com lacunas |
| Database Explorer | Navega em ligações a bases de dados | **Ver > Explorador de bases de dados** | O painel abre-se |
| Code Quality | Mostra matrizes de dependências de assemblagens | **Análise > Analisar qualidade do código** | Abre-se |
| Icon Editor | Edita ficheiros `.ico` | Abra um ficheiro `.ico` | Funciona em Windows; a `v6.0.1` também mostra um ícone em macOS |
| AddIn Scout | Navega na árvore de AddIn carregada | **Ferramentas > AddIn Scout** | Funciona na `v6.0.1` |
| File Type Registerer | Regista os tipos de ficheiro do OpenDevelop | **Ferramentas > Opções > Geral > Associações de tipos de ficheiro** | Apenas Windows |
| [Reporting](#report-designer) | Desenha relatórios | Abra um ficheiro `.srd` | Funciona em Windows, com lacunas; a `v6.0.1` abre um em macOS |
| [Stride Game Studio](#stride-game-studio) | Aloja os editores de recursos e de cenas do Stride | Abra o ficheiro `.sdpkg` de um jogo Stride | Funciona, com lacunas |
| [C++ Binding](cpp-projects.md) | Abre e compila projetos C++ | Abra um ficheiro `.vcxproj` | Funciona em Windows, com lacunas. Apenas Windows |

Quanto aos nove suplementos novos da `v6.0.2`, os programadores instalaram os nove com o Gestor de suplementos no OpenDevelop 6.0.2 em Ubuntu (ARM64). Todos foram listados e carregados. A última coluna indica o que aí se viu. As páginas dos suplementos dizem mais.

## Notas por suplemento {#notes-per-addin}

### HTTP Client {#http-client}

Os ficheiros `.http` recebem coloração de sintaxe. Coloque o cursor num pedido e escolha **Ferramentas > HTTP Client > Enviar pedido HTTP**, ou o mesmo comando no menu do botão direito. A resposta abre-se num novo documento com a linha de estado, os cabeçalhos e o corpo.

Todos os comandos deste suplemento estão em **Ferramentas > HTTP Client**.

Isto funciona bem com um projeto ASP.NET Core. O modelo `webapi` cria `Api.http` com um pedido `GET {{Api_HostAddress}}/weatherforecast/`:

1. Execute o projeto com **Executar projeto sem depurador**. A janela Saída mostra o endereço, como `Now listening on: http://localhost:5104`. `@Api_HostAddress` no topo de `Api.http` tem o mesmo endereço.
2. Coloque o cursor na linha `GET` e envie-o. A resposta mostra `HTTP/1.1 200 OK` e a previsão em JSON.

O documento de resposta abre-se sem alterações, pelo que **Guardar tudo** e as compilações não lhe pedem para o guardar.

Um pedido que falhe mostra uma janela de erro com o motivo, como "Request failed: Connection refused (127.0.0.1:18766)". Escolha **Continuar** para a fechar.

### Resource Editor {#resource-editor}

Mostra o **Nome**, o **Tipo**, o **Conteúdo** e o **Comentário** de cada recurso, com uma caixa **Filtro**.

### Hex Editor {#hex-editor}

Um ficheiro binário abre-se no editor de texto. Para o ver em hexadecimal, clique nele com o botão direito no painel **Projetos**, escolha **Abrir com...** e depois **Hex editor**.

O editor hexadecimal mostra o deslocamento, os bytes e o texto, 16 bytes por linha, com as etiquetas de coluna `0` a `F`. Quando o editor é estreito, uma barra de deslocamento horizontal move os bytes e o texto, e a coluna do deslocamento permanece no lugar.

A coluna de texto mostra um carácter por cada byte: os carateres ASCII imprimíveis tal como são e um ponto para qualquer outro byte.

Arraste sobre os bytes em qualquer uma das colunas para os selecionar. A seleção é realçada nessa coluna e contornada na outra. Clicar num byte coloca nele o cursor, e uma caixa ponteada assinala o mesmo byte na outra coluna. Ambos funcionam quando a vista está deslocada. A cópia de bytes não foi experimentada.

### Workflow Designer e MewUI Designer {#workflow-designer-and-mewui-designer}

Ambos se abrem com uma vista **Design** e uma vista de código-fonte lado a lado, e uma caixa de ferramentas.

- **Workflow Designer:** crie um fluxo de trabalho a partir de um dos seus modelos, ou abra um ficheiro `.xaml` que tenha um. Num projeto de consola, a caixa de ferramentas da `v6.0.1` apresenta 43 atividades e a linha de estado indica o número de atividades no fluxo de trabalho.
- **MewUI Designer:** a pré-visualização desenha a janela.

Com a `v6.0.1` em macOS, adicionei um fluxo de trabalho do modelo a um projeto de consola, adicionei uma atividade **WriteLine** e executei-o até ao fim. Também abri um ficheiro `.mxaml`.

**Encontrar uma falha num fluxo de trabalho.** Selecione uma atividade e escolha o botão **Ponto de interrupção** acima do design (Ctrl+E, B) e depois **Executar**. Os botões ao lado continuam:

| Botão | O que faz | Teclas |
|---|---|---|
| **Continuar** | Avança até ao próximo ponto de interrupção | Ctrl+E, D |
| **Passo** | Vai para a atividade seguinte, também uma interior | Ctrl+E, S |
| **Passar por cima** | Vai para a atividade seguinte no mesmo nível e executa as interiores sem parar | |
| **Sair da função** | Executa até sair da atividade que envolve esta | |

Um ponto de interrupção para antes de a respetiva atividade ser executada, e permanece na atividade quando altera o fluxo de trabalho. Os passos de um fluxograma que não estão ligados também são mostrados. Os programadores experimentaram um ponto de interrupção e **Passar por cima** com a versão `v6.0.0-rc12` em Windows. Os outros botões e o resto deste parágrafo seguem as notas da versão e o código-fonte.

O design mostra a atividade em que uma execução para.

O motor que executa o fluxo de trabalho vem do [Rehosted Workflow Designer](/pt/openavalon/showcase#rehosted-workflow-designer) de Andrei Oros.

### GTK Designer {#gtk-designer}

Adiciona um separador **Design** aos ficheiros `.ui` feitos para GTK 4. Os ficheiros para GTK 3 abrem-se apenas no editor de texto. O GTK 4 tem de estar instalado no seu computador.

Um objeto que renomeie no designer recebe o novo nome também no código, e **Desfazer** repõe ambos. Os programadores abriram uma janela com o designer em Windows. Não o experimentei.

Enquanto arrasta um controlo dentro de uma caixa, uma linha mostra para onde irá. Isto requer o OpenDevelop 6.0.1.

### Designer para Uno e WinUI {#uno-and-winui-designer}

É o designer de XAML para projetos Uno Platform em Windows, macOS e Linux, e para projetos WinUI em Windows, com Hot Reload. Compile o projeto antes de abrir o respetivo XAML. A pré-visualização de um projeto WinUI é sempre clara. Em **Ferramentas > Opções**, mantenha o anfitrião Surface, que é a predefinição: o anfitrião Microsoft WinUI não faz parte do suplemento. Instalei este suplemento, mas não abri nenhum projeto com ele.

### Designer de relatórios {#report-designer}

O suplemento **Reporting** desenha relatórios, que são ficheiros `.srd`. Escolha **Ficheiro > Novo > Ficheiro** e procure `report` para criar um vazio. Um relatório tem três separadores: o design, o seu XML em **XmlView** e uma pré-visualização em **WpfPreview**.

Trabalha com o rato:

- **Adicionar um item:** arraste-o do painel **Caixa de ferramentas** para uma secção, ou selecione-o aí e desenhe-o. Há `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` e `Image`.
- **Alterá-lo:** mova-o, também para outra secção, ou arraste as respetivas pegas. Desenhe uma moldura à volta de vários itens para os selecionar. O painel **Propriedades** mostra o que têm em comum.
- **Mais comandos:** clique com o botão direito num item para **Cortar**, **Copiar**, **Colar**, **Eliminar** e **Ver código**. Num espaço vazio de uma secção, só existe **Colar**. As próprias secções não podem ser eliminadas.

Um relatório do SharpDevelop 4 mantém, quando o guarda, o que este designer não conhece.

**Grupos e ordenação** são editados em **Propriedades** ou numa caixa de diálogo. A pré-visualização mostra linhas de exemplo, não dados da sua base de dados, e exporta para PDF.

O que não funciona como poderá esperar:

- `sum()` no rodapé da página soma todas as linhas do relatório, não as da página, como no SharpDevelop 4.
- Um item com um texto com mais de 200 carateres pode não ser eliminado.
- **Ficheiro > Abrir** pelas teclas, Ctrl+O, não faz nada enquanto o design tem o foco. Clique primeiro noutro painel.

Com a `v6.0.1` em macOS, abri no designer um relatório criado a partir do modelo. Não o editei.

Os programadores experimentaram o resto em Windows com as suas próprias compilações do OpenDevelop e do suplemento. Com a versão `v6.0.0-rc12`, moveram um item, guardaram o relatório e abriram o menu do botão direito. Os dois últimos pontos da lista foram observados com essa versão.

### Stride Game Studio {#stride-game-studio}

Os programadores do OpenDevelop abriram cenas com a versão `v6.0.0-rc9` em macOS. Só um jogo Stride pode estar aberto de cada vez.

Um jogo criado com uma versão mais antiga do Stride precisa de uma atualização, por exemplo de 4.3 para 4.4. O OpenDevelop pergunta primeiro e indica o que muda:

- **Ignorar** não altera nada. O jogo não se abre.
- **Upgrade** altera o projeto e abre o jogo. O ficheiro de projeto original é guardado numa pasta `.stride-backup-` com a hora, junto ao jogo.

Uma atualização pode danificar recursos, por isso faça commit ou uma cópia do jogo antes. Reinicie o OpenDevelop depois de **Ignorar**: na versão `v6.0.0-rc9`, até lá nenhum jogo Stride se abre, embora a mensagem diga que pode fechar o ficheiro e voltar a abri-lo.

Experimentei ambas as respostas com um pequeno jogo sem recursos, numa versão de teste do OpenDevelop 6.0.0 em macOS com Apple silicon.

### Class Diagram {#class-diagram}

Escolha **Diagrama de classes** no menu de contexto de um projeto no painel **Projetos**. Cria `<project>.cd` e desenha os tipos do projeto. A linha de estado conta os tipos e as respetivas relações.

As propriedades que um `record` declara no construtor primário não são mostradas. Só aparecem as propriedades no corpo do record.

### Profiler {#profiler}

**Análise > Profiler > Criar perfil do projeto atual (CPU)** arranca o projeto de arranque e mostra uma pequena janela, "Collecting samples...". Utilize o programa e depois escolha **Parar e mostrar relatório**. O relatório abre-se como `cpu.nettrace`, com uma linha temporal e uma **Árvore de chamadas**. Os respetivos ficheiros são guardados na pasta `.od/profiling` da solução.

Num projeto ASP.NET Core, a maior parte da árvore de chamadas era o processo `dotnet run` (`Microsoft.DotNet.Cli...`), não a aplicação Web. O profiler não foi experimentado com um projeto de consola ou de ambiente de trabalho.

### Code Coverage {#code-coverage}

**Análise > Teste > Executar todos os testes com cobertura de código** compila os testes, executa-os com o AltCover e abre o painel **Cobertura de código**.

Com um projeto xUnit criado a partir do modelo `xunit`, o painel apresentou as assemblagens da framework de testes (`xunit.core`, `Microsoft.TestPlatform...`) e não indicou nenhum do respetivo código como visitado. O modelo não tem um projeto sob teste. A cobertura de um projeto separado sob teste não foi experimentada.

### Container Manager {#container-manager}

O painel **Contentores** encontrou a ferramenta de linha de comandos `container` da Apple e mostrou a respetiva versão e uma contagem, como "1 containers (1 running), 8 images". A própria lista ficou vazia. **Ferramentas > Container Manager** não foi experimentado.

O suplemento também colore os Dockerfiles. Consulte [Realce e conclusão de Dockerfile](dockerfile.md).

**Depurar um projeto .NET num contentor.** Não experimentei isto. O projeto tem de ter como destino o .NET 10 ou mais recente.

- **Adicionar perfil de arranque de contentor**, no menu de contexto de um projeto, escreve um perfil de arranque com `"commandName": "Docker"`. Com esse perfil, F5 depura o projeto num novo contentor Linux e Ctrl+F5 executa-o aí. O contentor é removido quando o programa termina.
- **Anexar depurador**, na lista de contentores, liga o depurador a um programa .NET num contentor em execução.
- O [Hot Reload](debugging.md#change-code-while-it-runs) de C# funciona num contentor. Com F5 não precisa de nada adicional. Com **Anexar depurador**, o contentor tem de ter sido arrancado com `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` e tem de executar a mesma compilação que está na pasta de saída do projeto. Caso contrário, a saída **Depurar** tem uma linha que começa por "No Hot Reload:" e indica o motivo, e pode depurar sem ele.
- Logo após abrir um projeto, as respetivas referências ainda estão a ser carregadas. O OpenDevelop pode então pedir-lhe que aplique a alteração novamente daqui a momentos.

O Hot Reload foi testado com uma aplicação de consola .NET 10 no `container` da Apple em macOS com Apple silicon. Os projetos Web, o Docker, o Podman, o Windows e o Linux não foram testados.

### Database Explorer {#database-explorer-and-chat}

O painel mostra **Adicionar ligação...** e um nó **Bases de dados**. Os programadores fizeram uma ligação a SQLite em Linux e macOS. Não experimentei nenhuma.

O [Chat](chat.md) faz parte do OpenDevelop e não é um suplemento que se instale.

### Code Quality {#code-quality}

Abre o **Analisador de qualidade do código** com um separador **Matriz de dependências**, os botões **Adicionar assemblagem** e **Adicionar assemblagem do projeto atual**, e "Please select an assembly". O carregamento de uma assemblagem não foi experimentado.

### Regular Expressions Toolkit {#regular-expressions-toolkit}

Abre-se como um separador de documento. Escreva um padrão em **Regex** e algum texto na caixa por baixo, e escolha **Localizar**. As correspondências são apresentadas com o respetivo **Valor**, **Índice**, **Fim**, **Comprimento** e **Grupos**. Só **Localizar** foi experimentado.

### AddIn Scout {#addin-scout}

O separador abre-se com a lista dos suplementos e respetivos caminhos à esquerda e os detalhes à direita.

### Icon Editor {#addins-that-did-not-work}

Mostra as imagens de um ícone em todos os tamanhos e profundidades de cor. Os programadores experimentaram-no em Windows, e eu abri um ícone com a `v6.0.1` em macOS.

### Regras StyleCop {#stylecop}

O suplemento Source Analysis, que verificava o código com o StyleCop, já não é publicado. Se o tiver, remova-o no **Gestor de suplementos**. Não é necessário: [adicione o pacote NuGet](packages.md#add-a-package) `StyleCop.Analyzers` ao seu projeto C#. Quando compila, o compilador comunica as regras como avisos com números como SA1300. Experimentei a versão 1.2.0-beta.556 do pacote com um pequeno projeto de consola em macOS e `dotnet build`, não no IDE.

## Remover um suplemento {#remove-an-addin}

Selecione-o em **Instalados**, escolha **Desinstalar** ou **Desativar** e reinicie. Consulte [Suplementos](addins.md).
