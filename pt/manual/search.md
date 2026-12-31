# Procurar

**Procurar > Localizar** (Ctrl+Shift+F) abre a janela **Localizar nos ficheiros**. Pesquisa texto nos ficheiros da sua solução e mostra as ocorrências no painel **Resultados da pesquisa**. Para mudar o nome de um símbolo, consulte [Editar código](editor.md).

Estes passos foram experimentados em macOS com o exemplo TipCalculator de [O seu primeiro programa OpenAvalon](../ui-framework/first-program.md). A janela e as opções foram experimentadas novamente numa versão de teste da 6.0.0, conforme indicado abaixo; testes anteriores foram feitos na 5.9.8.

## A janela Localizar nos ficheiros {#the-find-in-files-window}

![A janela Localizar nos ficheiros](../../manual/images/find-in-files.png)

| Campo | O que faz |
|---|---|
| **Localizar** | O texto a procurar. A lista memoriza pesquisas anteriores. |
| **Procurar em** | Onde procurar: **documento atual**, **seleção atual**, **todos os documentos abertos**, **todo o projeto** ou **toda a solução**. |
| **Tipos de ficheiro** | Um padrão de nomes de ficheiro, `*.*` no início. |
| **Correspondência de maiúsculas/minúsculas** | Distingue `Percent` de `percent`. Sem ela, ambos correspondem. |
| **Palavra inteira** | Localiza o texto apenas como palavra inteira. |
| **Utilizar expressões regulares** | Lê o texto como uma expressão regular. |

**Localizar tudo** executa a pesquisa e apresenta todas as ocorrências. **Localizar seguinte** só está disponível depois de escrever texto. Na 6.0 escrevi `Percent` e premi **Localizar seguinte** três vezes. De cada vez o editor selecionou a ocorrência seguinte, sem Correspondência de maiúsculas/minúsculas: `percent` na linha 8, `Percent` na linha 18 e `percent` na linha 20 de `Tip.cs`. A janela permaneceu aberta entretanto. Enviei F3 uma vez a partir de uma ferramenta de teste depois de fechar a janela; a seleção não se moveu, mas a ferramenta pode não enviar a tecla como um teclado o faz, pelo que F3 e **Procurar > Localizar seguinte** não estão confirmados.

Os nomes em **Procurar em** vêm do código-fonte do OpenDevelop; a janela mostrou cinco entradas e a pesquisa em toda a solução foi experimentada. As opções foram experimentadas com um comando de teste que executa a mesma pesquisa nos ficheiros abertos, com uma cópia do exemplo que tinha um ficheiro `Words.cs` cuja primeira linha é `// Percent percent PERCENT PercentX xPercent`:

- Sem **Correspondência de maiúsculas/minúsculas**, uma pesquisa por `Percent` encontrou todas as grafias, incluindo `PercentX` e `xPercent`. Com ela, apenas a grafia exata.
- **Palavra inteira** deixou de fora `PercentX` e `xPercent`. Com **Correspondência de maiúsculas/minúsculas** também ativada, apenas foi encontrada a palavra inteira exata.
- Com **Utilizar expressões regulares**, `a.b` encontrou `a.b`, `a1b` e `a+b`. Sem ela, apenas `a.b`. Um padrão com um parêntese em falta, `(`, deu o erro "Invalid pattern '(' at offset 1. Not enough )'s." e nenhum resultado.
- **Tipos de ficheiro**: na 5.9.8, este campo não teve efeito no teste. Na 6.0, o mesmo comando de teste, executado para toda a solução e para os ficheiros abertos, encontrou ocorrências em ficheiros `.cs` e `.xaml` com `*.*` e com `*.cs;*.xaml`, apenas em ficheiros `.cs` com `*.cs`, apenas em ficheiros `.xaml` com `*.xaml`, e nada com `*.txt`. Depois coloquei os mesmos padrões no campo **Tipos de ficheiro** da própria janela e premi **Localizar tudo**. O painel Resultados da pesquisa mostrou 6 ocorrências para `*.cs`, 2 para `*.xaml`, 8 para `*.cs;*.xaml` e nenhuma para `*.txt`.


## O painel Resultados da pesquisa {#the-search-results-pad}

Prima **Localizar tudo** e o painel **Resultados da pesquisa** abre-se na parte inferior da janela.

![O painel Resultados da pesquisa com as ocorrências de Percent](../../manual/images/search-results.png)

A linha superior diz o que foi procurado e quantas ocorrências há em quantos ficheiros, por exemplo "Occurrences of 'Percent' (8 occurrences in 2 files)". Cada ocorrência é uma linha com a respetiva linha e coluna entre parênteses retos, o texto da linha com a ocorrência a negrito e o ficheiro. Sem **Correspondência de maiúsculas/minúsculas**, a pesquisa por `Percent` também encontrou `percent`.

O item **Ferramentas** do menu Janela apresenta o painel Resultados da pesquisa (não experimentado nesta versão). Os dois botões com uma seta no fim da barra de ferramentas do painel expandem e fecham todos os grupos. Os dois botões com um ícone de pesquisa no início não foram experimentados.

## Substituir {#replace}

**Procurar > Substituir** (Ctrl+H) é a mesma janela para alterar texto. Experimentei a substituição com um comando de teste, que faz o mesmo trabalho no texto aberto no editor e não guarda o ficheiro:

- Uma expressão regular com um grupo, `foo\((\d+)\)` substituída por `bar[$1]`, alterou `foo(1)` para `bar[1]` e `foo(22)` para `bar[22]`.
- Com **Correspondência de maiúsculas/minúsculas** e **Palavra inteira**, substituir `Percent` por `Q` alterou apenas o único `Percent` isolado, não `percent`, `PERCENT`, `PercentX` nem `xPercent`.

A própria janela, com os botões **Substituir** e **Substituir tudo**, não foi aberta para esta página.
