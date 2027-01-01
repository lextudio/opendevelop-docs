# Editar código

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Ler e melhorar código](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Conclusão de código {#completion}

Em arquivos C# e Visual Basic, e em outras linguagens com suporte a linguagem, uma lista de sugestões se abre enquanto você digita. Continue digitando para filtrá-la, use as teclas de seta para se mover e pressione Tab ou Enter para inserir a entrada selecionada.

![A lista de sugestões depois de digitar plants. em um arquivo C#](../../manual/images/completion.png)

- Ctrl+Space abre a lista manualmente.
- Ctrl+Shift+Space mostra os parâmetros do método que você está chamando.

**Ferramentas > Opções > Editor de Texto > Assistente de Código** decide quando a lista se abre e quais teclas inserem uma entrada.

A lista também diz mais, como na figura:

- Ao lado de um nome você vê os parâmetros dele e, no fim da linha, o tipo ou o namespace. As letras que você digitou ficam em negrito, e um membro obsoleto aparece tachado.
- Os botões abaixo da lista mostram apenas alguns tipos de entradas, como métodos ou tipos. Aponte para um botão para ver o tipo dele.
- **Não importados** mostra ou oculta as entradas cujo namespace o seu arquivo ainda não usa. O OpenDevelop lembra essa escolha.
- Uma tecla como `.` ou `(` insere a entrada apenas onde a linguagem permite. Onde você digita um novo nome, como o parâmetro de um lambda, somente Tab e Enter inserem uma.
- Em linguagens com um servidor de linguagem, Tab pode substituir a palavra inteira no cursor, se o servidor oferecer suporte.

O quanto você vê depende da linguagem. A figura é do Windows. Ainda não testei os botões e as teclas.

## Dicas enquanto você lê {#hints-while-you-read}

O editor mostra mais do que a linguagem sabe. Isso funciona em C# e em qualquer linguagem cujo servidor de linguagem ofereça esse recurso.

![Código C# com dicas embutidas, um símbolo realçado e marcadores de dobra na margem](../../manual/images/editor-language.png)

- **Dicas embutidas** são pequenos textos cinza na linha. Elas informam o parâmetro para o qual um valor vai (`scale:`, `label:`) e o tipo que `var` representa (`: double`). Elas estão na figura acima.
- **Ocorrências realçadas**: coloque o cursor em um símbolo, e os outros usos dele no arquivo recebem um fundo.
- A **ajuda de parâmetros** se abre quando você digita uma vírgula em uma chamada, e o parâmetro em que você está fica em negrito. As notas de versão dizem que ela se abre com `(` e também com Ctrl+Shift+Space, e que lista as sobrecargas de um método.

  ![Ajuda de parâmetros para Square.Area, com o segundo parâmetro em negrito](../../manual/images/parameter-help.png)

- A **dobradura** segue a estrutura do código; consulte [Dobradura](#folding).

As dicas embutidas podem ser desativadas em **Ferramentas > Opções > Editor de Texto > Marcadores e Réguas**, com **Mostrar dicas embutidas de parâmetros e tipos**. **Destacar símbolos**, na mesma página, desativa as ocorrências.

## Lâmpada {#light-bulb}

Quando o OpenDevelop pode corrigir ou melhorar o código no cursor, ele mostra uma lâmpada. Clique nela para ver as sugestões. Elas vêm do Roslyn e dos analisadores do seu projeto.

## Navegar {#moving-around}

| Ir para | Comando | Atalho |
|---|---|---|
| Uma linha, um tipo ou um arquivo | **Pesquisar > Ir para** | Ctrl+G |
| A definição de um símbolo | **Pesquisar > Ir para definição** | F12, ou Ctrl+clique |
| A implementação de um membro de interface | **Pesquisar > Ir para Implementação** | Ctrl+F12 |
| O tipo de uma variável ou membro | **Pesquisar > Ir para Definição de Tipo** | |
| Todos os usos de um símbolo | **Pesquisar > Localizar Referências** | Shift+F12 |
| Os lugares que chamam um método | **Pesquisar > Localizar Chamadores** | |
| Os métodos que um método chama | **Pesquisar > Localizar Funções Chamadas** | |
| Tipos derivados e substituições | **Pesquisar > Localizar símbolos derivados** | F6 |
| Tipos e membros base | **Pesquisar > Localizar símbolos base** | Alt+Home |
| A chave correspondente | **Pesquisar > Ir para chave ('{','}')** | Ctrl+] |
| A próxima guia | **Janelas > Próxima janela** | Ctrl+Tab |

**Pesquisar > Ir para** (Ctrl+G) também lista os símbolos da solução, como tipos e métodos, um instante depois que você digita. Os chamadores e os métodos chamados são mostrados no painel **Resultados da Pesquisa**. Ir para Implementação e Ir para Definição de Tipo saltam para o lugar. O que fazem quando há vários lugares não foi testado.

Em uma solução grande, **Localizar Referências** pode levar um minuto ou mais. A barra de status mostra que está em execução, e o botão **Cancelar** ali a encerra.

### Com que frequência algo é usado {#openlens}

Em C# e Visual Basic, uma linha acima de cada tipo e membro diz com que frequência ele é usado, como "3 references". Isso é o OpenLens. Clique nela para ver a lista dos lugares. A contagem termina em "99+ references", como no Visual Studio. A lista ainda tem todos eles, mas em uma solução grande ela pode levar um minuto ou mais para abrir; a barra de status mostra que a busca está em execução.

Um indicador marca uma linha à qual você quer voltar. Ctrl+K, Ctrl+K define ou remove um, e Ctrl+K, Ctrl+N e Ctrl+K, Ctrl+P vão para o próximo e para o anterior. O painel **Indicadores** lista todos.

## Arrastar e soltar {#drag-and-drop}

Você pode usar o mouse entre o OpenDevelop e outros programas:

- Solte um arquivo no editor para abri-lo.
- Arraste o texto selecionado para outro programa, ou um texto de outro programa para o editor. Escape cancela o arrasto.

Isso foi testado no Windows, assim como copiar texto para o Bloco de Notas e de volta. Não testei no macOS nem no Linux.

## Inserir e sobrescrever {#insert-and-overwrite}

A barra de status mostra **INS** enquanto a digitação insere texto e **OVR** enquanto sobrescreve o texto depois do cursor. A tecla Insert alterna entre os dois, como no Visual Studio. Os teclados de Mac não têm a tecla Insert. Ainda não testei isso.

## Localizar e substituir {#find-and-replace}

**Pesquisar > Localizar** (Ctrl+Shift+F) e **Pesquisar > Substituir** (Ctrl+H) pesquisam a seleção, o documento atual, todos os documentos abertos, o projeto ou a solução. Aceitam texto simples, curingas e expressões regulares. **Localizar Tudo** lista todas as correspondências no painel **Resultados da Pesquisa**. F3 vai para a próxima correspondência.

## Renomear {#rename}

Coloque o cursor em um símbolo e escolha **Pesquisar > Renomear**, ou pressione Ctrl+R, Ctrl+R. Isso altera o símbolo em toda a solução, diferentemente de localizar e substituir, que apenas compara texto.

A partir do OpenDevelop 6.0.2, você digita o novo nome em uma caixa sobre o nome antigo, no editor. Abaixo da caixa ficam as opções **Renomear sobrecargas** (mostrada para membros, como métodos), **Incluir comentários** e **Incluir strings**; elas começam desativadas. Pressione Enter para renomear. Pressione Esc ou clique em outro lugar para cancelar. Se um nome não puder ser usado, a caixa fica vermelha, mostra o motivo e continua aberta. Versões anteriores pedem o novo nome em uma caixa de diálogo. Um nome do .NET ou de um pacote, como `Console`, não pode ser renomeado, e a barra de status informa isso.

## Formatação {#formatting}

O menu **Editar > Formato** recua, reformata e comenta o código, muda maiúsculas e minúsculas, ordena linhas e converte entre tabulações e espaços. O menu de contexto do editor também tem comandos para comentar, recuar e reformatar o código.

**Reformatar** (Ctrl+K, Ctrl+D) também funciona em arquivos de projeto e outros arquivos XML. Ele formata a seleção, ou o arquivo inteiro se nada estiver selecionado. Altera apenas os espaços em branco entre a marcação. Um arquivo que não é XML bem formado fica como está, e o painel Erros diz por quê. Testei o caso do arquivo inteiro pelo menu de contexto em um arquivo `.xml`, no macOS com Apple silicon, mas não uma seleção, um arquivo de projeto nem o atalho.

O editor pode fazer isso quando você salva. Em **Ferramentas > Opções > Editor de Texto > Comportamento**, em **Salvamento**, escolha **Formatar o documento ao Salvar e Salvar Tudo**. A opção ao lado remove e ordena as diretivas `using` ao salvar. As duas ficam desativadas no início. Testei a formatação com **Arquivo > Salvar** em um arquivo C#; não testei a opção de `using`.

### EditorConfig {#editorconfig}

Se a pasta de um arquivo, ou uma acima dela, tiver um arquivo `.editorconfig`, o editor toma estas configurações dele:

- o estilo de recuo, o tamanho do recuo e a largura da tabulação;
- `insert_final_newline` e `trim_trailing_whitespace`, quando você salva.

Uma configuração no arquivo vence a mesma configuração em **Ferramentas > Opções**. Depois de alterar um arquivo `.editorconfig`, escolha **Editar > Formato > EditorConfig: Recarregar**. **Editar > Formato > EditorConfig: Mostrar Configurações Efetivas** mostra o que se aplica ao arquivo aberto.

## Arquivos grandes {#large-files}

Um arquivo com mais de 3.000.000 de caracteres abre com um aviso **Arquivo grande**. Segundo o aviso, a coloração de sintaxe, a pesquisa, a edição e a conclusão de código com Ctrl+Space continuam funcionando, enquanto a coloração semântica, o diagnóstico em tempo real, o OpenLens, as dicas embutidas, a dobradura e a conclusão de código enquanto você digita ficam desativados para esse arquivo. Verifiquei apenas que o aviso aparece e que o arquivo tem coloração de sintaxe.

## Soluções grandes {#large-solutions}

Depois que você abre uma solução com muitos projetos, os erros e as contagens de referências demoram a aparecer, principalmente em um computador lento. A conclusão de código não espera por eles: o OpenDevelop para de contar enquanto monta a lista. Os desenvolvedores testaram isso com a solução do próprio OpenDevelop no Ubuntu, em um computador com quatro processadores: a lista de conclusão apareceu depois de um a dois segundos enquanto a contagem continuava, e os erros apareciam e sumiam em até 20 segundos.

## Digitar chinês, japonês ou coreano {#typing-chinese-japanese-or-korean}

O texto que você compõe com um método de entrada no macOS ou no Linux fica sublinhado até que você o aceite. Um **Desfazer** então remove o texto inteiro. Não testei isso.

## Arquivos não salvos {#unsaved-files}

O OpenDevelop pergunta sobre cada arquivo alterado quando você o fecha, também sobre um que não pertence a nenhuma solução aberta. Testei com dois arquivos de texto, por meio da automação do IDE no macOS: cancelar manteve o IDE aberto, e salvar gravou os dois arquivos.

O OpenDevelop também copia o texto não salvo a cada poucos segundos. Depois de uma falha ou queda de energia, a próxima inicialização oferece restaurá-lo. A partir do OpenDevelop 6.0.2, **Restaurar** também reabre a solução ou a pasta e depois coloca o texto nos respectivos arquivos.

## Dobradura {#folding}

Clique no marcador à esquerda de um bloco para recolhê-lo. Ctrl+M, Ctrl+M faz o mesmo com o bloco no cursor, e Ctrl+M, Ctrl+L com todos os blocos. **Editar > Dobradura > Mostrar somente definições** recolhe os corpos dos métodos.

## Modelos de código {#code-templates}

Um modelo de código é uma palavra curta que representa um trecho de código. Digite a palavra e pressione Tab para inserir o código. Você pode alterar os modelos e adicionar os seus em **Ferramentas > Opções > Programação > Modelos de Código**.

## Opções de exibição {#display-options}

**Ferramentas > Opções > Editor de Texto** tem as páginas do editor:

- **Geral**: números de linha, o minimapa, quebra de linha, dobradura e as contagens de referências acima de tipos e membros. O minimapa mostra o arquivo inteiro na borda direita, entre o texto e a barra de rolagem vertical. Ele fica desativado por padrão.
- **Marcadores e Réguas**: espaços, tabulações, a linha atual, uma régua de colunas, símbolos realçados e dicas embutidas.
- **Comportamento**: tabulações, recuo e a roda do mouse.

Para fontes e cores, consulte [Fontes, cores e temas](appearance.md).

## O que foi testado {#what-was-tried}

Em uma versão de teste da 6.0.0 no macOS com Apple silicon, por meio da automação do IDE. As verificações estão em `tests/check-features.py`.

Em um projeto de console C#:

- as três dicas embutidas da figura acima, os usos realçados de `area` e a dobradura das duas classes e de `Main`;
- a ajuda de parâmetros depois de digitar uma vírgula (`double Square.Area(int scale, string label)`, com `string label` como parâmetro ativo) e depois de digitar `(` em uma chamada de um método com duas sobrecargas, que listou ambas;
- o símbolo `Square` em **Ir para**;
- **Ir para Implementação** de `IShape.Area` para `Square.Area`, **Ir para Definição de Tipo** de uma variável para a classe dela e **Localizar Chamadores** (um lugar encontrado);
- **Localizar Funções Chamadas** em `Main`: dois lugares encontrados, `Calc.Add` e o construtor de `Calc`; `Console.WriteLine` não foi listado;
- o minimapa estava desativado no início e apareceu depois que o ativei.

Em um projeto de console Visual Basic: a conclusão depois de `name.` listou 122 entradas, incluindo `Chars`; a informação ao passar o mouse sobre `name` dizia `(local variable) name As String`; a lâmpada ofereceu 7 ações em uma linha, como **Extract method**; e o erro de compilação `'Len' is not a member of 'String'` também foi marcado no editor. Nenhuma dica embutida nem uso realçado apareceu no Visual Basic.

Com o servidor de linguagem HTML (`vscode-langservers-extracted`, consulte [IntelliSense de HTML](html-intellisense.md)): os links `other.html` e `x.png` foram encontrados, a dobradura funcionou, as duas tags de um elemento foram realçadas, a informação ao passar o mouse sobre `div` descreveu o elemento, **Format Document** recuou com tabulações, e a lista de conclusão se abriu depois de digitar `<`. O servidor não ofereceu correções rápidas: o IDE respondeu que não trata ações de código.

Não testados: Ctrl+Shift+Space, desativar as dicas embutidas e os realces, outros servidores de linguagem, Windows e Linux. A automação não tem como pressionar esse atalho nem como alterar essas opções, e não cliquei nas janelas à mão. A lâmpada não tem moldura.
