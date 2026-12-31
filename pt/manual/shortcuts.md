# Atalhos de teclado

A partir da 6.0.1, escolhe um esquema de teclas em **Ferramentas > Opções > Geral > Teclado**, em **Esquema**:

- **Visual Studio** é o esquema predefinido, também após uma atualização. As suas teclas estão nas primeiras tabelas, a partir de [Ficheiros](#files).
- **[SharpDevelop](#sharpdevelop)** tem as teclas da 6.0.0. Escolha-o para as recuperar.
- **[Rider](#rider)** tem as teclas desse programa.

Os atalhos que alterou mantêm-se. Pode alterar qualquer atalho na mesma página e guardar as suas teclas como um esquema próprio.

Uma vírgula significa uma tecla a seguir à outra, um ponto e vírgula separa duas teclas que fazem o mesmo, e `/` separa os comandos de uma linha. Um travessão significa que não há tecla. Os teclados e os ambientes de trabalho podem intercetar algumas teclas: consulte [macOS](#macos), [Linux](#linux) e [Windows](#windows).

## Ficheiros {#files}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Criar um ficheiro | **Ficheiro > Novo > Ficheiro** | Ctrl+N | Cmd+N |
| Criar uma solução | **Ficheiro > Novo > Solução** | Ctrl+Shift+N | Cmd+Shift+N |
| Adicionar um novo item a um projeto | **Adicionar > Novo item** | Ctrl+Shift+A | Cmd+Shift+A |
| Adicionar a um projeto um ficheiro existente | **Adicionar > Item existente** | Alt+Shift+A | Cmd+Option+A |
| Abrir um ficheiro | **Ficheiro > Abrir > Ficheiro** | Ctrl+O | Cmd+O |
| Abrir um projeto ou solução | **Ficheiro > Abrir > Projeto/Solução** | Ctrl+Shift+O | Cmd+Shift+O |
| Guardar | **Ficheiro > Guardar** | Ctrl+S | Cmd+S |
| Guardar tudo | **Ficheiro > Guardar tudo** | Ctrl+Shift+S | Cmd+Shift+S |
| Fechar o ficheiro | **Ficheiro > Fechar > Ficheiro** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Fechar a solução | **Ficheiro > Fechar > Solução** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Carregar novamente o ficheiro do disco | **Ficheiro > Recarregar ficheiro** | – | – |
| Imprimir | **Ficheiro > Imprimir** | Ctrl+P | Cmd+P |

## Edição {#editing}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Desfazer, refazer | **Editar > Desfazer**, **Editar > Refazer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cortar, copiar, colar | **Editar > Cortar**, **Copiar**, **Colar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Colar do histórico da área de transferência | **Editar > Inserir > Colar do anel da área de transferência** | Ctrl+Shift+V | Cmd+Shift+V |
| Inserir um novo GUID | **Editar > Inserir > Inserir novo GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Selecionar tudo | **Editar > Selecionar tudo** | Ctrl+A | Cmd+A |
| Eliminar a linha | **Eliminar a linha** | Ctrl+Shift+L | Cmd+Shift+L |
| Envolver a seleção com código | **Editar > Formato > Envolver com** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Comentar a seleção | **Editar > Formato > Comentar região** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Avançar | **Editar > Formato > Avançar** | Ctrl+I | Cmd+I |
| Reformatar | **Editar > Formato > Reformatar** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Remover e ordenar as diretivas using | **Remover e ordenar diretivas using** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Mostrar correções rápidas | A lâmpada | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Fechar ou expandir o bloco no cursor | **Editar > Dobragem > Alternar dobra** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| Fechar ou expandir todos os blocos | **Editar > Dobragem > Alternar todas as dobras** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Fechar os corpos dos métodos | **Editar > Dobragem > Mostrar apenas definições** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## Pesquisa e navegação {#search-and-navigation}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Localizar | **Procurar > Localizar** | Ctrl+Shift+F | Cmd+Shift+F |
| Localizar a ocorrência seguinte | **Procurar > Localizar seguinte** | F3 | F3 |
| Substituir | **Procurar > Substituir** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| Ir para uma linha, tipo ou ficheiro | **Procurar > Ir para** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Ir para a definição | **Procurar > Ir para a definição** | F12 | F12 |
| Ir para a definição do tipo | **Ir para a definição do tipo** | – | – |
| Localizar todas as utilizações | **Procurar > Localizar referências** | Shift+F12 | Shift+F12 |
| Localizar os chamadores | **Localizar chamadores** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Ir para a implementação | **Procurar > Ir para a implementação** | Ctrl+F12 | Cmd+F12 |
| Localizar símbolos derivados | **Procurar > Localizar símbolos derivados** | F6 | F6 |
| Localizar símbolos base | **Procurar > Localizar símbolos base** | Alt+Home | Option+Home |
| Ir para a chaveta correspondente | **Procurar > Ir para a chaveta correspondente** | Ctrl+] | Cmd+] |
| Retroceder, avançar | **Navegar para trás**, **Navegar para a frente** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| Mudar o nome de um símbolo | **Procurar > Renomear** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Definir ou remover um marcador | **Procurar > Alternar marcador** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Ir para o marcador seguinte ou anterior | **Procurar > Marcador seguinte**, **Marcador anterior** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Remover todos os marcadores | **Procurar > Limpar todos os marcadores** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Compilação e depuração {#building-and-debugging}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar a solução | **Compilar > Compilar solução** | Ctrl+Shift+B | Cmd+Shift+B |
| Recompilar a solução | **Compilar > Recompilar solução** | Alt+F8 | Option+F8 |
| Compilar ou recompilar o projeto selecionado | Os comandos do projeto no menu **Compilar** | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Parar uma compilação em curso | **Compilar > Abortar compilação** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Executar, ou continuar após uma paragem | **Depurar > Executar**, **Continuar depuração** | F5 / F5 | F5 / F5 |
| Executar sem o depurador | **Depurar > Executar sem depurador** | Ctrl+F5 | Option+F5 |
| Executar a última compilação | **Depurar > Executar a última compilação** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Parar o programa | **Depurar > Parar processo** | Shift+F5 | Shift+F5 |
| Pausar o programa | **Depurar > Interromper** | Ctrl+Alt+Break | Cmd+Option+Break |
| Anexar a um programa em execução | **Depurar > Anexar ao processo** | Ctrl+Alt+P | Cmd+Option+P |
| Aplicar alterações de código ao programa em execução | **Aplicar alterações do Hot Reload** | Alt+F10 | Option+F10 |
| Passar por cima, entrar, sair | **Depurar > Passar por cima**, **Entrar na função**, **Sair da função** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Entrar numa única chamada da linha | **Entrar numa chamada específica** | Shift+Alt+F11 | Shift+Option+F11 |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | F9 | F9 |
| Executar até à linha do cursor durante a depuração (a partir da 6.0.1) | **Executar até ao cursor** | Ctrl+F10 | Cmd+F10 |
| Executar até à linha do cursor e ignorar os pontos de interrupção | **Forçar execução até ao cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Executar a seguir a instrução de outra linha | **Definir a próxima instrução** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| Voltar à linha que é executada a seguir | **Mostrar a instrução seguinte** | Alt+Num * | Option+Num * |
| Consultar um valor enquanto o programa está parado | **Inspeção rápida** | Shift+F9 | Shift+F9 |
| Enviar código para o [C# ou F# Interactive](interactive.md) | **Editar > Enviar para o C# Interactive**, **Enviar para o F# Interactive** | Alt+Enter | Option+Enter |
| Inspecionar uma expressão | **Depurar > Adicionar expressão de inspeção** | Ctrl+F7 | Cmd+F7 |

A partir da versão 6.0.1, Shift+F10 ou a tecla de menu abre o menu de contexto no painel **Projetos** e nos painéis do depurador. No editor, o menu abre na posição do cursor.

## Janelas e painéis {#windows-and-pads}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar o painel Propriedades | **Ver > Propriedades** | F4 | F4 |
| Mostrar o painel Projetos | **Ver > Projetos** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrar o painel Ferramentas | **Ver > Ferramentas** | Ctrl+Alt+X | Cmd+Option+X |
| Mostrar o painel Saída | **Ver > Saída** | Ctrl+Alt+O | Cmd+Option+O |
| Mostrar o painel Estrutura | **Ver > Estrutura** | Ctrl+Alt+T | Cmd+Option+T |
| Mostrar a Lista de erros | **Ver > Lista de erros** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Mostrar a Lista de tarefas | **Ver > Lista de tarefas** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Mostrar o painel Resultados da pesquisa | **Ver > Ferramentas > Resultados da pesquisa** | – | – |
| Mostrar o painel Marcadores | **Ver > Ferramentas > Marcadores** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Mostrar o painel Testes de unidade | **Ver > Ferramentas > Testes de unidade** | – | – |
| Mostrar o painel Alterações Git | **Ver > Alterações Git** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Abrir o Git Workbench | **Git Workbench** | – | – |
| Mostrar os painéis do depurador: Pontos de interrupção, Pilha de chamadas, Threads | **Ver > Depurar** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Mostrar os painéis do depurador: Módulos carregados, Registos, Desassemblagem | **Ver > Depurar** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Mostrar os painéis do depurador: Processos, Consola | **Ver > Depurar** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Mostrar o terminal | **Ver > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Arrancar outro terminal | **Ver > Novo terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir para o separador seguinte ou anterior | **Janela > Próxima janela**, **Janela anterior** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| Manter aberto um separador de pré-visualização | **Janela > Manter separador aberto** | Ctrl+Alt+Home | Cmd+Option+Home |
| Ecrã inteiro | **Ecrã inteiro** | Alt+Shift+Enter | Option+Shift+Enter |
| Mostrar o código de um desenho Windows Forms | **Ver código** | F7 | F7 |
| Abrir as opções | **Ferramentas > Opções** | – | – |
| Ajuda contextual | **Ajuda > Ajuda contextual** | F1 | F1 |
| Tópicos de ajuda | **Ajuda > Tópicos de ajuda** | Alt+F1 | Option+F1 |

## Esquema SharpDevelop {#sharpdevelop}

Estas são as teclas da 6.0.0.

### Ficheiros {#sd-files}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Criar um ficheiro | **Ficheiro > Novo > Ficheiro** | Ctrl+N | Cmd+N |
| Criar uma solução | **Ficheiro > Novo > Solução** | Ctrl+Shift+N | Cmd+Shift+N |
| Abrir um ficheiro | **Ficheiro > Abrir > Ficheiro** | Ctrl+O | Cmd+O |
| Abrir um projeto ou solução | **Ficheiro > Abrir > Projeto/Solução** | Ctrl+Shift+O | Cmd+Shift+O |
| Guardar | **Ficheiro > Guardar** | Ctrl+S | Cmd+S |
| Guardar tudo | **Ficheiro > Guardar tudo** | Ctrl+Shift+S | Cmd+Shift+S |
| Fechar o ficheiro | **Ficheiro > Fechar > Ficheiro** | Ctrl+F4 | Cmd+F4 |
| Fechar a solução | **Ficheiro > Fechar > Solução** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Carregar novamente o ficheiro do disco | **Ficheiro > Recarregar ficheiro** | Ctrl+Shift+U | Cmd+Shift+U |
| Imprimir | **Ficheiro > Imprimir** | Ctrl+P | Cmd+P |

### Edição {#sd-editing}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Desfazer, refazer | **Editar > Desfazer**, **Editar > Refazer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cortar, copiar, colar | **Editar > Cortar**, **Copiar**, **Colar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Colar do histórico da área de transferência | **Editar > Inserir > Colar do anel da área de transferência** | Ctrl+Shift+V | Cmd+Shift+V |
| Inserir um novo GUID | **Editar > Inserir > Inserir novo GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Selecionar tudo | **Editar > Selecionar tudo** | Ctrl+A | Cmd+A |
| Eliminar a linha | **Eliminar a linha** | Ctrl+D | Cmd+D |
| Envolver a seleção com código | **Editar > Formato > Envolver com** | Ctrl+J | Cmd+J |
| Comentar a seleção | **Editar > Formato > Comentar região** | Ctrl+/ | Cmd+/ |
| Avançar | **Editar > Formato > Avançar** | Ctrl+I | Cmd+I |
| Reformatar | **Editar > Formato > Reformatar** | Ctrl+Shift+I | Cmd+Shift+I |
| Mostrar correções rápidas | A lâmpada | Ctrl+T | Cmd+T |
| Fechar ou expandir o bloco no cursor | **Editar > Dobragem > Alternar dobra** | Ctrl+Shift+M | Cmd+Shift+M |
| Fechar ou expandir todos os blocos | **Editar > Dobragem > Alternar todas as dobras** | Ctrl+Shift+L | Cmd+Shift+L |
| Fechar os corpos dos métodos | **Editar > Dobragem > Mostrar apenas definições** | Ctrl+Shift+P | Cmd+Shift+P |

### Pesquisa e navegação {#sd-search-and-navigation}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Localizar | **Procurar > Localizar** | Ctrl+Shift+F | Cmd+Shift+F |
| Localizar a ocorrência seguinte | **Procurar > Localizar seguinte** | F3 | F3 |
| Substituir | **Procurar > Substituir** | Ctrl+H | Control+H |
| Ir para uma linha, tipo ou ficheiro | **Procurar > Ir para** | Ctrl+G | Cmd+G |
| Ir para a definição | **Procurar > Ir para a definição** | Ctrl+Enter | Cmd+Enter |
| Localizar todas as utilizações | **Procurar > Localizar referências** | F12 | F12 |
| Ir para a implementação | **Procurar > Ir para a implementação** | Ctrl+F12 | Cmd+F12 |
| Localizar símbolos derivados | **Procurar > Localizar símbolos derivados** | F6 | F6 |
| Localizar símbolos base | **Procurar > Localizar símbolos base** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| Ir para a chaveta correspondente | **Procurar > Ir para a chaveta correspondente** | Ctrl+B | Cmd+B |
| Mudar o nome de um símbolo | **Procurar > Renomear** | Ctrl+R | Cmd+R |
| Definir ou remover um marcador | **Procurar > Alternar marcador** | Ctrl+M | Control+M |
| Ir para o marcador seguinte ou anterior | **Procurar > Marcador seguinte**, **Marcador anterior** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Compilação e depuração {#sd-building-and-debugging}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar a solução | **Compilar > Compilar solução** | F8 | F8 |
| Recompilar a solução | **Compilar > Recompilar solução** | Alt+F8 | Option+F8 |
| Compilar ou recompilar o projeto selecionado | Os comandos do projeto no menu **Compilar** | F9 / Alt+F9 | F9 / Option+F9 |
| Parar uma compilação em curso | **Compilar > Abortar compilação** | Pause | Pause |
| Executar, ou continuar após uma paragem | **Depurar > Executar**, **Continuar depuração** | F5 / F5 | F5 / F5 |
| Executar sem o depurador | **Depurar > Executar sem depurador** | Ctrl+F5 | Control+F5 |
| Executar a última compilação | **Depurar > Executar a última compilação** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Parar o programa | **Depurar > Parar processo** | Shift+F5 | Shift+F5 |
| Passar por cima, entrar, sair | **Depurar > Passar por cima**, **Entrar na função**, **Sair da função** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Entrar numa única chamada da linha | **Entrar numa chamada específica** | Shift+Alt+F11 | Shift+Option+F11 |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | F7 | F7 |
| Executar até à linha do cursor durante a depuração (a partir da 6.0.1) | **Executar até ao cursor** | Ctrl+F10 | Cmd+F10 |
| Executar até à linha do cursor e ignorar os pontos de interrupção | **Forçar execução até ao cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Consultar um valor enquanto o programa está parado | **Inspeção rápida** | Shift+F9 | Shift+F9 |
| Enviar código para o [C# ou F# Interactive](interactive.md) | **Editar > Enviar para o C# Interactive**, **Enviar para o F# Interactive** | Alt+Enter | Option+Enter |
| Inspecionar uma expressão | **Depurar > Adicionar expressão de inspeção** | Ctrl+F7 | Cmd+F7 |

### Janelas e painéis {#sd-windows-and-pads}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar o painel Propriedades | **Ver > Propriedades** | F4 | F4 |
| Mostrar o terminal | **Ver > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Arrancar outro terminal | **Ver > Novo terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir para o separador seguinte ou anterior | **Janela > Próxima janela**, **Janela anterior** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| Manter aberto um separador de pré-visualização | **Janela > Manter separador aberto** | Ctrl+Alt+Home | Cmd+Option+Home |
| Ajuda contextual | **Ajuda > Ajuda contextual** | F1 | F1 |
| Tópicos de ajuda | **Ajuda > Tópicos de ajuda** | Alt+F1 | Option+F1 |

## Esquema Rider {#rider}

Só são apresentados os comandos que têm uma tecla neste esquema.

### Ficheiros {#rider-files}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Criar um ficheiro | **Ficheiro > Novo > Ficheiro** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Abrir um ficheiro | **Ficheiro > Abrir > Ficheiro** | Ctrl+O | Cmd+O |
| Abrir um projeto ou solução | **Ficheiro > Abrir > Projeto/Solução** | Ctrl+Shift+O | Cmd+Shift+O |
| Guardar | **Ficheiro > Guardar** | Ctrl+S | Cmd+S |
| Guardar tudo | **Ficheiro > Guardar tudo** | Ctrl+Shift+S | Cmd+Shift+S |
| Fechar o ficheiro | **Ficheiro > Fechar > Ficheiro** | Ctrl+F4 | Cmd+F4 |
| Fechar a solução | **Ficheiro > Fechar > Solução** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Imprimir | **Ficheiro > Imprimir** | Ctrl+P | Cmd+P |

### Edição {#rider-editing}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Desfazer, refazer | **Editar > Desfazer**, **Editar > Refazer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cortar, copiar, colar | **Editar > Cortar**, **Copiar**, **Colar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Colar do histórico da área de transferência | **Editar > Inserir > Colar do anel da área de transferência** | Ctrl+Shift+V | Cmd+Shift+V |
| Inserir um novo GUID | **Editar > Inserir > Inserir novo GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Selecionar tudo | **Editar > Selecionar tudo** | Ctrl+A | Cmd+A |
| Envolver a seleção com código | **Editar > Formato > Envolver com** | Ctrl+Alt+T | Cmd+Option+T |
| Comentar a seleção | **Editar > Formato > Comentar região** | Ctrl+/ | Cmd+/ |
| Avançar | **Editar > Formato > Avançar** | Ctrl+Alt+I | Cmd+Option+I |
| Reformatar | **Editar > Formato > Reformatar** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrar correções rápidas | A lâmpada | Alt+Enter | Option+Enter |
| Fechar ou expandir o bloco no cursor | **Editar > Dobragem > Alternar dobra** | Ctrl+. | Cmd+. |
| Fechar ou expandir todos os blocos | **Editar > Dobragem > Alternar todas as dobras** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| Fechar os corpos dos métodos | **Editar > Dobragem > Mostrar apenas definições** | Ctrl+Shift+P | Cmd+Shift+P |

### Pesquisa e navegação {#rider-search-and-navigation}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Localizar | **Procurar > Localizar** | Ctrl+Shift+F | Cmd+Shift+F |
| Localizar a ocorrência seguinte | **Procurar > Localizar seguinte** | F3 | F3 |
| Substituir | **Procurar > Substituir** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| Ir para uma linha, tipo ou ficheiro | **Procurar > Ir para** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| Ir para a definição | **Procurar > Ir para a definição** | Ctrl+B | Cmd+B |
| Ir para a definição do tipo | **Ir para a definição do tipo** | Ctrl+Shift+B | Cmd+Shift+B |
| Localizar todas as utilizações | **Procurar > Localizar referências** | Alt+F7 | Option+F7 |
| Ir para a implementação | **Procurar > Ir para a implementação** | Ctrl+Alt+B | Cmd+Option+B |
| Localizar símbolos derivados | **Procurar > Localizar símbolos derivados** | F6 | F6 |
| Localizar símbolos base | **Procurar > Localizar símbolos base** | Ctrl+U | Cmd+U |
| Ir para a chaveta correspondente | **Procurar > Ir para a chaveta correspondente** | Ctrl+Shift+M | Cmd+Shift+M |
| Retroceder, avançar | **Navegar para trás**, **Navegar para a frente** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Mudar o nome de um símbolo | **Procurar > Renomear** | Shift+F6 | Shift+F6 |
| Definir ou remover um marcador | **Procurar > Alternar marcador** | F11 | F11 |

### Compilação e depuração {#rider-building-and-debugging}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar a solução | **Compilar > Compilar solução** | Ctrl+F9 | Cmd+F9 |
| Parar uma compilação em curso | **Compilar > Abortar compilação** | Pause | Pause |
| Executar, ou continuar após uma paragem | **Depurar > Executar**, **Continuar depuração** | Shift+F9 / F9 | Shift+F9 / F9 |
| Executar sem o depurador | **Depurar > Executar sem depurador** | Shift+F10 | Shift+F10 |
| Executar a última compilação | **Depurar > Executar a última compilação** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Parar o programa | **Depurar > Parar processo** | Ctrl+F2 | Cmd+F2 |
| Anexar a um programa em execução | **Depurar > Anexar ao processo** | Ctrl+Alt+F5 | – |
| Passar por cima, entrar, sair | **Depurar > Passar por cima**, **Entrar na função**, **Sair da função** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| Entrar numa única chamada da linha | **Entrar numa chamada específica** | Shift+F7 | Shift+F7 |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | Ctrl+F8 | Cmd+F8 |
| Executar até à linha do cursor durante a depuração (a partir da 6.0.1) | **Executar até ao cursor** | Alt+F9 | Option+F9 |
| Executar até à linha do cursor e ignorar os pontos de interrupção | **Forçar execução até ao cursor** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Consultar um valor enquanto o programa está parado | **Inspeção rápida** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Enviar código para o [C# ou F# Interactive](interactive.md) | **Editar > Enviar para o C# Interactive**, **Enviar para o F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Inspecionar uma expressão | **Depurar > Adicionar expressão de inspeção** | Ctrl+F7 | Cmd+F7 |

### Janelas e painéis {#rider-windows-and-pads}

| Para fazer isto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar o painel Propriedades | **Ver > Propriedades** | F4 | F4 |
| Mostrar o painel Projetos | **Ver > Projetos** | Alt+1 | Cmd+1 |
| Mostrar o painel Saída | **Ver > Saída** | Alt+4 | Cmd+4 |
| Mostrar o painel Estrutura | **Ver > Estrutura** | Alt+7 | Cmd+7 |
| Mostrar a Lista de erros | **Ver > Lista de erros** | Alt+6 | Cmd+6 |
| Mostrar o painel Resultados da pesquisa | **Ver > Ferramentas > Resultados da pesquisa** | Alt+3 | Cmd+3 |
| Mostrar o painel Marcadores | **Ver > Ferramentas > Marcadores** | Shift+F11 | Shift+F11 |
| Mostrar o painel Testes de unidade | **Ver > Ferramentas > Testes de unidade** | Alt+Shift+8 | Cmd+Shift+8 |
| Mostrar o painel Alterações Git | **Ver > Alterações Git** | Alt+0 | Cmd+0 |
| Abrir o Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Mostrar os painéis do depurador: Pontos de interrupção, Pilha de chamadas, Threads | **Ver > Depurar** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| Mostrar o terminal | **Ver > Terminal** | Alt+F12 | Option+F12 |
| Arrancar outro terminal | **Ver > Novo terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir para o separador seguinte ou anterior | **Janela > Próxima janela**, **Janela anterior** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| Manter aberto um separador de pré-visualização | **Janela > Manter separador aberto** | Ctrl+Alt+Home | Cmd+Option+Home |
| Abrir as opções | **Ferramentas > Opções** | Ctrl+Alt+S | Cmd+Option+S |
| Ajuda contextual | **Ajuda > Ajuda contextual** | F1 | F1 |
| Tópicos de ajuda | **Ajuda > Tópicos de ajuda** | Alt+F1 | Option+F1 |

## macOS {#macos}

Nas tabelas, a coluna macOS nomeia as teclas como num Mac. A tecla Control funciona onde a tecla Command funciona; por isso, uma tecla cuja combinação com Command o macOS reserva para si aparece com Control.

- As teclas F controlam o Mac até manter Fn premida ou ativar **Usar as teclas F1, F2, etc. como teclas de função padrão** nas definições de teclado do macOS.
- O macOS mostra a secretária com F11. Altere essa tecla nas definições de teclado ou atribua outra tecla ao comando.
- O teclado de um Mac não tem tecla Pause nem Break.

## Linux {#linux}

O Linux tem as mesmas teclas que o Windows. O ambiente de trabalho pode capturar uma tecla antes de o OpenDevelop a receber. Por exemplo, no Ubuntu, Ctrl+Alt+T abre um terminal, Ctrl+Alt+L pode bloquear o ecrã, Ctrl+Alt+F10 não chega, Ctrl+Alt+Left e Ctrl+Alt+Right podem mudar de área de trabalho, e Alt+F7, Alt+F8 e Alt+F10 movem, redimensionam e maximizam janelas. Atribua outra tecla ao comando em **Ferramentas > Opções > Geral > Teclado**, ou altere a tecla do ambiente de trabalho.

## Windows {#windows}

AltGr com uma letra escreve sempre o respetivo carácter. Para um atalho com Ctrl+Alt, use a tecla Alt do lado esquerdo.
