---
description: Depure um programa .NET no OpenDevelop. Pontos de interrupção, execução passo a passo, variáveis, inspeções, anexação a um processo e perfis de arranque, com os atalhos.
---

# Depuração

Esta página utiliza um pequeno programa. Para acompanhar, crie uma aplicação de consola como em [O seu primeiro projeto](first-project.md) e substitua o conteúdo de `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Aprender C#](walkthroughs/learn-csharp.md), [O seu primeiro programa de consola](walkthroughs/first-console-program.md), [Escrever um programa em TypeScript](walkthroughs/first-node-program.md), [Depuração avançada](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Parar numa linha {#stop-at-a-line}

1. Clique na margem à esquerda de `total += i;`, ou ponha o cursor na linha e prima F9. Uma marca vermelha mostra o ponto de interrupção.
2. Prima F5. O programa arranca e para antes de executar essa linha.
3. Veja o painel **Variáveis locais**: `total` é 0 e `i` é 1.
   ![O programa está parado no ponto de interrupção e o painel mostra as variáveis](../../manual/images/debugging.png)

4. Prima F10 para executar a linha. `total` passa a 1.
5. Prima F5 para continuar até o ponto de interrupção ser atingido de novo, ou Shift+F5 para terminar o programa.

## Comandos {#commands}

| Para fazer isto | Comando | Atalho |
|---|---|---|
| Iniciar no depurador | **Depurar > Executar** | F5 |
| Iniciar sem o depurador | **Depurar > Executar sem depurador** | Ctrl+F5 (Alt+F5 no macOS) |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | F9 |
| Executar a linha | **Depurar > Passar por cima** | F10 |
| Entrar no método que a linha chama | **Depurar > Entrar na função** | F11 |
| Terminar o método e parar em quem o chamou | **Depurar > Sair da função** | Shift+F11 |
| Executar até ao ponto de interrupção seguinte | **Depurar > Continuar depuração** | F5 |
| Parar um programa em execução no ponto em que está | **Depurar > Interromper** | |
| Terminar o programa | **Depurar > Parar processo** | Shift+F5 |
| Terminar a depuração e deixar o programa continuar | **Depurar > Desanexar** | |

Enquanto o programa está parado, o menu de contexto do editor também tem **Executar até ao cursor** e **Definir a próxima instrução**.

A partir da versão 6.0.1, Ctrl+F10 (Cmd+F10 no macOS) executa até à linha do cursor durante a depuração. Também a partir da 6.0.1, os documentos em janelas próprias e os grupos de separadores permanecem onde estão quando a depuração começa ou termina, e o teclado volta para o documento.

## Pontos de interrupção que fazem mais {#breakpoints-that-do-more}

Clique com o botão direito num ponto de interrupção para alterar quando para:

- **Condicional**: só se uma expressão for verdadeira, por exemplo `i == 2`.
- **Contagem de passagens**: só quando a linha tiver sido atingida um certo número de vezes. Escreva `5`, `>=5`, ou `%3` para cada terceira vez.
- **Registo**: não para, mas escreve uma mensagem na saída.

O painel **Pontos de interrupção** lista todos os pontos de interrupção. Aí pode desativar um sem o perder.

## Observar o programa {#look-at-the-program}

Estes painéis estão no menu **Ver > Depurar**:

| Painel | Mostra |
|---|---|
| **Variáveis locais** | As variáveis do método atual |
| **Inspeção** | As expressões que introduz |
| **Pilha de chamadas** | As chamadas que levaram à linha atual; faça duplo clique numa para ir para ela |
| **Threads** | Os threads do programa |
| **Consola** | Avalia uma expressão que escreve |
| **Módulos carregados** | As assemblagens que estão carregadas |

## Escolher o que F5 inicia {#choose-what-f5-starts}

F5 inicia o projeto de arranque, que define com **Projeto > Definir como projeto de arranque**. A lista na barra de ferramentas Depurar tem os perfis do respetivo `Properties/launchSettings.json`, que definem argumentos, variáveis de ambiente e URLs. Num projeto que tem várias plataformas de destino, a lista também decide qual é executada.

Uma pasta que [abre sem uma solução](projects.md#open-a-folder) pode ser depurada através do respetivo `.vscode/launch.json`. Experimentei uma configuração `node`: o botão **Executar** da barra de ferramentas iniciou o programa com os seus `args`, e este parou num ponto de interrupção. Isto precisa do Node.js. Não foram experimentados outros tipos de configuração.

## Depurar algo que já está a ser executado {#debug-something-that-already-runs}

**Depurar > Anexar ao processo** liga o depurador a um programa .NET em execução. **Depurar > Depurar executável** inicia um programa que não faz parte da solução. Também pode anexar o depurador enquanto já está a depurar um programa.

Para terminar a depuração, escolha uma destas opções:

| Comando | Um programa ao qual anexou o depurador | Um programa que o OpenDevelop iniciou |
|---|---|---|
| **Depurar > Parar processo** | Continua | Termina |
| **Depurar > Desanexar** | Continua | Continua |

Ambos atuam sobre todos os programas que está a depurar. Um programa anexado também continua quando fecha o OpenDevelop. Experimentei os dois comandos em macOS com aplicações de consola, não em Windows nem em Linux, e não experimentei fechar o OpenDevelop.

**Depurar > Reanexar ao processo** volta a anexar o depurador ao último programa, mesmo que este tenha sido reiniciado entretanto. Experimentei-o com uma aplicação de consola em macOS.

## Depurar vários programas {#debug-several-programs}

O depurador pode depurar mais do que um programa de cada vez, por exemplo vários [projetos de arranque](projects.md#the-startup-project), os serviços de uma aplicação [Aspire](aspire.md), ou um processo ao qual anexa o depurador durante a depuração. Quando um programa para, os outros também são colocados em pausa, e **Continuar** retoma-os a todos. Para deixar os outros continuar, desmarque **Interromper todos os programas quando um deles parar** em **Ferramentas > Opções > Depuração**. Não experimentei esta pausa.

Os painéis do depurador, **Continuar** e os comandos de execução passo a passo seguem um único programa. Para o escolher, utilize a lista de processos na barra de ferramentas Depurar, ou faça duplo clique nele na janela **Processos**. Se outro programa parar enquanto observa um que está parado, o IDE mostra-o depois de continuar.

**Parar** termina a depuração de todos. Aqueles aos quais anexou o depurador continuam.

Experimentei dois projetos de arranque e dois serviços de uma aplicação Aspire em macOS com Apple silicon, através da automatização do IDE: ambos os programas apareceram na lista, foi possível escolher cada um deles e **Parar** terminou-os. Também anexei o depurador a um segundo programa: **Parar** terminou o que tinha sido iniciado, e o anexado continuou. Não experimentei o caso em que outro programa para enquanto se observa um.

## Entrar num pacote {#step-into-a-package}

O depurador pode abrir o código-fonte de um pacote NuGet através do SourceLink, quando o pacote regista onde está o código-fonte. Este é transferido quando entra no pacote ou seleciona uma das suas molduras da pilha. Não experimentei isto.

## Depurar código sem código-fonte {#decompiled-code}

Pode depurar uma biblioteca sem o código-fonte. O OpenDevelop descompila-a para C#.

1. Coloque o programa em pausa, por exemplo num ponto de interrupção.
2. A janela **Pilha de chamadas** omite as molduras das bibliotecas. Clique nela com o botão direito e escolha **Mostrar código externo**. A moldura descompilada em que o programa parou está sempre na lista.
3. Faça duplo clique numa moldura da biblioteca. O ficheiro descompilado abre-se na instrução que está a ser executada.
4. Defina pontos de interrupção nesse ficheiro, observe as variáveis locais ou avance passo a passo.

O separador tem um cadeado e **[descompilado]** a seguir ao nome, e a biblioteca aparece no painel **Projetos**. Pode ler o código, mas não alterá-lo. Os pontos de interrupção também são atingidos quando inicia o programa de novo. Quando o depurador encontra os símbolos e o código-fonte originais da biblioteca, mostra-os e não descompila.

Também pode clicar com o botão direito numa biblioteca na janela **Módulos carregados** e escolher **Abrir código descompilado**. Consulte [Ler uma assemblagem sem o código-fonte](assemblies.md).

**Entrar na função** só entra no código de uma biblioteca quando **Utilizar a funcionalidade 'Apenas o meu código' na execução passo a passo** está desativada em **Ferramentas > Opções > Depuração**. Está ativada por predefinição e, nesse caso, **Entrar na função** fica no seu próprio código. Com a opção desativada, o depurador também para em pequenos métodos auxiliares do .NET; **Sair da função** leva-o de volta.

Uma biblioteca grande demora na primeira utilização: a biblioteca principal do .NET demorou 20 a 25 segundos no meu computador e mais de dois minutos numa máquina virtual lenta. A barra de estado mostra o progresso, e **Cancelar** interrompe-o. O código fica então indisponível até iniciar a depuração de novo.

Se não se abrir nenhum código:

- **Descompilar código sem símbolos durante a depuração** pode estar desativada em **Ferramentas > Opções > Descompilador**. Nesse caso, a barra de estado indica-o.
- Algumas bibliotecas não têm entrada no diretório de depuração, e o OpenDevelop não consegue criar símbolos para elas. O painel **Saída** indica-o.

Experimentei isto em macOS e Linux, e os programadores experimentaram-no em Windows, com bibliotecas do .NET e com Newtonsoft.Json.

## Depurar C# e C++ em conjunto {#native-code}

Em Windows x64, uma sessão de depuração pode abranger um programa C# e as bibliotecas C++ que este chama.

1. Compile a biblioteca C++ com informações de depuração e conserve o respetivo ficheiro `.pdb`.
2. Abra as opções do projeto C# com **Projeto > Opções do projeto**. Na página **Depurar**, selecione **Depurar também o código nativo (C++, no Windows x64)**. Está desativada por predefinição.
3. Defina pontos de interrupção nos ficheiros `.cs` e `.cpp` e prima F5.

A janela **Pilha de chamadas** mostra então as chamadas de ambas as linguagens numa única lista. As variáveis locais e os parâmetros das funções C++ são mostrados com as suas estruturas, e **Entrar na função**, **Passar por cima** e **Sair da função** passam de C# para C++ e vice-versa.

A opção é a propriedade `EnableUnmanagedDebugging` do projeto. Para a ativar apenas num perfil de arranque, escreva o seguinte em `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

