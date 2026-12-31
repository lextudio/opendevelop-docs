# Pesquisar

**Pesquisar > Localizar...** (Ctrl+Shift+F) abre a janela **Localizar em Arquivos**. Ela pesquisa texto nos arquivos da sua solução e mostra as correspondências no painel **Resultados da Pesquisa**. Para renomear um símbolo, consulte [Editar código](editor.md).

Esses passos foram testados no macOS com o exemplo TipCalculator de [Seu primeiro programa OpenAvalon](../ui-framework/first-program.md). A janela e as opções foram testadas novamente em uma versão de teste da 6.0.0, como indicado abaixo; os testes anteriores foram feitos na 5.9.8.

## A janela Localizar em Arquivos {#the-find-in-files-window}

![A janela Localizar em Arquivos](../../manual/images/find-in-files.png)

| Campo | O que faz |
|---|---|
| **Localizar** | O texto a procurar. A lista lembra pesquisas anteriores. |
| **Examinar em** | Onde procurar: **documento atual**, **seleção atual**, **todos os documentos abertos**, **o projeto todo** ou **Solução inteira**. |
| **Tipos de arquivo** | Um padrão de nome de arquivo, `*.*` no início. |
| **Diferenciar maiúsculas de minúsculas** | Distingue `Percent` de `percent`. Sem ela, os dois correspondem. |
| **Palavra inteira** | Localiza o texto somente como uma palavra inteira. |
| **Usar expressões regulares** | Lê o texto como uma expressão regular. |

**Localizar Tudo** executa a pesquisa e lista todas as correspondências. **Localizar próximo** não está disponível até que você digite um texto. Na 6.0, digitei `Percent` e pressionei **Localizar próximo** três vezes. A cada vez, o editor selecionou a próxima correspondência, sem diferenciar maiúsculas de minúsculas: `percent` na linha 8, `Percent` na linha 18 e `percent` na linha 20 de `Tip.cs`. A janela permaneceu aberta nesse intervalo. Enviei F3 uma vez de uma ferramenta de teste depois de fechar a janela; a seleção não se moveu, mas a ferramenta talvez não envie a tecla como um teclado o faz, portanto F3 e **Pesquisar > Localizar próximo** não estão confirmados.

Os nomes em **Examinar em** vêm do código-fonte do OpenDevelop; a janela mostrou cinco entradas, e a pesquisa na solução inteira foi testada. As opções foram testadas com um comando de teste que executa a mesma pesquisa nos arquivos abertos, com uma cópia do exemplo que tinha um arquivo `Words.cs` cuja primeira linha é `// Percent percent PERCENT PercentX xPercent`:

- Sem **Diferenciar maiúsculas de minúsculas**, uma pesquisa por `Percent` encontrou todas as grafias, incluindo `PercentX` e `xPercent`. Com ela, apenas a grafia exata.
- **Palavra inteira** deixou de fora `PercentX` e `xPercent`. Com **Diferenciar maiúsculas de minúsculas** também ativada, apenas a palavra inteira exata foi encontrada.
- Com **Usar expressões regulares**, `a.b` encontrou `a.b`, `a1b` e `a+b`. Sem ela, apenas `a.b`. Um padrão com um parêntese faltando, `(`, deu o erro "Invalid pattern '(' at offset 1. Not enough )'s." e nenhum resultado.
- **Tipos de arquivo**: na 5.9.8, esse campo não teve efeito no teste. Na 6.0, o mesmo comando de teste, executado para a solução inteira e para os arquivos abertos, encontrou correspondências em arquivos `.cs` e `.xaml` com `*.*` e com `*.cs;*.xaml`, somente em arquivos `.cs` com `*.cs`, somente em arquivos `.xaml` com `*.xaml`, e nada com `*.txt`. Depois coloquei os mesmos padrões no campo **Tipos de arquivo** da própria janela e pressionei **Localizar Tudo**. O painel Resultados da Pesquisa mostrou 6 correspondências para `*.cs`, 2 para `*.xaml`, 8 para `*.cs;*.xaml` e nenhuma para `*.txt`.


## O painel Resultados da Pesquisa {#the-search-results-pad}

Pressione **Localizar Tudo**, e o painel **Resultados da Pesquisa** abre na parte inferior da janela.

![O painel Resultados da Pesquisa com as correspondências de Percent](../../manual/images/search-results.png)

A linha superior diz o que foi pesquisado e quantas correspondências há em quantos arquivos, por exemplo "Occurrences of 'Percent' (8 occurrences in 2 files)". Cada correspondência é uma linha com a linha e a coluna entre colchetes, o texto da linha com a correspondência em negrito e o arquivo. Sem **Diferenciar maiúsculas de minúsculas**, a pesquisa por `Percent` também encontrou `percent`.

O item **Ferramentas** do menu Janelas lista o painel Resultados da Pesquisa (não testado nesta versão). Os dois botões com uma seta no fim da barra de ferramentas do painel expandem e recolhem todos os grupos. Os dois botões com um ícone de pesquisa no início não foram testados.

## Substituir {#replace}

**Pesquisar > Substituir...** (Ctrl+H) é a mesma janela para alterar texto. Testei a substituição com um comando de teste, que faz o mesmo trabalho no texto do editor aberto e não salva o arquivo:

- Uma expressão regular com um grupo, `foo\((\d+)\)` substituída por `bar[$1]`, mudou `foo(1)` para `bar[1]` e `foo(22)` para `bar[22]`.
- Com **Diferenciar maiúsculas de minúsculas** e **Palavra inteira**, substituir `Percent` por `Q` alterou apenas o único `Percent` isolado, não `percent`, `PERCENT`, `PercentX` nem `xPercent`.

A própria janela, com os botões **Substituir** e **Substituir Tudo**, não foi aberta para esta página.
