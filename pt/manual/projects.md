# Projetos e soluções

Uma **solução** agrupa os projetos que pertencem ao mesmo conjunto, e um **projeto** compila um programa ou uma biblioteca. O painel **Projetos** mostra ambos em árvore: a solução, os seus projetos, e os ficheiros e as dependências de cada projeto. Se o painel não estiver visível, abra-o no menu **Ver**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Abrir um projeto que já tem](walkthroughs/open-existing-project.md), [Trabalhar com vários projetos](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Abrir uma solução {#open-a-solution}

Escolha **Ficheiro > Abrir > Projeto/Solução** (Ctrl+Shift+O) e selecione um ficheiro de solução (`.sln` ou `.slnx`) ou um ficheiro de projeto. Um ficheiro de projeto abre-se numa solução própria. Para criar uma nova, consulte [O seu primeiro projeto](first-project.md).

### Quando o OpenDevelop já está aberto {#choose-a-window}

A partir da versão 6.0.1: se iniciar o OpenDevelop novamente com ficheiros para abrir, por exemplo com um gestor de ficheiros ou na linha de comandos, ele pergunta **Em que janela pretende abrir** esses ficheiros. Escolha uma das janelas abertas ou **Nova janela** e clique em **OK**. **Cancelar** não abre nada. Uma solução, um projeto ou uma pasta abre sempre numa janela própria.

## Os projetos têm de ser do estilo SDK {#sdk-style}

O OpenDevelop só suporta projetos do estilo SDK. O ficheiro de um projeto destes indica um SDK, normalmente na primeira linha:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Um ficheiro de projeto antigo tem um `ToolsVersion`, importa ele próprio ficheiros como `Microsoft.CSharp.targets` e enumera todos os ficheiros de código-fonte. Tem muitas vezes um `packages.config` ao lado. Um projeto destes não é suportado, mesmo que uma parte pareça funcionar. Converta-o primeiro:

- **Com uma ferramenta:** no Visual Studio em Windows, peça ao agente de modernização do GitHub Copilot que converta os seus projetos para o estilo SDK. O agente também passa `packages.config` para referências de pacotes. Consulte [Conversão para o estilo SDK](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) na documentação da Microsoft. O .NET Upgrade Assistant, mais antigo, foi preterido.
- **À mão:** crie um novo projeto do mesmo tipo e adicione-lhe os seus ficheiros de código-fonte, pacotes e referências. A Microsoft descreve [o ficheiro de projeto](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Não experimentei a ferramenta.

Os projetos C++ (`.vcxproj`) são a exceção. Precisam de um suplemento e só funcionam em Windows: consulte [Projetos C++](cpp-projects.md).

## Abrir uma pasta {#open-a-folder}

**Ficheiro > Abrir > Abrir pasta** abre uma pasta que não precisa de uma solução. O painel **Projetos** mostra então uma **Vista de pasta** dos ficheiros, sem `node_modules`, e o título do painel indica-o. O botão **Alternar entre soluções e vistas disponíveis** do painel alterna entre a pasta e as soluções encontradas nela.

A Vista de pasta acompanha os ficheiros e as pastas que outros programas criam, mudam de nome ou apagam, por isso não precisa de **Atualizar**. Verifiquei isto em macOS com Apple silicon, não em Windows nem em Linux.

## Aplicações C# baseadas em ficheiro {#file-based-apps}

Um único ficheiro `.cs` com diretivas `#:`, que `dotnet run` executa sem um projeto, funciona no IDE. Abra a respetiva pasta e depois o ficheiro: o editor analisa-o como um programa desse tipo. **Compilar > Compilar aplicação baseada em ficheiro** compila-o, e **Compilar > Converter aplicação baseada em ficheiro em projeto** escreve um projeto numa pasta ao lado do ficheiro e mantém o ficheiro.

O ficheiro não precisa de nenhuma diretiva: um ficheiro `.cs` que tenha instruções de nível superior ou um método `Main` estático também funciona, a não ser que a sua pasta ou uma pasta acima tenha um projeto C# (`.csproj` ou `.shproj`). Nesse caso, o ficheiro pertence a esse projeto.

| Para fazer isto | Comando |
|---|---|
| Depurar o ficheiro, com pontos de interrupção | F5, ou **Depurar aplicação baseada em ficheiro** no menu de contexto do editor |
| Executá-lo no painel **Terminal** | Ctrl+F5 (Alt+F5 no macOS), ou **Executar aplicação baseada em ficheiro** no menu de contexto do editor |

Os dois comandos do menu de contexto também funcionam sem uma pasta aberta ou enquanto está aberta uma solução. Com uma solução aberta, F5 inicia a solução.

Numa pasta aberta, F5 e Ctrl+F5 iniciam o ficheiro do editor ativo. Se esse ficheiro não puder ser executado sozinho, procuram outro programa na pasta, como o único ficheiro `.cs` deste tipo no nível superior. Se houver vários, o OpenDevelop pede-lhe que abra o que quer executar.

Para dar argumentos ou variáveis de ambiente ao programa, escolha **Depurar > Definições de arranque da aplicação baseada em ficheiro**. Este comando abre um ficheiro ao lado do programa, por exemplo `hello.run.json` para `hello.cs`. Defina aí `commandLineArgs`. F5 e Ctrl+F5 utilizam-no.

Experimentei isto com um pequeno programa numa versão de teste da 6.0.0 em macOS com Apple silicon: o ponto de interrupção, as variáveis e a saída funcionaram. Experimentei os argumentos através da automatização do IDE. Não experimentei Windows nem Linux.

## Projetos Node {#node-projects}

O OpenDevelop também tem projetos Node (`.nodeproj`). Numa pasta com um `package.json`, **Alternar entre soluções e vistas disponíveis** oferece a criação de um.

Um novo projeto é carregado em macOS. Não verifiquei Windows nem Linux.

## Adicionar a um projeto {#add-to-a-project}

O menu **Projeto** e o menu de contexto do painel **Projetos** partilham os comandos **Adicionar**:

| Para fazer isto | Comando |
|---|---|
| Criar um projeto na solução | **Adicionar > Novo projeto** |
| Criar um ficheiro a partir de um modelo, como uma classe | **Adicionar > Novo item** |
| Criar um ficheiro ou uma pasta vazios | **Adicionar > Novo ficheiro**, **Adicionar > Nova pasta** |
| Utilizar um ficheiro ou uma pasta que já existe | **Adicionar > Adicionar ficheiro existente**, **Adicionar > Adicionar pasta existente** |

Alguns comandos só aparecem onde fazem sentido. **Adicionar > Novo projeto**, por exemplo, é oferecido numa solução.

A partir da versão 6.0.1, **Adicionar > Novo item** tem modelos de **Janela WPF**, **Controlo de utilizador WPF**, **Página WPF** e **Dicionário de recursos WPF**, além de **Formulário do Windows** e **Controlo de utilizador do Windows Forms**, em C# e Visual Basic. Aparecem no início da lista, e apenas num projeto que usa WPF ou Windows Forms (`UseWPF` ou `UseWindowsForms`). Um novo ficheiro C# recebe o espaço de nomes raiz do projeto, seguido dos nomes das pastas.

Uma nova pasta aparece logo no painel, e escreve o nome na respetiva linha, como quando [muda o nome](#rename) de algo.

### Largar, copiar e mover ficheiros {#drop-and-paste}

Pode trazer ficheiros para um projeto com o rato ou com a área de transferência:

- **A partir do Explorador ou do Finder:** largue ficheiros ou pastas num projeto, numa pasta ou num ficheiro do painel **Projetos**, ou copie-os lá e cole-os no painel. O OpenDevelop copia-os para o projeto.
- **Dentro do painel:** arraste um ficheiro para outra pasta para o mover. Mantenha Ctrl premida para o copiar. Um ficheiro que arrasta para outro projeto é copiado.
- **Com o teclado:** Ctrl+X, Ctrl+C e Ctrl+V funcionam no painel.

Quando larga um ficheiro noutro ficheiro do projeto, o OpenDevelop pergunta para onde vai. **Por baixo desse ficheiro** faz com que pertença a esse ficheiro, tal como `Form1.Designer.cs` pertence a `Form1.cs`. **Na pasta dele** coloca-o ao lado do ficheiro.

Um ficheiro com o mesmo nome só é substituído depois de uma pergunta. Quando move, muda o nome, copia, exclui, inclui ou apaga um formulário ou uma janela, os respetivos ficheiros de designer e de recursos acompanham-no.

O painel também mostra todos os ficheiros de um projeto, como páginas Razor, folhas de estilo e imagens.

Esta secção baseia-se no código-fonte e nas notas de versão. Não a experimentei.

O painel acompanha os ficheiros que outro programa cria ou apaga numa pasta do projeto. Também pode clicar com o botão direito no painel e escolher **Atualizar** para voltar a carregar a árvore a partir do disco.

### Definir como um ficheiro é compilado {#file-properties}

Selecione um ficheiro no painel **Projetos**. O painel **Propriedades** tem estas definições do ficheiro:

- **Ação de compilação** indica o que a compilação faz com o ficheiro, por exemplo `Compile`, `Content`, `Resource` ou `None`. A lista contém as ações do projeto.
- **Copiar para a pasta de saída** indica se o ficheiro é copiado para junto do programa.
- **Ferramenta personalizada** e **Espaço de nomes da ferramenta personalizada** indicam a ferramenta que gera código a partir do ficheiro, como nos [modelos de texto](text-templates.md).

Uma alteração é escrita de imediato no ficheiro de projeto. Isto não se aplica a projetos C++. Ainda não o experimentei.

## Ver os tipos e os membros de um ficheiro {#types-in-a-file}

Pode expandir um ficheiro C# de um projeto no painel **Projetos**. Por baixo dele estão os seus tipos e, por baixo de um tipo, os seus membros.

- Faça duplo clique num tipo ou num membro para abrir o ficheiro nessa linha. Um único clique apenas o seleciona.
- Faça duplo clique no próprio ficheiro para o abrir, como antes.
- Enter também abre o ficheiro selecionado. Ainda não experimentei esta tecla.

A lista acompanha o editor: quando altera o código, fica atualizada um momento depois de parar de escrever. Não precisa de guardar o ficheiro.

O código que `#if` exclui na configuração atual do projeto não está na lista. Um ficheiro só com instruções de nível superior não tem tipos para mostrar. Os ficheiros que pertencem a outro, como `Form1.Designer.cs`, ficam por baixo do ficheiro principal, acima dos tipos.

Experimentei isto com classes, registos (record), enumerações e interfaces numa versão de teste da 6.0.0 em macOS com Apple silicon, através da automatização do IDE. Os programadores do OpenDevelop experimentaram-no em Windows. Para uma assemblagem compilada, consulte [Procurar um tipo ou um membro](assemblies.md#find-a-type).

## Apagar ficheiros {#delete}

Clique com o botão direito num ficheiro ou numa pasta do painel **Projetos** e escolha **Eliminar**. Da primeira vez, o OpenDevelop também pergunta para onde vão os ficheiros apagados: **Mover para a Reciclagem** ou **Eliminar permanentemente**. **Cancelar** não apaga nada, e a pergunta volta a aparecer da próxima vez. Em macOS e Linux, a reciclagem é o Lixo.

O OpenDevelop guarda a sua resposta. Para a alterar, utilize **Utilizar a reciclagem ao eliminar ficheiros** em **Ferramentas > Opções > Geral > Carregar/Guardar**. Se a reciclagem não aceitar um ficheiro, este fica onde está.

Na Vista de pasta, **Renomear** e **Eliminar** funcionam para ficheiros. O menu de uma pasta não os tem.

A tecla Delete faz o mesmo ao que selecionou, também com vários ficheiros de uma vez. Num Mac, é a tecla com a indicação “delete”. Uma pasta permanece no painel quando o seu último ficheiro é apagado.

**Mostrar todos os ficheiros**, na barra de ferramentas do painel, mostra também os ficheiros que não pertencem ao projeto. Para adicionar um, clique nele com o botão direito e escolha **Incluir no projeto**. Experimentei o botão, e o comando da tecla Delete com o último ficheiro de uma pasta, numa versão de teste da 6.0.0 em macOS através da automatização do IDE. Não experimentei a própria tecla, vários ficheiros nem **Incluir no projeto**.

Experimentei **Eliminar** no menu em macOS com Apple silicon, não em Windows nem em Linux.

## Remover um ficheiro em falta {#missing-files}

Um projeto pode indicar um ficheiro que já não está no disco. Para o retirar do projeto, clique nele com o botão direito no painel **Projetos** e escolha **Remover** ou **Remover do projeto**. Experimentei **Remover** em macOS.

## Referências e pacotes {#references-and-packages}

**Projeto > Adicionar referência** adiciona outro projeto ou uma assemblagem ao projeto selecionado. **Projeto > Gerir pacotes** instala pacotes NuGet; consulte [Compilação](building.md#packages).

## O projeto de arranque {#the-startup-project}

A execução e a depuração iniciam o **projeto de arranque**. Para o mudar, clique com o botão direito num projeto e escolha **Definir como projeto de arranque**. Quando uma solução tem mais do que um programa, clique com o botão direito na solução e escolha **Configurar projetos de arranque**.

F5 (depurar) e Ctrl+F5 (executar sem o depurador) iniciam sempre o projeto de arranque, seja o que for que esteja selecionado no painel **Projetos**.

Em Windows, Ctrl+F5 mantém aberta a janela de um programa de consola até premir uma tecla. Não experimentei isto. No macOS e no Linux, o programa é executado no painel **Terminal**, a não ser que desative **Executar programas de consola na janela Terminal, que recebe a entrada deles** em **Ferramentas > Opções > Depuração**.

F5 depura todos os projetos definidos como **Iniciar**, e não só o primeiro. **Parar** termina-os a todos, e **Reiniciar** compila-os e volta a iniciá-los a todos. Consulte [Depurar vários programas](debugging.md#debug-several-programs). Só são depuradas uma página Web e uma aplicação Android em cada execução; as outras páginas abrem-se no seu browser habitual, e outra aplicação Android é executada sem o depurador. A saída Depurar indica a página que não é depurada.

Experimentei F5 e **Parar** com dois projetos de consola em macOS com Apple silicon, e F5 e Ctrl+F5 com um ficheiro ou a solução selecionados em Windows, com versões de teste da 6.0.0. Não experimentei **Reiniciar**, páginas Web nem aplicações Android.

Os comandos **Executar projeto** e **Executar projeto sem depurador**, no mesmo menu, iniciam um projeto, qualquer que seja o projeto de arranque.

## Dockerfile e Containerfile {#dockerfile-and-containerfile}

Um ficheiro com o nome `Dockerfile` ou `Containerfile` é um dos ficheiros de um projeto. Outros ficheiros sem extensão, como `README` e `Makefile`, não são.

Um `Dockerfile` que escrevi na pasta de um projeto de consola, fora do IDE, apareceu por si só.

## Projetos partilhados {#shared-projects}

Um projeto partilhado (`.shproj`) contém ficheiros de código-fonte que outros projetos compilam como seus. Não tem uma saída própria. O OpenDevelop carrega-o: aparece no painel **Projetos** com os seus ficheiros, e um projeto que importa o respetivo ficheiro `.projitems` compila-os. Experimentei isto com um projeto de consola em macOS; os ficheiros foram escritos à mão e não criados no IDE.

## Editar o ficheiro de projeto {#edit-the-project-file}

Clique com o botão direito num projeto e escolha **Editar ficheiro de projeto** para alterar o respetivo `.csproj` no editor. **Projeto > Opções do projeto** apresenta as definições do projeto numa janela; consulte [Opções de um projeto](building.md#project-options). Escolha **Propriedades** para ver as propriedades do item selecionado.

Quando altera um ficheiro que um projeto importa, como `Directory.Build.props`, `Directory.Build.targets` ou `Directory.Packages.props`, a alteração produz efeito sem reiniciar, a partir da versão 6.0.1. Isto funciona também para um novo ficheiro com um destes nomes e para uma alteração feita pelo Git ou por outro editor. O OpenDevelop verifica estes ficheiros quando regressa à respetiva janela, quando guarda um deles e após um comando Git no IDE. Para alterações externas, **Detetar alterações externas a ficheiros** em **Ferramentas > Opções > Geral > Carregar/Guardar** tem de estar ativado, como está por predefinição.

## Encontrar os ficheiros no disco {#find-the-files-on-disk}

Clique com o botão direito num projeto ou ficheiro para obter estes comandos:

- **Abrir pasta no Explorador** mostra a pasta no seu gestor de ficheiros. A partir da 6.0.1, no macOS chama-se **Abrir pasta no Finder** e no Linux **Abrir pasta no gestor de ficheiros**.
- **Abrir pasta de saída** mostra onde a compilação escreve o programa.
- **Abrir no Terminal** inicia um terminal nessa pasta.

Os dois primeiros comandos utilizam o gestor de ficheiros do seu sistema. Não os experimentei em macOS nem em Linux.

## Mudar o nome {#rename}

Clique com o botão direito num ficheiro, numa pasta, num projeto ou numa pasta de solução do painel **Projetos** e escolha **Renomear**. F2 faz o mesmo ao item selecionado, e também pode mudar o nome da solução. Nesse caso, o respetivo ficheiro de definições recebe igualmente o novo nome.

O novo nome escreve-se na linha da árvore:

- O nome atual está selecionado; num ficheiro, só a parte antes do primeiro ponto.
- Enter aceita o novo nome, tal como um clique noutro sítio. Escape mantém o antigo.
- Um nome que não é possível fica assinalado enquanto escreve, com o motivo por baixo. Nesse caso, Enter não faz nada. Se sair da linha, mantém-se o nome antigo e a barra de estado indica porquê.

Ainda não experimentei escrever aí.

Um ficheiro aberto no editor continua aberto com o novo nome, com as alterações que não guardou. Um novo nome que outro ficheiro já tem não altera nada.

Só o ficheiro recebe o novo nome. Para mudar o nome de uma classe em todos os ficheiros que a utilizam, consulte [o editor](editor.md#rename).

Com versões de teste da 6.0.0, mudei o nome de uma solução, de um ficheiro, de um ficheiro aberto com alterações por guardar e de uma pasta em macOS com Apple silicon, através da automatização do IDE. Não experimentei Linux.