O que não faz:

- Só funciona em Windows x64. Noutros sistemas, só é depurado o código C#.
- Destina-se a programas que inicia com F5 e não a **Anexar ao processo**.
- Pode ver os valores das variáveis C++, mas não alterá-los. Uma inspeção só pode indicar variáveis, membros e elementos, por exemplo `a.b->c[1]`.
- Um ponto de interrupção em código C++ não pode ter uma condição.
- O Hot Reload está desativado. A saída **Depurar** indica-o.
- O programa termina quando para a depuração. Não é possível desanexar o depurador dele.
- O código C++ sem símbolos não tem código-fonte onde parar.

As bibliotecas C++/CLI, compiladas com `/clr`, não precisam da opção: o seu código gerido é depurado como C#.

Os programadores experimentaram isto no IDE em Windows x64, com uma versão de teste da 6.0.0 e o depurador que a acompanha. Eu não o experimentei.

Para abrir e compilar também a biblioteca C++ no OpenDevelop, consulte [Projetos C++](cpp-projects.md).

## Alterar código durante a execução {#change-code-while-it-runs}

**Depurar > Iniciar o Hot Reload** inicia o programa com Hot Reload, se o tipo de projeto o suportar. Edite o código e depois escolha **Depurar > Aplicar alterações do Hot Reload**. Em **Ferramentas > Opções > Depuração > Geral** pode fazer com que as alterações sejam aplicadas sempre que guarda. O Hot Reload está desativado enquanto [depura também código C++](#native-code).

O Hot Reload de C# também funciona depois de **Depurar > Anexar ao processo**, se o programa tiver sido iniciado com a variável de ambiente `DOTNET_MODIFIABLE_ASSEMBLIES=debug` e for a compilação que está na pasta de saída do seu projeto. Experimentei-o em macOS com uma aplicação de consola: foi aplicada uma alteração que não estava guardada. Não foi executado em Linux. Quando o programa não pode receber edições, por exemplo porque falta a variável, a saída **Depurar** tem uma linha que começa por “No Hot Reload:” e indica o motivo. Para contentores, consulte [Gestor de contentores](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Mais janelas e comandos {#more-debugger-windows}

Experimentei esta parte numa versão de teste da 6.0.0 em macOS com Apple silicon, com uma pequena aplicação de consola, através da automatização do IDE. O que não experimentei está assinalado. Os testes do próprio projeto para estas funcionalidades são executados em Windows e macOS. Em Linux só é verificada a depuração básica.

**Mais janelas.** **Automáticas**, **Pilhas paralelas**, **Memória**, **Registos** e **Desassemblagem** são novas. **Inspeção rápida** (Shift+F9) avalia uma expressão e acompanha-a durante a execução passo a passo. Na janela **Threads** pode congelar threads, mudar de thread e assinalar os que quer voltar a encontrar; não experimentei os sinais.

- **Tarefas** lista as tarefas não terminadas do programa: os métodos `async` que esperam num `await` e as tarefas que um thread está a executar. A lista na parte superior de **Pilhas paralelas** alterna entre threads e tarefas.
- **Inspeção paralela** mostra os valores das suas expressões em cada chamada do método atual, em todos os threads.
- **Explorador de rastreio de pilha** recebe um rastreio de pilha que cola, por exemplo de um registo. Faça duplo clique numa linha para ir para o respetivo código na solução aberta. Um caminho de outro computador é associado pelo nome do ficheiro.
- **Árvore visual dinâmica** e **Explorador de propriedades dinâmicas** mostram os elementos de um programa WPF em execução e as suas propriedades. Inicie o programa com Hot Reload. **Selecionar elemento** permite clicar num elemento do programa para o encontrar na árvore, e aí pode alterar um valor local. Enquanto o programa está em pausa, não mostram nada de novo. Não experimentei estas duas janelas.

  A partir da 6.0.1, quando aponta para o distintivo do Hot Reload na barra de título do programa em execução, este mostra dois botões para elas. **Árvore visual dinâmica** traz o IDE para a frente com essa janela, e **Selecionar elemento** inicia ou termina a seleção de um elemento.

A janela **Registos** também tem os registos vetoriais e os registos de controlo de vírgula flutuante: `V0` a `V31` em ARM64 e `XMM0` a `XMM15` em x64. Um programa x86 de 32 bits não tem nenhum. Só aparecem enquanto está selecionada a moldura superior da pilha de chamadas. A descrição de um registo vetorial interpreta-o como valores double, float e inteiros. Vi `V0` a `V31` em macOS com Apple silicon; x64 não foi experimentado.

**Programas de consola no Terminal.** Um programa de consola que está a depurar é executado no painel **Terminal**, onde pode escrever a respetiva entrada. O painel fica à frente durante a depuração e depois de o programa terminar. Para ter a saída do programa na saída **Depurar**, desative **Executar programas de consola na janela Terminal, que recebe a entrada deles** em **Ferramentas > Opções > Depuração**. Se não tiver sido possível iniciar o programa, é a saída **Depurar** que passa para a frente, com o motivo. Não experimentei um programa que não pode ser iniciado.

No macOS e no Linux, um programa de consola que inicia sem o depurador (Ctrl+F5, no macOS Alt+F5) também é executado no painel **Terminal**, segundo a mesma opção. No Windows, mantém a sua própria janela de consola. **Parar processo** (Shift+F5) não está disponível para um programa assim: prima Ctrl+C no respetivo separador ou feche o separador.

**Alterar um valor.** Na janela **Variáveis locais**, dê um novo valor a uma variável local. Aí também pode alterar os membros e os elementos de matriz de um valor expandido. Não foi experimentado alterá-los em **Inspeção**, em **Inspeção rápida** e na descrição.

**Procurar um valor.** **Variáveis locais**, **Automáticas** e **Inspeção** têm uma barra de pesquisa que procura um nome, um valor ou um tipo, também dentro de valores expandidos. Está oculta até a querer: prima Ctrl+F (Cmd+F no macOS) no painel, ou clique com o botão direito ao lado das linhas e escolha **Localizar** no menu. Escape fecha-a e volta a mostrar todos os valores. **Mostrar valores em hexadecimal**, no menu de contexto de um valor, altera a forma como todos os números são mostrados.

**Coleções.** O visualizador de uma lista ou matriz mostra uma linha para cada item e uma coluna para cada um dos seus membros. Pode filtrar e ordenar as linhas e exportá-las para um ficheiro CSV. Não experimentei isto.

**Pontos de interrupção que fazem mais.** Clique com o botão direito num ponto de interrupção para o tornar **Temporário**, de modo a ser removido assim que parar o programa, para o limitar a um thread ou processo com **Filtro**, ou para o fazer **Aguardar** por outro ponto de interrupção. Dê **Etiquetas** aos pontos de interrupção para os agrupar na janela **Pontos de interrupção**. A caixa de verificação de um grupo ativa ou desativa todos os seus pontos de interrupção. **Exportar pontos de interrupção** e **Importar pontos de interrupção** guardam-nos num ficheiro e voltam a lê-los. Não experimentei **Filtro** nem **Aguardar**.

**Avançar pelo programa.** **Forçar execução até ao cursor** vai até à linha do cursor e ignora os pontos de interrupção pelo caminho. **Mostrar a instrução seguinte** volta à instrução que será executada a seguir, depois de ter visto outro código. A barra de ferramentas **Depurar** lista os threads e as molduras da pilha enquanto o programa está em pausa. Só experimentei a primeira destas três coisas.

**Uma segunda instância.** **Depurar > Iniciar nova instância**, no menu de contexto de um projeto, inicia-o mais uma vez, a par dos programas que já está a depurar.

**Geradores de código-fonte.** Um projeto de gerador ou de analisador com um perfil de arranque `DebugRoslynComponent` inicia-se com F5, e os pontos de interrupção nele são atingidos. Não experimentei isto.

**Pontos de interrupção e execução passo a passo.** Um ponto de interrupção de função para num método pelo nome: **Depurar > Novo ponto de interrupção de função**. Um ponto de instantâneo regista as variáveis sem parar o programa, na janela **Instantâneos**. **Depurar > Entrar numa chamada específica** lista as chamadas da linha, e escolhe aquela em que quer entrar. **Run to Click** mostra uma seta ao lado de uma linha enquanto o programa está em pausa, e um clique executa até essa linha. A opção que mantém os outros threads suspensos durante a execução passo a passo não foi experimentada.

**No editor.** Enquanto o programa está em pausa, os valores das variáveis aparecem em pequenos balões coloridos a seguir às linhas que as utilizam: azul-acinzentado para um valor, laranja para um que mudou desde a última paragem e verde-claro para o tempo que um passo demorou. Um valor que não cabe na largura do editor é encurtado ou omitido, por isso um editor mais largo mostra mais. Para desativar os valores, desmarque **Mostrar os valores das variáveis no fim das linhas durante a depuração** em **Ferramentas > Opções > Depuração**.

As PerfTips mostram quanto tempo demorou um passo, e uma sugestão de dados pode ser afixada à sua linha. As cadeias JSON têm um visualizador que as mostra em árvore. Os visualizadores de HTML e de imagens não foram experimentados.

**Exceções.** Quando uma exceção para o programa, um cartão por baixo da linha mostra o tipo e a mensagem, em vez de uma caixa de diálogo.

**Bibliotecas.** O depurador procura os símbolos originais de uma biblioteca nas suas pastas de símbolos e, se o ativar, em servidores de símbolos. Mostra o código-fonte original antes de recorrer à [descompilação](#decompiled-code). Experimentei isto com Newtonsoft.Json. O código-fonte incorporado num PDB também é mostrado; isso não foi experimentado.

**Imagens de memória.** **Depurar > Depurar despejo de memória** abre um ficheiro de imagem, para que possa ler os respetivos threads, pilhas e variáveis. A imagem tem de vir do mesmo sistema operativo e da mesma arquitetura que o IDE. Abri uma imagem que o runtime .NET escreveu quando um programa falhou (`DOTNET_DbgEnableMiniDump=1`) e outra que guardei num ponto de interrupção com **Depurar > Guardar despejo como**.

**Apenas o meu código.** A opção em **Ferramentas > Opções > Depuração** está inicialmente ativada. Com a opção desativada, **Entrar na função** entra [nas bibliotecas](#decompiled-code).

## Se um ponto de interrupção não for atingido {#if-a-breakpoint-is-not-hit}

- Compile a configuração Debug. O código Release é otimizado, pelo que uma linha pode já não existir por si só.
- Compile de novo se o código tiver mudado desde a última compilação.
