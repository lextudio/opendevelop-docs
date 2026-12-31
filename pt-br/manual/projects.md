# Projetos e soluções

Uma **solução** agrupa os projetos que pertencem ao mesmo conjunto, e um **projeto** compila um programa ou uma biblioteca. O painel **Projetos**
mostra os dois como uma árvore: a solução, seus projetos e os arquivos e dependências de cada projeto. Se o painel não estiver
visível, abra-o pelo menu **Exibir**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Abrir um projeto que você já tem](walkthroughs/open-existing-project.md), [Trabalhar com vários projetos](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Abrir uma solução {#open-a-solution}

Escolha **Arquivo > Abrir > Projeto/Solução** (Ctrl+Shift+O) e selecione um arquivo de solução (`.sln` ou `.slnx`) ou um arquivo de projeto.
Um arquivo de projeto é aberto em uma solução própria. Para criar uma nova, consulte [Seu primeiro projeto](first-project.md).

### Quando o OpenDevelop já está aberto {#choose-a-window}

A partir da versão 6.0.1: se você iniciar o OpenDevelop novamente com arquivos para abrir, por exemplo por um gerenciador de arquivos ou pela linha de comando, ele pergunta **Em qual janela deseja abrir** esses arquivos. Escolha uma das janelas abertas ou **Nova janela** e clique em **OK**. **Cancelar** não abre nada. Uma solução, um projeto ou uma pasta sempre abre em uma janela própria.

## Os projetos precisam ser no estilo SDK {#sdk-style}

O OpenDevelop dá suporte somente a projetos no estilo SDK. O arquivo de um projeto assim cita um SDK, normalmente na primeira linha:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Um arquivo de projeto antigo tem um `ToolsVersion`, importa ele mesmo arquivos como `Microsoft.CSharp.targets` e lista cada arquivo de código-fonte. Muitas vezes há um
`packages.config` ao lado dele. Um projeto assim não tem suporte, mesmo quando parte dele parece funcionar. Converta-o primeiro:

- **Com uma ferramenta:** no Visual Studio para Windows, peça ao agente de modernização do GitHub Copilot que converta seus projetos para o estilo SDK. Ele também passa
  `packages.config` para referências de pacote. Consulte [Conversão para o estilo SDK](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) (em inglês) na documentação da Microsoft. O .NET Upgrade
  Assistant, mais antigo, foi preterido.
- **À mão:** crie um projeto novo do mesmo tipo e adicione a ele seus arquivos de código-fonte, pacotes e referências. A Microsoft descreve
  [o arquivo de projeto](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files) (em inglês).

Não testei a ferramenta.

Os projetos C++ (`.vcxproj`) são a exceção. Eles precisam de um suplemento e funcionam somente no Windows: consulte [Projetos C++](cpp-projects.md).

## Abrir uma pasta {#open-a-folder}

**Arquivo > Abrir > Abrir Pasta** abre uma pasta que não precisa de solução. O painel **Projetos** mostra então uma **Exibição de Pasta** dos arquivos dela, sem `node_modules`, e o título do painel informa isso. O botão **Alternar entre soluções e exibições disponíveis** do painel alterna entre a pasta e as soluções encontradas nela.

A Exibição de Pasta acompanha os arquivos e pastas que outros programas criam, renomeiam ou excluem, então você não precisa de
**Atualizar**. Verifiquei isso no macOS com Apple silicon, não no Windows nem no
Linux.

## Aplicativos C# baseados em arquivo {#file-based-apps}

Um único arquivo `.cs` com diretivas `#:`, que o `dotnet run` executa sem um projeto, funciona no IDE. Abra
a pasta dele e depois o arquivo: o editor o analisa como um programa desse tipo. **Compilar > Compilar Aplicativo Baseado em Arquivo** o compila, e
**Compilar > Converter Aplicativo Baseado em Arquivo em Projeto** escreve um projeto em uma pasta ao lado do arquivo e mantém o arquivo.

O arquivo não precisa de diretiva: um arquivo `.cs` com instruções de nível superior ou um método estático `Main` também funciona, a menos que a pasta dele ou uma
pasta acima tenha um projeto C# (`.csproj` ou `.shproj`). Nesse caso, o arquivo pertence a esse projeto.

| Para fazer isto | Comando |
|---|---|
| Depurar o arquivo, com pontos de interrupção | F5, ou **Depurar Aplicativo Baseado em Arquivo** no menu de contexto do editor |
| Executá-lo no painel **Terminal** | Ctrl+F5 (Alt+F5 no macOS), ou **Executar Aplicativo Baseado em Arquivo** no menu de contexto do editor |

Os dois comandos do menu de contexto também funcionam sem uma pasta aberta ou com uma solução aberta. Com uma solução aberta, F5 inicia a solução.

Em uma pasta aberta, F5 e Ctrl+F5 iniciam o arquivo do editor ativo. Se esse arquivo não puder ser executado sozinho, eles procuram outro programa na pasta,
como o único arquivo `.cs` desse tipo no nível superior dela. Se houver vários, o OpenDevelop pede que você abra o que deve ser executado.

Para dar ao programa argumentos ou variáveis de ambiente, escolha **Depurar > Configurações de Inicialização do Aplicativo Baseado em Arquivo**. Isso abre um arquivo ao lado do programa, como
`hello.run.json` para `hello.cs`. Defina `commandLineArgs` ali. F5 e Ctrl+F5 o usam.

Testei isso com um pequeno programa em uma versão de teste da 6.0.0 no macOS com Apple silicon: o ponto de interrupção, as variáveis e a saída funcionaram. Testei os argumentos por meio da automação do IDE. Não testei o Windows nem o Linux.

## Projetos do Node {#node-projects}

O OpenDevelop também tem projetos do Node (`.nodeproj`). Em uma pasta com um `package.json`, **Alternar entre soluções e exibições disponíveis** oferece criar um.

Um projeto novo é carregado no macOS. Não verifiquei o Windows nem o Linux.

## Adicionar a um projeto {#add-to-a-project}

O menu **Projeto** e o menu de contexto do painel **Projetos** compartilham os comandos de **Adicionar**:

| Para fazer isto | Comando |
|---|---|
| Criar um projeto na solução | **Adicionar > Novo Projeto** |
| Criar um arquivo a partir de um modelo, como uma classe | **Adicionar > Novo Item** |
| Criar um arquivo ou uma pasta vazia | **Adicionar > Novo Arquivo**, **Adicionar > Nova pasta** |
| Usar um arquivo ou uma pasta que já existe | **Adicionar > Adicionar Arquivo Existente**, **Adicionar > Adicionar Pasta Existente** |

Alguns comandos aparecem somente onde fazem sentido. **Adicionar > Novo Projeto**, por exemplo, é oferecido em uma solução.

A partir da versão 6.0.1, **Adicionar > Novo Item** tem modelos de **Janela do WPF**, **Controle de Usuário do WPF**, **Página do WPF** e **Dicionário de Recursos do WPF**, além de **Formulário do Windows** e **Controle de Usuário do Windows Forms**, em C# e Visual Basic. Eles aparecem no início da lista, e somente em um projeto que usa WPF ou Windows Forms (`UseWPF` ou `UseWindowsForms`). Um novo arquivo C# recebe o namespace raiz do projeto, seguido dos nomes das pastas.

Uma pasta nova aparece no painel imediatamente, e você digita o nome dela na própria linha, como quando [renomeia](#rename) algo.

### Soltar, copiar e mover arquivos {#drop-and-paste}

Você pode trazer arquivos para um projeto com o mouse ou com a área de transferência:

- **Do Explorador de Arquivos ou do Finder:** solte arquivos ou pastas em um projeto, uma pasta ou um arquivo no painel **Projetos**, ou copie-os lá e cole-os no painel. O OpenDevelop os copia para o projeto.
- **Dentro do painel:** arraste um arquivo para outra pasta para movê-lo. Mantenha Ctrl pressionado para copiá-lo. Um arquivo que você arrasta para outro projeto é copiado.
- **Com o teclado:** Ctrl+X, Ctrl+C e Ctrl+V funcionam no painel.

Quando você solta um arquivo sobre outro arquivo do projeto, o OpenDevelop pergunta para onde ele vai. **Abaixo desse arquivo** faz com que ele pertença a esse arquivo, como `Form1.Designer.cs` pertence a `Form1.cs`. **Na pasta dele** o coloca ao lado do arquivo.

Um arquivo com o mesmo nome só é substituído depois de uma pergunta. Quando você move, renomeia, copia, exclui do projeto, inclui ou apaga um formulário ou uma janela, os arquivos de designer e de recursos vão junto.

O painel também mostra todos os arquivos de um projeto, como páginas do Razor, folhas de estilo e imagens.

Esta seção vem do código-fonte e das notas de versão. Não a testei.

O painel acompanha os arquivos que outro programa cria ou exclui em uma pasta de projeto. Você também pode clicar com o botão direito no painel e escolher **Atualizar** para carregar a árvore do disco de novo.

### Definir como um arquivo é compilado {#file-properties}

Selecione um arquivo no painel **Projetos**. O painel **Propriedades** tem estas configurações do arquivo:

- **Ação de compilação** diz o que a compilação faz com o arquivo, como `Compile`, `Content`, `Resource` ou `None`. A lista contém as ações do projeto.
- **Copiar para o diretório de saída** diz se o arquivo é copiado para junto do programa.
- **Ferramenta Personalizada** e **Namespace da ferramenta personalizada** indicam a ferramenta que gera código a partir do arquivo, como nos [modelos de texto](text-templates.md).

Uma alteração é gravada imediatamente no arquivo de projeto. Isso não se aplica a projetos C++. Ainda não testei isso.

## Ver os tipos e membros de um arquivo {#types-in-a-file}

Você pode expandir um arquivo C# de um projeto no painel **Projetos**. Abaixo dele estão seus tipos e, abaixo de um tipo, os membros dele.

- Clique duas vezes em um tipo ou membro para abrir o arquivo nessa linha. Um clique apenas o seleciona.
- Clique duas vezes no próprio arquivo para abri-lo, como antes.
- Enter também abre o arquivo selecionado. Ainda não testei esta tecla.

A lista acompanha o editor: quando você altera o código, ela é atualizada um momento depois que você para de digitar. Não é preciso salvar o arquivo.

O código que `#if` deixa de fora na configuração atual do projeto não está na lista. Um arquivo que tem somente instruções de nível superior não tem tipos para mostrar. Arquivos que pertencem ao mesmo conjunto, como `Form1.Designer.cs`,
ficam abaixo do arquivo principal, acima dos tipos.

Testei isso com classes, registros, enumerações e interfaces em uma versão de teste da 6.0.0 no macOS com Apple silicon, por meio da automação do IDE. Os desenvolvedores do OpenDevelop
o testaram no Windows. Para um assembly compilado, consulte [Localizar um tipo ou membro](assemblies.md#find-a-type).

## Excluir arquivos {#delete}

Clique com o botão direito em um arquivo ou uma pasta no painel **Projetos** e escolha **Excluir**. Na primeira vez, o OpenDevelop também pergunta
para onde vão os arquivos excluídos: **Mover para a Lixeira** ou **Excluir permanentemente**. **Cancelar** não exclui nada, e a pergunta aparece de novo na próxima vez. No macOS e no Linux, é usada a lixeira do sistema.

O OpenDevelop guarda sua resposta. Para alterá-la, use **Usar Lixeira ao excluir arquivos** em **Ferramentas > Opções > Geral > Carregar/Salvar**.
Se a lixeira não aceitar um arquivo, ele fica onde está.

Na Exibição de Pasta, **Renomear** e **Excluir** funcionam para arquivos. O menu de uma pasta
não os tem.

A tecla Delete faz o mesmo com o que você selecionou, também com vários arquivos ao mesmo tempo. Em um Mac, é a tecla identificada como "delete". Uma pasta permanece
no painel quando o último arquivo dela é excluído.

**Mostrar Todos os Arquivos**, na barra de ferramentas do painel, mostra também os arquivos que não pertencem ao projeto. Para adicionar um, clique nele com o botão direito e escolha **Incluir no Projeto**.
Testei o botão, e o comando da tecla Delete com o último arquivo de uma pasta, em uma versão de teste da 6.0.0 no macOS por meio da automação do IDE. Não testei
a própria tecla, vários arquivos nem **Incluir no Projeto**.

Testei **Excluir** no menu no macOS com Apple silicon, não no Windows nem no Linux.

## Remover um arquivo que está faltando {#missing-files}

Um projeto pode citar um arquivo que não está mais no disco. Para tirá-lo do projeto, clique nele com o botão direito no painel **Projetos** e escolha **Remover** ou
**Remover do Projeto**. Testei **Remover** no macOS.

## Referências e pacotes {#references-and-packages}

**Projeto > Adicionar Referência** adiciona outro projeto ou um assembly ao projeto selecionado. **Projeto > Gerenciar Pacotes**
instala pacotes NuGet; consulte [Compilar](building.md#packages).

## O projeto de inicialização {#the-startup-project}

Executar e depurar iniciam o **projeto de inicialização**. Para alterá-lo, clique com o botão direito em um projeto e escolha **Definir como projeto de inicialização**. Quando
uma solução tiver mais de um programa, clique com o botão direito na solução e escolha **Configurar Projetos de Inicialização**.

F5 (depurar) e Ctrl+F5 (executar sem o depurador) sempre iniciam o projeto de inicialização, seja o que for que esteja selecionado no painel **Projetos**.

No Windows, Ctrl+F5 mantém a janela de um programa de console aberta até você pressionar uma tecla. Não testei isso. No macOS e no Linux, o programa é executado no painel **Terminal**, a menos que você desative **Executar programas de console na janela Terminal, que recebe a entrada deles** em **Ferramentas > Opções > Depuração**.

F5 depura todos os projetos definidos como **Iniciar**, não somente o primeiro. **Parar** encerra todos eles, e
**Reiniciar** compila e inicia todos de novo. Consulte [Depurar vários programas](debugging.md#debug-several-programs). Em uma execução, são depurados somente uma página
da Web e um aplicativo para Android; as outras páginas são abertas no seu navegador normal, e outro aplicativo para Android é executado
sem o depurador. A saída Depurar cita a página que não é depurada.

Testei F5 e **Parar** com dois projetos de console no macOS com Apple silicon, e F5 e Ctrl+F5 com um arquivo ou a solução selecionada no Windows, com versões de teste da 6.0.0. Não testei **Reiniciar**, páginas da Web nem
aplicativos para Android.

Os comandos **Executar Projeto** e **Executar Projeto sem Depurador**, no mesmo menu, iniciam um único projeto, seja qual for o projeto de
inicialização.

## Dockerfile e Containerfile {#dockerfile-and-containerfile}

Um arquivo chamado `Dockerfile` ou `Containerfile` é um dos arquivos de um projeto. Outros arquivos sem
extensão, como `README` e `Makefile`, não são.

Um `Dockerfile` que gravei na pasta de um projeto de console fora do IDE apareceu sozinho.

## Projetos compartilhados {#shared-projects}

Um projeto compartilhado (`.shproj`) contém arquivos de código-fonte que outros projetos compilam como seus. Ele não tem saída própria.
O OpenDevelop o carrega: ele aparece no painel **Projetos** com seus arquivos, e um projeto que importa o
arquivo `.projitems` dele os compila. Testei isso com um projeto de console no macOS; os arquivos foram escritos à mão, não criados
no IDE.

## Editar o arquivo de projeto {#edit-the-project-file}

Clique com o botão direito em um projeto e escolha **Editar Arquivo de Projeto** para alterar o `.csproj` dele no editor. **Projeto > Opções do Projeto**
tem as configurações do projeto em uma janela; consulte [Opções de um projeto](building.md#project-options). Escolha **Propriedades** para ver as propriedades do item selecionado.

Quando você altera um arquivo que um projeto importa, como `Directory.Build.props`, `Directory.Build.targets` ou `Directory.Packages.props`, a alteração passa a valer sem reiniciar, a partir da versão 6.0.1. Isso também funciona para um novo arquivo com um desses nomes e para uma alteração feita pelo Git ou por outro editor. O OpenDevelop verifica esses arquivos quando você volta à janela dele, quando você salva um deles e após um comando Git no IDE. Para alterações externas, **Detectar mudanças externas nos arquivos** em **Ferramentas > Opções > Geral > Carregar/Salvar** precisa estar ativado, como está por padrão.

## Encontrar os arquivos no disco {#find-the-files-on-disk}

Clique com o botão direito em um projeto ou arquivo para ver estes comandos:

- **Abrir pasta no Explorador de Arquivos** mostra a pasta no seu gerenciador de arquivos. A partir da 6.0.1, no macOS o nome é **Abrir pasta no Finder**, e no Linux **Abrir pasta no gerenciador de arquivos**.
- **Abrir Pasta de Saída** mostra onde a compilação grava o programa.
- **Abrir no Terminal** inicia um terminal nessa pasta.

Os dois primeiros comandos usam o gerenciador de arquivos do seu sistema.
Não os testei no macOS nem no Linux.

## Renomear {#rename}

Clique com o botão direito em um arquivo, uma pasta, um projeto ou uma pasta de solução no painel **Projetos** e escolha **Renomear**. F2 faz o mesmo com o
item selecionado, e você também pode renomear a solução. O arquivo de configurações dela recebe então o novo nome também.

Você digita o novo nome na linha da árvore:

- O nome atual fica selecionado; em um arquivo, somente a parte antes do primeiro ponto.
- Enter aceita o novo nome, assim como um clique em outro lugar. Escape mantém o antigo.
- Um nome que não é possível é marcado enquanto você digita, com o motivo abaixo dele. Nesse caso, Enter não faz nada. Se você sair da linha, o nome antigo permanece, e a barra de status diz por quê.

Ainda não testei digitar ali.

Um arquivo que está aberto no editor continua aberto com o novo nome, com as alterações que você não salvou. Um novo nome que outro arquivo já tem não altera nada.

Somente o arquivo recebe o novo nome. Para renomear uma classe em todos os arquivos que a usam, consulte [o editor](editor.md#rename).

Com versões de teste da 6.0.0, renomeei uma solução, um arquivo, um arquivo aberto com alterações não salvas e uma pasta no macOS com Apple silicon, por meio da automação do IDE. Não testei o Linux.
