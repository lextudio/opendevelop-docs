# Editar código

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Ler e melhorar código](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Conclusão {#completion}

Em ficheiros C# e Visual Basic, e noutras linguagens com suporte de linguagem, abre-se uma lista de sugestões enquanto escreve. Continue a escrever para a filtrar, utilize as teclas de seta para se deslocar e prima Tab ou Enter para inserir a entrada selecionada.

![A lista de sugestões após escrever plants. num ficheiro C#](../../manual/images/completion.png)

- Ctrl+Espaço abre a lista manualmente.
- Ctrl+Shift+Espaço mostra os parâmetros do método que está a chamar.

**Ferramentas > Opções > Editor de texto > Conclusão de código** decide quando a lista se abre e que teclas inserem uma entrada.

A lista também dá mais informações, como na imagem:

- Junto a um nome vê os respetivos parâmetros e, no fim da linha, o tipo ou o espaço de nomes. As letras que escreveu aparecem a negrito e um membro obsoleto aparece riscado.
- Os botões por baixo da lista mostram apenas alguns tipos de entradas, como métodos ou tipos. Aponte para um botão para ver o seu tipo.
- **Não importados** mostra ou oculta as entradas cujo espaço de nomes o ficheiro ainda não utiliza. O OpenDevelop memoriza esta escolha.
- Uma tecla como `.` ou `(` insere a entrada apenas onde a linguagem o permite. Onde escreve um nome novo, como o parâmetro de uma lambda, só Tab e Enter inserem uma.
- Em linguagens com um servidor de linguagem, Tab pode substituir a palavra inteira no cursor, se o servidor o suportar.

O que vê depende da linguagem. A imagem é de Windows. Ainda não experimentei os botões nem as teclas.

## Sugestões enquanto lê {#hints-while-you-read}

O editor mostra mais do que a linguagem sabe. Isto funciona em C# e em qualquer linguagem cujo servidor de linguagem o ofereça.

![Código C# com sugestões em linha, um símbolo realçado e marcas de dobragem na margem](../../manual/images/editor-language.png)

- **Sugestões em linha** são pequenos textos a cinzento na linha. Indicam o parâmetro a que um valor se destina (`scale:`, `label:`) e o tipo que `var` representa (`: double`). Estão na imagem acima.
- **Ocorrências realçadas**: coloque o cursor num símbolo e as suas outras utilizações no ficheiro recebem um fundo.
- **Ajuda de parâmetros** abre-se quando escreve uma vírgula numa chamada, e o parâmetro em que está fica a negrito. As notas de lançamento dizem que também se abre em `(` e com Ctrl+Shift+Espaço, e que apresenta as sobrecargas de um método.

  ![Ajuda de parâmetros para Square.Area, com o segundo parâmetro a negrito](../../manual/images/parameter-help.png)

- **Dobragem** segue a estrutura do código, consulte [Dobragem](#folding).

As sugestões em linha podem ser desativadas em **Ferramentas > Opções > Editor de texto > Marcadores e réguas**, com **Mostrar sugestões em linha de parâmetros e tipos**. **Realçar símbolos**, na mesma página, desativa as ocorrências.

## Lâmpada {#light-bulb}

Quando o OpenDevelop consegue corrigir ou melhorar o código no cursor, mostra uma lâmpada. Clique nela para ver as sugestões. Vêm do Roslyn e dos analisadores do seu projeto.

## Deslocar-se {#moving-around}

| Ir para | Comando | Atalho |
|---|---|---|
| Uma linha, um tipo ou um ficheiro | **Procurar > Ir para** | Ctrl+G |
| A definição de um símbolo | **Procurar > Ir para a definição** | F12, ou Ctrl+clique |
| A implementação de um membro de interface | **Procurar > Ir para a implementação** | Ctrl+F12 |
| O tipo de uma variável ou membro | **Procurar > Ir para a definição do tipo** | |
| Todas as utilizações de um símbolo | **Procurar > Localizar referências** | Shift+F12 |
| Os locais que chamam um método | **Procurar > Localizar chamadores** | |
| Os métodos que um método chama | **Procurar > Localizar funções chamadas** | |
| Tipos derivados e substituições | **Procurar > Localizar símbolos derivados** | F6 |
| Tipos e membros base | **Procurar > Localizar símbolos base** | Alt+Home |
| A chaveta correspondente | **Procurar > Ir para a chaveta correspondente** | Ctrl+] |
| O separador seguinte | **Janela > Próxima janela** | Ctrl+Tab |

**Procurar > Ir para** (Ctrl+G) também apresenta os símbolos da solução, como tipos e métodos, um momento após escrever. Os chamadores e os métodos chamados são mostrados no painel **Resultados da pesquisa**. Ir para a implementação e Ir para a definição do tipo saltam para o local. O que fazem quando há vários locais não foi experimentado.

Numa solução grande, **Localizar referências** pode demorar um minuto ou mais. A barra de estado mostra que está a ser executado, e o botão **Cancelar** aí termina-o.

### Com que frequência algo é utilizado {#openlens}

Em C# e Visual Basic, uma linha acima de cada tipo e membro diz quantas vezes é utilizado, como "3 references". Isto é o OpenLens. Clique para ver a lista dos locais. A contagem termina em "99+ references", como no Visual Studio. A lista continua a tê-los todos, mas numa solução grande pode demorar um minuto ou mais a abrir; a barra de estado mostra que a pesquisa está a ser executada.

Um marcador assinala uma linha a que quer voltar. Ctrl+K, Ctrl+K define ou remove um, e Ctrl+K, Ctrl+N e Ctrl+K, Ctrl+P vão para o seguinte e para o anterior. O painel **Marcadores** apresenta-os todos.

## Arrastar e largar {#drag-and-drop}

Pode utilizar o rato entre o OpenDevelop e outros programas:

- Largue um ficheiro no editor para o abrir.
- Arraste texto selecionado para outro programa, ou texto de outro programa para o editor. Escape cancela o arrastamento.

Isto foi experimentado em Windows, tal como copiar texto para o Bloco de notas e de volta. Não o experimentei em macOS nem Linux.

## Inserir e substituir {#insert-and-overwrite}

A barra de estado mostra **INS** enquanto a escrita insere texto e **SUB** enquanto substitui o texto após o cursor. A tecla Insert alterna entre os dois, como no Visual Studio. Os teclados Mac não têm tecla Insert. Ainda não experimentei isto.

## Localizar e substituir {#find-and-replace}

**Procurar > Localizar** (Ctrl+Shift+F) e **Procurar > Substituir** (Ctrl+H) pesquisam na seleção, no documento atual, em todos os documentos abertos, no projeto ou na solução. Aceitam texto simples, carateres universais e expressões regulares. **Localizar tudo** apresenta todas as ocorrências no painel **Resultados da pesquisa**. F3 vai para a ocorrência seguinte.

## Renomear {#rename}

Coloque o cursor num símbolo e escolha **Procurar > Renomear**, ou prima Ctrl+R, Ctrl+R. Isto altera o símbolo em toda a solução, ao contrário de localizar e substituir, que só compara texto.

A partir do OpenDevelop 6.0.2, escreve o novo nome numa caixa sobre o nome antigo, no editor. Por baixo da caixa estão as opções **Renomear sobrecargas** (apresentada para membros, como métodos), **Incluir comentários** e **Incluir cadeias de carateres**; no início estão desativadas. Prima Enter para mudar o nome. Prima Escape ou clique noutro sítio para cancelar. Se um nome não puder ser usado, a caixa fica vermelha, mostra o motivo e continua aberta. Versões anteriores pedem o novo nome numa caixa de diálogo. Um nome do .NET ou de um pacote, como `Console`, não pode ser mudado, e a barra de estado indica-o.

## Formatação {#formatting}

O menu **Editar > Formato** indenta, reformata e comenta código, muda maiúsculas e minúsculas, ordena linhas e converte entre tabulações e espaços. O menu de contexto do editor também tem comandos para comentar, indentar e reformatar o código.

**Reformatar** (Ctrl+K, Ctrl+D) também funciona em ficheiros de projeto e outros ficheiros XML. Formata a seleção, ou o ficheiro inteiro se nada estiver selecionado. Altera apenas o espaço em branco entre a marcação. Um ficheiro que não seja XML bem formado fica como está, e o painel Erros diz porquê. Experimentei o caso do ficheiro inteiro a partir do menu de contexto num ficheiro `.xml`, em macOS com Apple silicon, mas não uma seleção, um ficheiro de projeto nem o atalho.

O editor pode fazer isto quando guarda. Em **Ferramentas > Opções > Editor de texto > Comportamento**, em **Guardar**, escolha **Formatar o documento ao Guardar e Guardar tudo**. A opção ao lado remove e ordena as diretivas `using` ao guardar. Ambas estão inicialmente desativadas. Experimentei a formatação com **Ficheiro > Guardar** num ficheiro C#; não experimentei a opção `using`.

### EditorConfig {#editorconfig}

Se a pasta de um ficheiro, ou uma acima, tiver um ficheiro `.editorconfig`, o editor obtém daí estas definições:

- o estilo de indentação, o tamanho da indentação e a largura da tabulação;
- `insert_final_newline` e `trim_trailing_whitespace`, quando guarda.

Uma definição no ficheiro prevalece sobre a mesma definição em **Ferramentas > Opções**. Depois de alterar um ficheiro `.editorconfig`, escolha **Editar > Formato > EditorConfig: Recarregar**. **Editar > Formato > EditorConfig: Mostrar definições efetivas** mostra o que se aplica ao ficheiro aberto.

## Ficheiros grandes {#large-files}

Um ficheiro com mais de 3 000 000 de carateres abre-se com um aviso **Ficheiro grande**. Segundo o aviso, a coloração da sintaxe, a pesquisa, a edição e a conclusão com Ctrl+Espaço continuam a funcionar, enquanto a coloração semântica, os diagnósticos em direto, o OpenLens, as sugestões em linha, a dobragem e a conclusão enquanto escreve estão desativados para esse ficheiro. Verifiquei apenas que o aviso aparece e que o ficheiro tem coloração de sintaxe.

## Soluções grandes {#large-solutions}

Depois de abrir uma solução com muitos projetos, os erros e as contagens de referências demoram a aparecer, sobretudo num computador lento. A conclusão não espera por eles: o OpenDevelop para de contar enquanto cria a lista. Os programadores experimentaram isto com a solução do próprio OpenDevelop em Ubuntu, num computador com quatro processadores: a lista de conclusão surgiu após um a dois segundos enquanto a contagem continuava, e os erros apareceram e desapareceram em 20 segundos.

## Escrever em chinês, japonês ou coreano {#typing-chinese-japanese-or-korean}

O texto que compõe com um método de entrada em macOS ou Linux é sublinhado até o aceitar. Um **Desfazer** remove então o texto completo. Não experimentei isto.

## Ficheiros por guardar {#unsaved-files}

O OpenDevelop pergunta sobre cada ficheiro alterado quando o fecha, também sobre um que não pertença a nenhuma solução aberta. Experimentei com dois ficheiros de texto, através da automação do IDE em macOS: cancelar manteve o IDE aberto e guardar escreveu ambos os ficheiros.

O OpenDevelop também copia o texto não guardado a cada poucos segundos. Após uma falha ou um corte de energia, o arranque seguinte propõe restaurá-lo. A partir do OpenDevelop 6.0.2, **Restaurar** também volta a abrir a solução ou a pasta e depois coloca o texto nos respetivos ficheiros.

## Dobragem {#folding}

Clique no marcador à esquerda de um bloco para o recolher. Ctrl+M, Ctrl+M faz o mesmo para o bloco no cursor e Ctrl+M, Ctrl+L para todos os blocos. **Editar > Dobragem > Mostrar apenas definições** recolhe os corpos dos métodos.

## Modelos de código {#code-templates}

Um modelo de código é uma palavra curta que representa um trecho de código. Escreva a palavra e prima Tab para inserir o código. Pode alterar os modelos e adicionar os seus em **Ferramentas > Opções > Código > Modelos de código**.

## Opções de apresentação {#display-options}

**Ferramentas > Opções > Editor de texto** tem as páginas do editor:

- **Geral**: números de linha, o minimapa, a mudança de linha automática, a dobragem e as contagens de referências acima de tipos e membros. O minimapa mostra o ficheiro inteiro na margem direita, entre o texto e a barra de deslocamento vertical. Está desativado por predefinição.
- **Marcadores e réguas**: espaços, tabulações, a linha atual, uma régua de colunas, símbolos realçados e sugestões em linha.
- **Comportamento**: tabulações, indentação e a roda do rato.

Para tipos de letra e cores, consulte [Tipos de letra, cores e temas](appearance.md).

## O que foi experimentado {#what-was-tried}

Numa versão de teste da 6.0.0 em macOS com Apple silicon, através da automação do IDE. As verificações estão em `tests/check-features.py`.

Num projeto de consola C#:

- as três sugestões em linha na imagem acima, as utilizações realçadas de `area` e a dobragem das duas classes e de `Main`;
- a ajuda de parâmetros após escrever uma vírgula (`double Square.Area(int scale, string label)`, com `string label` como parâmetro ativo), e após escrever `(` numa chamada de um método com duas sobrecargas, que apresentou ambas;
- o símbolo `Square` em **Ir para**;
- **Ir para a implementação** de `IShape.Area` para `Square.Area`, **Ir para a definição do tipo** de uma variável para a sua classe e **Localizar chamadores** (um local encontrado);
- **Localizar funções chamadas** em `Main`: dois locais encontrados, `Calc.Add` e o construtor de `Calc`; `Console.WriteLine` não foi apresentado;
- o minimapa estava desativado no início e apareceu depois de o ativar.

Num projeto de consola Visual Basic: a conclusão após `name.` apresentou 122 entradas, incluindo `Chars`; ao passar o rato sobre `name` surgiu `(local variable) name As String`; a lâmpada ofereceu 7 ações numa linha, como **Extract method**; e o erro de compilação `'Len' is not a member of 'String'` também foi assinalado no editor. Não apareceram sugestões em linha nem utilizações realçadas em Visual Basic.

Com o servidor de linguagem HTML (`vscode-langservers-extracted`, consulte [IntelliSense de HTML](html-intellisense.md)): as ligações `other.html` e `x.png` foram encontradas, a dobragem funcionou, ambas as etiquetas de um elemento foram realçadas, ao passar o rato sobre `div` o elemento foi descrito, **Format Document** indentou com tabulações e a lista de conclusão abriu-se após escrever `<`. O servidor não ofereceu correções rápidas: o IDE respondeu que não trata ações de código.

Não experimentado: Ctrl+Shift+Espaço, desativar as sugestões em linha e os realces, outros servidores de linguagem, Windows e Linux. A automação não tem forma de premir esse atalho nem de alterar essas opções, e não cliquei nas janelas à mão. A lâmpada não tem moldura.
