# Erros e tarefas

Dois painéis listam os problemas e o trabalho em aberto no seu código: **Lista de Erros** para o que o compilador encontrou e **Lista de Tarefas** para comentários como `TODO`. Para a compilação em si, consulte [Compilação](building.md).

Esses passos foram testados no macOS no OpenDevelop 5.9.8 com o exemplo TipCalculator de [Seu primeiro programa OpenAvalon](../ui-framework/first-program.md). Onde o texto diz 6.0, testei novamente em uma versão de teste da 6.0.0.

## Lista de Erros {#error-list}

![O painel Lista de Erros com os três botões](../../manual/images/error-list-pad.png)

O painel tem três botões no topo. Cada um mostra quantas entradas há: **Erros**, **Avisos** e **Mensagens**. A tabela abaixo deles tem as colunas `!` (o tipo de entrada), **Linha**, **Descrição**, **Arquivo** e **Caminho**.

Duas listas suspensas filtram a lista:

| Lista suspensa | Opções |
|---|---|
| **Escopo** | Solução inteira, Documentos abertos, Projeto atual, Documento atual |
| **Origem** | Build + análise em tempo real, Somente build, Somente análise em tempo real |

As entradas de build vêm da última compilação. As entradas de análise em tempo real vêm do serviço de linguagem enquanto você digita. Um erro que ambos relatam é listado uma vez. Na 6.0, verifiquei o filtro por meio da automação do IDE com um erro de compilação, não escolhendo nas listas suspensas.

Coloquei uma linha errada em `Tip.cs`:

```csharp
int broken = "text";
```

O editor a sublinha em vermelho enquanto você digita. Depois de uma compilação, o painel mostrou na 6.0 "1 Errors, 0 Warnings, 0 Messages" e uma linha: "Cannot implicitly convert type 'string' to 'int' (CS0029)", com a linha e a coluna. Na 5.9.8, o mesmo erro era listado duas vezes, porque o `dotnet build` imprime cada diagnóstico novamente no resumo final e o IDE lia as duas linhas; a 6.0 o lista uma vez. A primeira tentativa usou um projeto que tem como destino o Windows no macOS; ali a compilação parou cedo com um aviso NETSDK1100, e adicionei `<EnableWindowsTargeting>true</EnableWindowsTargeting>` ao projeto para chegar ao compilador.

Abra o painel com **Exibir > Lista de Erros**. Clicar duas vezes em uma entrada vai até o código, como em [Compilação](building.md#errors-and-output). Na 6.0, um clique duplo no erro acima abriu `Tip.cs` com o cursor na linha 7, coluna 18; o primeiro clique apenas selecionou a linha. Na Lista de Tarefas também funcionou, como mostrado abaixo.

## Lista de Tarefas {#task-list}

![O painel Lista de Tarefas com um TODO e um HACK](../../manual/images/task-list.png)

O painel **Lista de Tarefas** coleta comentários que começam com uma tag. Coloquei estas duas linhas em `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

O painel listou as duas com a linha (7 e 8), o texto e o arquivo. As colunas são `!`, **Linha**, **Descrição**, **Arquivo** e **Caminho**. Um clique duplo na linha `TODO` colocou o cursor na linha 7, coluna 5, no editor.

### Tags {#tags}

Há um botão para cada tag no topo do painel: `TODO`, `HACK`, `FIXME`, `UNDONE` e `NOTE`. Um botão pressionado mostra os comentários dessa tag. Com `TODO` desativado, a lista manteve apenas a entrada `HACK`. **Ferramentas > Opções** tem uma página **Lista de Tarefas** para as próprias tags; consulte [Opções](options.md). Essa página lista as cinco tags na **Lista de Sinais**, com a caixa **Nome** e os botões **Adicionar**, **Mudar** e **Remover**. Para adicionar uma tag própria, digite-a na caixa e pressione **Adicionar**. Na 6.0, adicionei `MYTAG`, e um comentário `// MYTAG: three` apareceu no painel. Adicionei-a por meio da automação do IDE e não reiniciei o IDE para ver se ela permanece.

### Quais comentários são encontrados {#which-comments-are-found}

Na 6.0, testei estes comentários em um arquivo C#, em um arquivo com a terminação `.vb`, em um arquivo com a terminação `.txt` e em um arquivo XAML. O painel estava definido para o arquivo atual:

| Comentário | Listado |
|---|---|
| `// TODO: text` e `//TODO no space` | Sim |
| `int a; // TODO: text` depois do código | Sim |
| `//   TODO: text` com vários espaços | Sim |
| `// TODO` sem texto | Sim, com o texto `TODO` |
| `var u = "http://x"; // TODO: y` | Sim |
| `// todo: text` em minúsculas | Não |
| `/* TODO: text */` | Não |
| `/// <summary>TODO: text</summary>` | Não |
| `// not a TODO: text`, com a tag no meio | Não |
| `"TODO: text"` em uma string | Não |
| `<!-- TODO: text -->` em XAML | Não |
| `' TODO: text` e `REM TODO: text` no Visual Basic | Sim |
| `' HACK: text` no Visual Basic | Sim |
| `// TODO: text` em um arquivo `.txt` | Sim |

Portanto, a tag precisa iniciar o comentário, em letras maiúsculas. Na 5.9.8, os comentários do Visual Basic não eram encontrados e uma linha com `//` em uma string antes do comentário não era listada; ambos funcionam na 6.0. Uma tabulação antes da tag não foi testada novamente.

### A lista não acompanha todas as edições {#the-list-does-not-follow-every-edit}

Quando digitei `// TODO: live` e um Enter final em um arquivo, a entrada apareceu de imediato. Quando depois desfiz a digitação, a entrada permaneceu na lista, e o texto dela estava errado: ele mostrava `TODO: liveusing System.ComponentModel;`, que junta o comentário antigo com a linha que o seguia. Ela sumiu quando os arquivos foram examinados novamente, o que fiz com um comando de teste. Na 5.9.8, um arquivo era examinado novamente quando você o abria, pressionava Enter nele e em alguns outros casos; não verifiquei quais outros casos ainda contam na 6.0. Salvar o arquivo não foi testado desta vez. Se uma entrada estiver desatualizada, abra o arquivo novamente. Na 5.9.8, pressionar Enter no arquivo também funcionava.

### Escopo {#scope}

A caixa à esquerda dos botões diz onde o painel procura. Ela mostrava **Solução**. O painel conhece estes escopos: solução, projeto, todos os arquivos abertos, o arquivo atual, o namespace e a classe atual. Definir o escopo como o arquivo atual manteve as duas entradas, pois ambos os comentários estão no arquivo que estava aberto. Defini-o por um comando de teste. Abrir a lista com um clique e escolher uma entrada não alterou o escopo no meu teste, portanto não sei dizer como ela se comporta com o mouse.
