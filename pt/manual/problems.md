# Erros e tarefas

Dois painéis apresentam os problemas e o trabalho por fazer no seu código: **Lista de erros** para o que o compilador encontrou e **Lista de tarefas** para comentários como `TODO`. Para a própria compilação, consulte [Compilação](building.md).

Estes passos foram experimentados em macOS no OpenDevelop 5.9.8 com o exemplo TipCalculator de [O seu primeiro programa OpenAvalon](../ui-framework/first-program.md). Onde o texto diz 6.0, experimentei novamente numa versão de teste da 6.0.0.

## Lista de erros {#error-list}

![O painel Lista de erros com os seus três botões](../../manual/images/error-list-pad.png)

O painel tem três botões no topo. Cada um mostra quantas entradas existem: **Erros**, **Avisos** e **Mensagens**. A tabela abaixo tem as colunas `!` (o tipo de entrada), **Linha**, **Descrição**, **Ficheiro** e **Caminho**.

Duas listas pendentes filtram a lista:

| Lista pendente | Opções |
|---|---|
| **Âmbito** | Toda a solução, Documentos abertos, Projeto atual, Documento atual |
| **Origem** | Compilação + análise em direto, Apenas compilação, Apenas análise em direto |

As entradas de compilação vêm da última compilação. As entradas de análise em direto vêm do serviço de linguagem enquanto escreve. Um erro que ambos comuniquem é apresentado uma só vez. Na 6.0 verifiquei o filtro através da automação do IDE com um erro de compilação, não escolhendo nas listas pendentes.

Coloquei uma linha errada em `Tip.cs`:

```csharp
int broken = "text";
```

O editor sublinha-a a vermelho enquanto escreve. Após uma compilação, o painel mostrou na 6.0 "1 Erros, 0 Avisos, 0 Mensagens" e uma linha: "Cannot implicitly convert type 'string' to 'int' (CS0029)" com a respetiva linha e coluna. Na 5.9.8, o mesmo erro era apresentado duas vezes, porque o `dotnet build` imprime todos os diagnósticos novamente no resumo final e o IDE lia ambas as linhas; a 6.0 apresenta-o uma vez. A primeira tentativa utilizou um projeto com destino Windows em macOS; aí a compilação parou cedo com um aviso NETSDK1100, e acrescentei `<EnableWindowsTargeting>true</EnableWindowsTargeting>` ao projeto para chegar ao compilador.

Abra o painel com **Ver > Lista de erros**. Um duplo clique numa entrada vai para o código, como em [Compilação](building.md#errors-and-output). Na 6.0, um duplo clique no erro acima abriu `Tip.cs` com o cursor na linha 7, coluna 18; o primeiro clique apenas selecionou a linha. Na Lista de tarefas também funcionou, como se mostra abaixo.

## Lista de tarefas {#task-list}

![O painel Lista de tarefas com um TODO e um HACK](../../manual/images/task-list.png)

O painel **Lista de tarefas** recolhe os comentários que começam com uma etiqueta. Coloquei estas duas linhas em `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

O painel apresentou ambas com a respetiva linha (7 e 8), o texto e o ficheiro. As colunas são `!`, **Linha**, **Descrição**, **Ficheiro** e **Caminho**. Um duplo clique na linha `TODO` colocou o cursor na linha 7, coluna 5, no editor.

### Etiquetas {#tags}

Há um botão para cada etiqueta no topo do painel: `TODO`, `HACK`, `FIXME`, `UNDONE` e `NOTE`. Um botão premido mostra os comentários dessa etiqueta. Com `TODO` desligado, a lista manteve apenas a entrada `HACK`. **Ferramentas > Opções** tem uma página **Lista de tarefas** para as próprias etiquetas; consulte [Opções](options.md). Essa página apresenta as cinco etiquetas na sua **Lista de símbolos**, com a caixa **Nome** e os botões **Adicionar**, **Modificar** e **Remover**. Para adicionar uma etiqueta sua, escreva-a na caixa e prima **Adicionar**. Na 6.0 adicionei `MYTAG`, e um comentário `// MYTAG: three` apareceu no painel. Adicionei-a através da automação do IDE e não reiniciei o IDE para ver se se mantém.

### Que comentários são encontrados {#which-comments-are-found}

Na 6.0 experimentei estes comentários num ficheiro C#, num ficheiro com a terminação `.vb`, num ficheiro com a terminação `.txt` e num ficheiro XAML. O painel estava definido para o ficheiro atual:

| Comentário | Apresentado |
|---|---|
| `// TODO: text` e `//TODO no space` | Sim |
| `int a; // TODO: text` após código | Sim |
| `//   TODO: text` com vários espaços | Sim |
| `// TODO` sem texto | Sim, com o texto `TODO` |
| `var u = "http://x"; // TODO: y` | Sim |
| `// todo: text` em minúsculas | Não |
| `/* TODO: text */` | Não |
| `/// <summary>TODO: text</summary>` | Não |
| `// not a TODO: text`, com a etiqueta no meio | Não |
| `"TODO: text"` numa cadeia de carateres | Não |
| `<!-- TODO: text -->` em XAML | Não |
| `' TODO: text` e `REM TODO: text` em Visual Basic | Sim |
| `' HACK: text` em Visual Basic | Sim |
| `// TODO: text` num ficheiro `.txt` | Sim |

Portanto, a etiqueta tem de iniciar o comentário, em maiúsculas. Na 5.9.8, os comentários de Visual Basic não eram encontrados e uma linha com `//` numa cadeia de carateres antes do comentário não era apresentada; ambos funcionam na 6.0. Uma tabulação antes da etiqueta não foi experimentada novamente.

### A lista não acompanha todas as edições {#the-list-does-not-follow-every-edit}

Quando escrevi `// TODO: live` e um Enter final num ficheiro, a entrada apareceu de imediato. Quando depois anulei a escrita, a entrada permaneceu na lista, e o seu texto estava errado: mostrava `TODO: liveusing System.ComponentModel;`, que junta o comentário antigo à linha que se lhe seguia. Desapareceu quando os ficheiros foram analisados novamente, o que fiz com um comando de teste. Na 5.9.8, um ficheiro era analisado novamente quando o abria, premia Enter nele e em alguns outros casos; não verifiquei que outros casos ainda contam na 6.0. Guardar o ficheiro não foi experimentado desta vez. Se uma entrada estiver desatualizada, abra novamente o ficheiro. Na 5.9.8, premir Enter no ficheiro também funcionava.

### Âmbito {#scope}

A caixa à esquerda dos botões indica onde o painel procura. Mostrava **Solução**. O painel conhece estes âmbitos: solução, projeto, todos os ficheiros abertos, o ficheiro atual, o espaço de nomes e a classe atual. Definir o âmbito para o ficheiro atual manteve ambas as entradas, porque ambos os comentários estão no ficheiro que estava aberto. Defini-o através de um comando de teste. Abrir a lista com um clique e escolher uma entrada não alterou o âmbito no meu teste, pelo que não sei dizer como se comporta com o rato.
