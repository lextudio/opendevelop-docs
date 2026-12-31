# Atalhos de teclado

A partir da 6.0.1, você escolhe um esquema de teclas em **Ferramentas > Opções > Geral > Teclado**, em **Esquema**:

- **Visual Studio** é o padrão, também depois de uma atualização. Suas teclas estão nas primeiras tabelas, a partir de [Arquivos](#files).
- **[SharpDevelop](#sharpdevelop)** tem as teclas da 6.0.0. Escolha-o para recuperá-las.
- **[Rider](#rider)** tem as teclas desse programa.

Os atalhos que você mesmo alterou são mantidos. Você pode alterar qualquer atalho na mesma página e salvar suas teclas como um esquema próprio.

Uma vírgula significa uma tecla depois da outra, um ponto e vírgula separa duas teclas que fazem o mesmo, e `/` separa os comandos de uma linha. Um travessão significa que não há tecla. Teclados e ambientes de desktop podem interceptar algumas teclas: consulte [macOS](#macos), [Linux](#linux) e [Windows](#windows).

## Arquivos {#files}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Criar um arquivo | **Arquivo > Novo > Arquivo** | Ctrl+N | Cmd+N |
| Criar uma solução | **Arquivo > Novo > Solução** | Ctrl+Shift+N | Cmd+Shift+N |
| Adicionar um novo item a um projeto | **Adicionar > Novo Item** | Ctrl+Shift+A | Cmd+Shift+A |
| Adicionar a um projeto um arquivo existente | **Adicionar > Item Existente** | Alt+Shift+A | Cmd+Option+A |
| Abrir um arquivo | **Arquivo > Abrir > Arquivo** | Ctrl+O | Cmd+O |
| Abrir um projeto ou uma solução | **Arquivo > Abrir > Projeto/Solução** | Ctrl+Shift+O | Cmd+Shift+O |
| Salvar | **Arquivo > Salvar** | Ctrl+S | Cmd+S |
| Salvar tudo | **Arquivo > Salvar tudo** | Ctrl+Shift+S | Cmd+Shift+S |
| Fechar o arquivo | **Arquivo > Fechar > Arquivo** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Fechar a solução | **Arquivo > Fechar > Solução** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Carregar o arquivo do disco novamente | **Arquivo > Recarregar arquivo** | – | – |
| Imprimir | **Arquivo > Imprimir** | Ctrl+P | Cmd+P |

## Edição {#editing}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Desfazer, refazer | **Editar > Desfazer**, **Editar > Refazer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Recortar, copiar, colar | **Editar > Recortar**, **Copiar**, **Colar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Colar do histórico da área de transferência | **Editar > Inserir > Colar do histórico da área de transferência** | Ctrl+Shift+V | Cmd+Shift+V |
| Inserir um novo GUID | **Editar > Inserir > Inserir novo GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Selecionar tudo | **Editar > Selecionar tudo** | Ctrl+A | Cmd+A |
| Excluir a linha | **Excluir a linha** | Ctrl+Shift+L | Cmd+Shift+L |
| Envolver a seleção com código | **Editar > Formato > Envolver com** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Comentar a seleção | **Editar > Formato > Comentar Região** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Recuar | **Editar > Formato > Indentar** | Ctrl+I | Cmd+I |
| Reformatar | **Editar > Formato > Reformatar** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Remover e classificar os usings | **Remover e classificar usings** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Mostrar correções rápidas | A lâmpada | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Recolher ou expandir o bloco no cursor | **Editar > Dobradura > Inverter dobra** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| Recolher ou expandir todos os blocos | **Editar > Dobradura > Inverter todas dobras** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Recolher os corpos dos métodos | **Editar > Dobradura > Mostrar somente definições** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## Pesquisa e navegação {#search-and-navigation}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Localizar | **Pesquisar > Localizar** | Ctrl+Shift+F | Cmd+Shift+F |
| Localizar a próxima correspondência | **Pesquisar > Localizar próximo** | F3 | F3 |
| Substituir | **Pesquisar > Substituir** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| Ir para uma linha, um tipo ou um arquivo | **Pesquisar > Ir para** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Ir para a definição | **Pesquisar > Ir para definição** | F12 | F12 |
| Ir para a definição do tipo | **Ir para Definição de Tipo** | – | – |
| Localizar todos os usos | **Pesquisar > Localizar Referências** | Shift+F12 | Shift+F12 |
| Localizar os chamadores | **Localizar Chamadores** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Ir para a implementação | **Pesquisar > Ir para Implementação** | Ctrl+F12 | Cmd+F12 |
| Localizar símbolos derivados | **Pesquisar > Localizar símbolos derivados** | F6 | F6 |
| Localizar símbolos base | **Pesquisar > Localizar símbolos base** | Alt+Home | Option+Home |
| Ir para a chave correspondente | **Pesquisar > Ir para chave ('{','}')** | Ctrl+] | Cmd+] |
| Voltar, avançar | **Voltar**, **Avançar** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| Renomear um símbolo | **Pesquisar > Renomear** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Definir ou remover um indicador | **Pesquisar > Alternar indicador** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Ir para o indicador seguinte ou anterior | **Pesquisar > Próximo indicador**, **Indicador anterior** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Remover todos os indicadores | **Pesquisar > Limpar todos os indicadores** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Compilação e depuração {#building-and-debugging}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar a solução | **Compilar > Compilar Solução** | Ctrl+Shift+B | Cmd+Shift+B |
| Reconstruir a solução | **Compilar > Reconstruir Solução** | Alt+F8 | Option+F8 |
| Compilar ou reconstruir o projeto selecionado | Os comandos do projeto no menu **Compilar** | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Interromper uma compilação em andamento | **Compilar > Cancelar compilação** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Executar, ou continuar depois de uma parada | **Depurar > Executar**, **Continuar depuração** | F5 / F5 | F5 / F5 |
| Executar sem o depurador | **Depurar > Executar sem depuração** | Ctrl+F5 | Option+F5 |
| Executar a última compilação | **Depurar > Executar última compilação** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Parar o programa | **Depurar > Parar processo** | Shift+F5 | Shift+F5 |
| Pausar o programa | **Depurar > Interromper** | Ctrl+Alt+Break | Cmd+Option+Break |
| Anexar a um programa em execução | **Depurar > Anexar ao processo** | Ctrl+Alt+P | Cmd+Option+P |
| Aplicar alterações de código ao programa em execução | **Aplicar Alterações do Hot Reload** | Alt+F10 | Option+F10 |
| Contornar, intervir, sair | **Depurar > Contornar**, **Intervir**, **Sair** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Intervir em uma única chamada da linha | **Intervir em chamada específica** | Shift+Alt+F11 | Shift+Option+F11 |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | F9 | F9 |
| Executar até a linha do cursor durante a depuração (a partir da 6.0.1) | **Executar até o cursor** | Ctrl+F10 | Cmd+F10 |
| Executar até a linha do cursor e ignorar os pontos de interrupção | **Forçar execução até o cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Executar em seguida a instrução de outra linha | **Definir a próxima instrução** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| Voltar à linha que será executada em seguida | **Mostrar a próxima instrução** | Alt+Num * | Option+Num * |
| Examinar um valor enquanto o programa está parado | **Inspeção Rápida** | Shift+F9 | Shift+F9 |
| Enviar código ao [C# ou F# Interactive](interactive.md) | **Editar > Enviar para o C# Interactive**, **Enviar para o F# Interactive** | Alt+Enter | Option+Enter |
| Inspecionar uma expressão | **Depurar > Adicionar expressão de inspeção** | Ctrl+F7 | Cmd+F7 |

A partir da versão 6.0.1, Shift+F10 ou a tecla de menu abre o menu de contexto no painel **Projetos** e nos painéis do depurador. No editor, o menu abre na posição do cursor.

## Janelas e painéis {#windows-and-pads}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar o painel Propriedades | **Exibir > Propriedades** | F4 | F4 |
| Mostrar o painel Projetos | **Exibir > Projetos** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrar o painel Ferramentas | **Exibir > Ferramentas** | Ctrl+Alt+X | Cmd+Option+X |
| Mostrar o painel Saída | **Exibir > Saída** | Ctrl+Alt+O | Cmd+Option+O |
| Mostrar o painel Estrutura de Tópicos | **Exibir > Estrutura de Tópicos** | Ctrl+Alt+T | Cmd+Option+T |
| Mostrar a Lista de Erros | **Exibir > Lista de Erros** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Mostrar a Lista de Tarefas | **Exibir > Lista de Tarefas** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Mostrar o painel Resultados da Pesquisa | **Exibir > Ferramentas > Resultados da Pesquisa** | – | – |
| Mostrar o painel Indicadores | **Exibir > Ferramentas > Indicadores** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Mostrar o painel Testes de unidade | **Exibir > Ferramentas > Testes de unidade** | – | – |
| Mostrar o painel Alterações do Git | **Exibir > Alterações do Git** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Abrir o Git Workbench | **Git Workbench** | – | – |
| Mostrar os painéis do depurador: Pontos de Interrupção, Pilha de Chamadas, Threads | **Exibir > Depurar** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Mostrar os painéis do depurador: Módulos carregados, Registros, Desmontagem | **Exibir > Depurar** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Mostrar os painéis do depurador: Processos, Console | **Exibir > Depurar** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Mostrar o terminal | **Exibir > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Iniciar outro terminal | **Exibir > Novo Terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir para a próxima guia ou a anterior | **Janelas > Próxima janela**, **Janela anterior** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| Manter aberta uma guia de visualização | **Janelas > Manter Guia Aberta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Tela cheia | **Tela cheia** | Alt+Shift+Enter | Option+Shift+Enter |
| Mostrar o código de um design do Windows Forms | **Ver Código** | F7 | F7 |
| Abrir as opções | **Ferramentas > Opções** | – | – |
| Ajuda contextual | **Ajuda > Ajuda contextual** | F1 | F1 |
| Tópicos de ajuda | **Ajuda > Tópicos de ajuda** | Alt+F1 | Option+F1 |

## Esquema SharpDevelop {#sharpdevelop}

Estas são as teclas da 6.0.0.

### Arquivos {#sd-files}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Criar um arquivo | **Arquivo > Novo > Arquivo** | Ctrl+N | Cmd+N |
| Criar uma solução | **Arquivo > Novo > Solução** | Ctrl+Shift+N | Cmd+Shift+N |
| Abrir um arquivo | **Arquivo > Abrir > Arquivo** | Ctrl+O | Cmd+O |
| Abrir um projeto ou uma solução | **Arquivo > Abrir > Projeto/Solução** | Ctrl+Shift+O | Cmd+Shift+O |
| Salvar | **Arquivo > Salvar** | Ctrl+S | Cmd+S |
| Salvar tudo | **Arquivo > Salvar tudo** | Ctrl+Shift+S | Cmd+Shift+S |
| Fechar o arquivo | **Arquivo > Fechar > Arquivo** | Ctrl+F4 | Cmd+F4 |
| Fechar a solução | **Arquivo > Fechar > Solução** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Carregar o arquivo do disco novamente | **Arquivo > Recarregar arquivo** | Ctrl+Shift+U | Cmd+Shift+U |
| Imprimir | **Arquivo > Imprimir** | Ctrl+P | Cmd+P |

### Edição {#sd-editing}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Desfazer, refazer | **Editar > Desfazer**, **Editar > Refazer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Recortar, copiar, colar | **Editar > Recortar**, **Copiar**, **Colar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Colar do histórico da área de transferência | **Editar > Inserir > Colar do histórico da área de transferência** | Ctrl+Shift+V | Cmd+Shift+V |
| Inserir um novo GUID | **Editar > Inserir > Inserir novo GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Selecionar tudo | **Editar > Selecionar tudo** | Ctrl+A | Cmd+A |
| Excluir a linha | **Excluir a linha** | Ctrl+D | Cmd+D |
| Envolver a seleção com código | **Editar > Formato > Envolver com** | Ctrl+J | Cmd+J |
| Comentar a seleção | **Editar > Formato > Comentar Região** | Ctrl+/ | Cmd+/ |
| Recuar | **Editar > Formato > Indentar** | Ctrl+I | Cmd+I |
| Reformatar | **Editar > Formato > Reformatar** | Ctrl+Shift+I | Cmd+Shift+I |
| Mostrar correções rápidas | A lâmpada | Ctrl+T | Cmd+T |
| Recolher ou expandir o bloco no cursor | **Editar > Dobradura > Inverter dobra** | Ctrl+Shift+M | Cmd+Shift+M |
| Recolher ou expandir todos os blocos | **Editar > Dobradura > Inverter todas dobras** | Ctrl+Shift+L | Cmd+Shift+L |
| Recolher os corpos dos métodos | **Editar > Dobradura > Mostrar somente definições** | Ctrl+Shift+P | Cmd+Shift+P |

### Pesquisa e navegação {#sd-search-and-navigation}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Localizar | **Pesquisar > Localizar** | Ctrl+Shift+F | Cmd+Shift+F |
| Localizar a próxima correspondência | **Pesquisar > Localizar próximo** | F3 | F3 |
| Substituir | **Pesquisar > Substituir** | Ctrl+H | Control+H |
| Ir para uma linha, um tipo ou um arquivo | **Pesquisar > Ir para** | Ctrl+G | Cmd+G |
| Ir para a definição | **Pesquisar > Ir para definição** | Ctrl+Enter | Cmd+Enter |
| Localizar todos os usos | **Pesquisar > Localizar Referências** | F12 | F12 |
| Ir para a implementação | **Pesquisar > Ir para Implementação** | Ctrl+F12 | Cmd+F12 |
| Localizar símbolos derivados | **Pesquisar > Localizar símbolos derivados** | F6 | F6 |
| Localizar símbolos base | **Pesquisar > Localizar símbolos base** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| Ir para a chave correspondente | **Pesquisar > Ir para chave ('{','}')** | Ctrl+B | Cmd+B |
| Renomear um símbolo | **Pesquisar > Renomear** | Ctrl+R | Cmd+R |
| Definir ou remover um indicador | **Pesquisar > Alternar indicador** | Ctrl+M | Control+M |
| Ir para o indicador seguinte ou anterior | **Pesquisar > Próximo indicador**, **Indicador anterior** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Compilação e depuração {#sd-building-and-debugging}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar a solução | **Compilar > Compilar Solução** | F8 | F8 |
| Reconstruir a solução | **Compilar > Reconstruir Solução** | Alt+F8 | Option+F8 |
| Compilar ou reconstruir o projeto selecionado | Os comandos do projeto no menu **Compilar** | F9 / Alt+F9 | F9 / Option+F9 |
| Interromper uma compilação em andamento | **Compilar > Cancelar compilação** | Pause | Pause |
| Executar, ou continuar depois de uma parada | **Depurar > Executar**, **Continuar depuração** | F5 / F5 | F5 / F5 |
| Executar sem o depurador | **Depurar > Executar sem depuração** | Ctrl+F5 | Control+F5 |
| Executar a última compilação | **Depurar > Executar última compilação** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Parar o programa | **Depurar > Parar processo** | Shift+F5 | Shift+F5 |
| Contornar, intervir, sair | **Depurar > Contornar**, **Intervir**, **Sair** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Intervir em uma única chamada da linha | **Intervir em chamada específica** | Shift+Alt+F11 | Shift+Option+F11 |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | F7 | F7 |
| Executar até a linha do cursor durante a depuração (a partir da 6.0.1) | **Executar até o cursor** | Ctrl+F10 | Cmd+F10 |
| Executar até a linha do cursor e ignorar os pontos de interrupção | **Forçar execução até o cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Examinar um valor enquanto o programa está parado | **Inspeção Rápida** | Shift+F9 | Shift+F9 |
| Enviar código ao [C# ou F# Interactive](interactive.md) | **Editar > Enviar para o C# Interactive**, **Enviar para o F# Interactive** | Alt+Enter | Option+Enter |
| Inspecionar uma expressão | **Depurar > Adicionar expressão de inspeção** | Ctrl+F7 | Cmd+F7 |

### Janelas e painéis {#sd-windows-and-pads}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar o painel Propriedades | **Exibir > Propriedades** | F4 | F4 |
| Mostrar o terminal | **Exibir > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Iniciar outro terminal | **Exibir > Novo Terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir para a próxima guia ou a anterior | **Janelas > Próxima janela**, **Janela anterior** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| Manter aberta uma guia de visualização | **Janelas > Manter Guia Aberta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Ajuda contextual | **Ajuda > Ajuda contextual** | F1 | F1 |
| Tópicos de ajuda | **Ajuda > Tópicos de ajuda** | Alt+F1 | Option+F1 |

## Esquema Rider {#rider}

Somente os comandos que têm uma tecla neste esquema são listados.

### Arquivos {#rider-files}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Criar um arquivo | **Arquivo > Novo > Arquivo** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Abrir um arquivo | **Arquivo > Abrir > Arquivo** | Ctrl+O | Cmd+O |
| Abrir um projeto ou uma solução | **Arquivo > Abrir > Projeto/Solução** | Ctrl+Shift+O | Cmd+Shift+O |
| Salvar | **Arquivo > Salvar** | Ctrl+S | Cmd+S |
| Salvar tudo | **Arquivo > Salvar tudo** | Ctrl+Shift+S | Cmd+Shift+S |
| Fechar o arquivo | **Arquivo > Fechar > Arquivo** | Ctrl+F4 | Cmd+F4 |
| Fechar a solução | **Arquivo > Fechar > Solução** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Imprimir | **Arquivo > Imprimir** | Ctrl+P | Cmd+P |

### Edição {#rider-editing}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Desfazer, refazer | **Editar > Desfazer**, **Editar > Refazer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Recortar, copiar, colar | **Editar > Recortar**, **Copiar**, **Colar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Colar do histórico da área de transferência | **Editar > Inserir > Colar do histórico da área de transferência** | Ctrl+Shift+V | Cmd+Shift+V |
| Inserir um novo GUID | **Editar > Inserir > Inserir novo GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Selecionar tudo | **Editar > Selecionar tudo** | Ctrl+A | Cmd+A |
| Envolver a seleção com código | **Editar > Formato > Envolver com** | Ctrl+Alt+T | Cmd+Option+T |
| Comentar a seleção | **Editar > Formato > Comentar Região** | Ctrl+/ | Cmd+/ |
| Recuar | **Editar > Formato > Indentar** | Ctrl+Alt+I | Cmd+Option+I |
| Reformatar | **Editar > Formato > Reformatar** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrar correções rápidas | A lâmpada | Alt+Enter | Option+Enter |
| Recolher ou expandir o bloco no cursor | **Editar > Dobradura > Inverter dobra** | Ctrl+. | Cmd+. |
| Recolher ou expandir todos os blocos | **Editar > Dobradura > Inverter todas dobras** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| Recolher os corpos dos métodos | **Editar > Dobradura > Mostrar somente definições** | Ctrl+Shift+P | Cmd+Shift+P |

### Pesquisa e navegação {#rider-search-and-navigation}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Localizar | **Pesquisar > Localizar** | Ctrl+Shift+F | Cmd+Shift+F |
| Localizar a próxima correspondência | **Pesquisar > Localizar próximo** | F3 | F3 |
| Substituir | **Pesquisar > Substituir** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| Ir para uma linha, um tipo ou um arquivo | **Pesquisar > Ir para** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| Ir para a definição | **Pesquisar > Ir para definição** | Ctrl+B | Cmd+B |
| Ir para a definição do tipo | **Ir para Definição de Tipo** | Ctrl+Shift+B | Cmd+Shift+B |
| Localizar todos os usos | **Pesquisar > Localizar Referências** | Alt+F7 | Option+F7 |
| Ir para a implementação | **Pesquisar > Ir para Implementação** | Ctrl+Alt+B | Cmd+Option+B |
| Localizar símbolos derivados | **Pesquisar > Localizar símbolos derivados** | F6 | F6 |
| Localizar símbolos base | **Pesquisar > Localizar símbolos base** | Ctrl+U | Cmd+U |
| Ir para a chave correspondente | **Pesquisar > Ir para chave ('{','}')** | Ctrl+Shift+M | Cmd+Shift+M |
| Voltar, avançar | **Voltar**, **Avançar** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Renomear um símbolo | **Pesquisar > Renomear** | Shift+F6 | Shift+F6 |
| Definir ou remover um indicador | **Pesquisar > Alternar indicador** | F11 | F11 |

### Compilação e depuração {#rider-building-and-debugging}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar a solução | **Compilar > Compilar Solução** | Ctrl+F9 | Cmd+F9 |
| Interromper uma compilação em andamento | **Compilar > Cancelar compilação** | Pause | Pause |
| Executar, ou continuar depois de uma parada | **Depurar > Executar**, **Continuar depuração** | Shift+F9 / F9 | Shift+F9 / F9 |
| Executar sem o depurador | **Depurar > Executar sem depuração** | Shift+F10 | Shift+F10 |
| Executar a última compilação | **Depurar > Executar última compilação** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Parar o programa | **Depurar > Parar processo** | Ctrl+F2 | Cmd+F2 |
| Anexar a um programa em execução | **Depurar > Anexar ao processo** | Ctrl+Alt+F5 | – |
| Contornar, intervir, sair | **Depurar > Contornar**, **Intervir**, **Sair** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| Intervir em uma única chamada da linha | **Intervir em chamada específica** | Shift+F7 | Shift+F7 |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | Ctrl+F8 | Cmd+F8 |
| Executar até a linha do cursor durante a depuração (a partir da 6.0.1) | **Executar até o cursor** | Alt+F9 | Option+F9 |
| Executar até a linha do cursor e ignorar os pontos de interrupção | **Forçar execução até o cursor** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Examinar um valor enquanto o programa está parado | **Inspeção Rápida** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Enviar código ao [C# ou F# Interactive](interactive.md) | **Editar > Enviar para o C# Interactive**, **Enviar para o F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Inspecionar uma expressão | **Depurar > Adicionar expressão de inspeção** | Ctrl+F7 | Cmd+F7 |

### Janelas e painéis {#rider-windows-and-pads}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar o painel Propriedades | **Exibir > Propriedades** | F4 | F4 |
| Mostrar o painel Projetos | **Exibir > Projetos** | Alt+1 | Cmd+1 |
| Mostrar o painel Saída | **Exibir > Saída** | Alt+4 | Cmd+4 |
| Mostrar o painel Estrutura de Tópicos | **Exibir > Estrutura de Tópicos** | Alt+7 | Cmd+7 |
| Mostrar a Lista de Erros | **Exibir > Lista de Erros** | Alt+6 | Cmd+6 |
| Mostrar o painel Resultados da Pesquisa | **Exibir > Ferramentas > Resultados da Pesquisa** | Alt+3 | Cmd+3 |
| Mostrar o painel Indicadores | **Exibir > Ferramentas > Indicadores** | Shift+F11 | Shift+F11 |
| Mostrar o painel Testes de unidade | **Exibir > Ferramentas > Testes de unidade** | Alt+Shift+8 | Cmd+Shift+8 |
| Mostrar o painel Alterações do Git | **Exibir > Alterações do Git** | Alt+0 | Cmd+0 |
| Abrir o Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Mostrar os painéis do depurador: Pontos de Interrupção, Pilha de Chamadas, Threads | **Exibir > Depurar** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| Mostrar o terminal | **Exibir > Terminal** | Alt+F12 | Option+F12 |
| Iniciar outro terminal | **Exibir > Novo Terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir para a próxima guia ou a anterior | **Janelas > Próxima janela**, **Janela anterior** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| Manter aberta uma guia de visualização | **Janelas > Manter Guia Aberta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Abrir as opções | **Ferramentas > Opções** | Ctrl+Alt+S | Cmd+Option+S |
| Ajuda contextual | **Ajuda > Ajuda contextual** | F1 | F1 |
| Tópicos de ajuda | **Ajuda > Tópicos de ajuda** | Alt+F1 | Option+F1 |

## macOS {#macos}

Nas tabelas, a coluna macOS nomeia as teclas como em um Mac. A tecla Control funciona onde a tecla Command funciona; por isso, uma tecla cuja combinação com Command o macOS reserva para si aparece com Control.

- As teclas F controlam o Mac até você segurar Fn ou ativar **Usar as teclas F1, F2, etc. como teclas de função padrão** nos ajustes de teclado do macOS.
- O macOS mostra a mesa com F11. Altere essa tecla nos ajustes de teclado ou dê outra tecla ao comando.
- O teclado de um Mac não tem tecla Pause nem Break.

## Linux {#linux}

O Linux tem as mesmas teclas que o Windows. O ambiente de área de trabalho pode capturar uma tecla antes que o OpenDevelop a receba. Por exemplo, no Ubuntu, Ctrl+Alt+T abre um terminal, Ctrl+Alt+L pode bloquear a tela, Ctrl+Alt+F10 não chega, Ctrl+Alt+Left e Ctrl+Alt+Right podem trocar de área de trabalho, e Alt+F7, Alt+F8 e Alt+F10 movem, redimensionam e maximizam janelas. Dê outra tecla ao comando em **Ferramentas > Opções > Geral > Teclado**, ou altere a tecla do ambiente.

## Windows {#windows}

AltGr com uma letra sempre digita o caractere correspondente. Para um atalho com Ctrl+Alt, use a tecla Alt da esquerda.
