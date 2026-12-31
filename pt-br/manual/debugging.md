---
description: Depure um programa .NET no OpenDevelop. Pontos de interrupção, execução passo a passo, variáveis, inspeções, anexação a um processo e perfis de inicialização, com os atalhos.
---

# Depuração

Esta página usa um pequeno programa. Para acompanhar, crie um aplicativo de console como em [Seu primeiro projeto](first-project.md) e
substitua o conteúdo de `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Aprender C#](walkthroughs/learn-csharp.md), [Seu primeiro programa de console](walkthroughs/first-console-program.md), [Escrever um programa em TypeScript](walkthroughs/first-node-program.md), [Depuração avançada](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Parar em uma linha {#stop-at-a-line}

1. Clique na margem à esquerda de `total += i;`, ou coloque o cursor na linha e pressione F9. Uma marca vermelha mostra o ponto de interrupção.
2. Pressione F5. O programa é iniciado e para antes de executar essa linha.
3. Veja o painel **Variáveis Locais**: `total` é 0 e `i` é 1.
   ![O programa está parado no ponto de interrupção, e o painel mostra as variáveis](../../manual/images/debugging.png)

4. Pressione F10 para executar a linha. `total` passa a ser 1.
5. Pressione F5 para continuar até que o ponto de interrupção seja atingido de novo, ou Shift+F5 para encerrar o programa.

## Comandos {#commands}

| Para fazer isto | Comando | Atalho |
|---|---|---|
| Iniciar no depurador | **Depurar > Executar** | F5 |
| Iniciar sem o depurador | **Depurar > Executar sem depuração** | Ctrl+F5 (Alt+F5 no macOS) |
| Definir ou remover um ponto de interrupção | **Depurar > Alternar ponto de interrupção** | F9 |
| Executar a linha | **Depurar > Contornar** | F10 |
| Entrar no método que ela chama | **Depurar > Intervir** | F11 |
| Terminar o método e parar em quem o chamou | **Depurar > Sair** | Shift+F11 |
| Executar até o próximo ponto de interrupção | **Depurar > Continuar depuração** | F5 |
| Parar um programa em execução onde ele estiver | **Depurar > Interromper** | |
| Encerrar o programa | **Depurar > Parar processo** | Shift+F5 |
| Encerrar a depuração e deixar o programa continuar | **Depurar > Desanexar** | |

Enquanto o programa está parado, o menu de contexto do editor também tem **Executar até o cursor** e **Definir a próxima instrução**.

A partir da versão 6.0.1, Ctrl+F10 (Cmd+F10 no macOS) executa até a linha do cursor durante a depuração. Também a partir da 6.0.1, os documentos em janelas próprias e os grupos de guias permanecem onde estão quando a depuração começa ou termina, e o teclado volta para o documento.

## Pontos de interrupção que fazem mais {#breakpoints-that-do-more}

Clique com o botão direito em um ponto de interrupção para alterar quando ele para:

- **Condicional**: somente se uma expressão for verdadeira, como `i == 2`.
- **Contagem de Ocorrências**: somente quando a linha tiver sido atingida um número de vezes. Escreva `5`, `>=5` ou `%3` para uma a cada três vezes.
- **Log**: não para, mas escreve uma mensagem na saída.

O painel **Pontos de interrupção** lista todos os pontos de interrupção. Ali você pode desabilitar um sem perdê-lo.

## Examinar o programa {#look-at-the-program}

Estes painéis estão no menu **Exibir > Depurar**:

| Painel | Mostra |
|---|---|
| **Variáveis Locais** | As variáveis do método atual |
| **Inspeção** | As expressões que você digita |
| **Pilha de chamadas** | As chamadas que levaram à linha atual; clique duas vezes em uma para ir até ela |
| **Threads** | Os threads do programa |
| **Console** | Avalia uma expressão que você digita |
| **Módulos carregados** | Os assemblies que estão carregados |

## Escolher o que F5 inicia {#choose-what-f5-starts}

F5 inicia o projeto de inicialização, que você define com **Projeto > Definir como projeto de inicialização**. A lista na barra de ferramentas Depurar tem os
perfis do `Properties/launchSettings.json` dele, que definem argumentos, variáveis de ambiente e URLs. Em um projeto que
tem várias plataformas de destino, ela também decide qual delas é executada.

Uma pasta que você [abre sem uma solução](projects.md#open-a-folder) pode ser depurada por meio do
`.vscode/launch.json` dela. Testei uma configuração `node`: o botão **Executar** da barra de ferramentas iniciou o programa com seus `args`
e parou em um ponto de interrupção. Isso precisa do Node.js. Outros tipos de configuração não foram testados.

## Depurar algo que já está em execução {#debug-something-that-already-runs}

**Depurar > Anexar ao processo** conecta o depurador a um programa .NET em execução. **Depurar > Depurar executável** inicia um programa
que não faz parte da solução. Você também pode anexar o depurador enquanto já depura um programa.

Para encerrar a depuração, escolha um destes comandos:

| Comando | Um programa ao qual você se anexou | Um programa que o OpenDevelop iniciou |
|---|---|---|
| **Depurar > Parar processo** | Continua em execução | É encerrado |
| **Depurar > Desanexar** | Continua em execução | Continua em execução |

Os dois agem sobre todos os programas que você depura. Um programa anexado também continua em execução quando você fecha o OpenDevelop. Testei os dois comandos no macOS com
aplicativos de console, não no Windows nem no Linux, e não testei fechar o OpenDevelop.

**Depurar > Reanexar ao processo** anexa de novo o depurador ao último programa, também quando ele foi iniciado outra vez nesse meio-tempo. Testei isso com um
aplicativo de console no macOS.

## Depurar vários programas {#debug-several-programs}

O depurador pode depurar mais de um programa ao mesmo tempo, por exemplo vários [projetos de inicialização](projects.md#the-startup-project),
os serviços de um aplicativo do [Aspire](aspire.md) ou um processo ao qual você se anexa enquanto depura. Quando um programa para, os outros também são pausados, e **Continuar** retoma todos eles. Para deixar os outros em execução, desmarque
**Interromper todos os programas quando um deles parar** em **Ferramentas > Opções > Depuração**. Não testei essa pausa.

Os painéis do depurador, **Continuar** e os comandos de passo a passo seguem um só programa. Para escolhê-lo, use a lista de processos na
barra de ferramentas Depurar ou clique duas vezes nele na janela **Processos**. Se outro programa parar enquanto você examina um que está parado, o
IDE o mostra depois que você continuar.

**Parar** encerra a depuração de todos eles. Aqueles aos quais você se anexou continuam em execução.

Testei dois projetos de inicialização e dois serviços de um aplicativo do Aspire no macOS com Apple silicon, por meio da automação do IDE:
os dois programas estavam na lista, cada um podia ser escolhido, e **Parar** os encerrou. Também me anexei a um segundo programa: **Parar** encerrou o que foi iniciado, e o anexado continuou em execução. Não testei outro programa parar enquanto
você examina um.

## Entrar em um pacote {#step-into-a-package}

O depurador pode abrir o código-fonte de um pacote NuGet por meio do SourceLink, quando o pacote registra onde está o
código-fonte. O código-fonte é baixado quando você entra no pacote passo a passo ou seleciona um dos quadros de pilha dele. Não testei isso.

## Depurar código que não tem código-fonte {#decompiled-code}

Você pode depurar uma biblioteca sem o código-fonte dela. O OpenDevelop a descompila para C#.

1. Pause o programa, por exemplo em um ponto de interrupção.
2. A janela **Pilha de chamadas** omite os quadros de pilha das bibliotecas. Clique nela com o botão direito e escolha **Mostrar Código Externo**.
   O quadro descompilado em que o programa parou está sempre na lista.
3. Clique duas vezes em um quadro da biblioteca. O arquivo descompilado é aberto na instrução em execução.
4. Defina pontos de interrupção nesse arquivo, veja as variáveis locais ou avance passo a passo.

A guia tem um cadeado e **[descompilado]** depois do nome, e a biblioteca aparece no painel **Projetos**. Você pode ler o código, mas não
alterá-lo. Os pontos de interrupção também são atingidos quando você inicia o programa de novo. Quando o depurador encontra os símbolos e o código-fonte originais da
biblioteca, ele os mostra e não descompila.

Você também pode clicar com o botão direito em uma biblioteca na janela **Módulos carregados** e escolher **Abrir código descompilado**. Consulte
[Ler um assembly sem o código-fonte](assemblies.md).

**Intervir** entra no código de uma biblioteca somente quando **Usar o recurso 'Just My Code' para passo a passo** está desativado em **Ferramentas >
Opções > Depuração**. Ele fica ativado por padrão, e então **Intervir** permanece no seu próprio código. Com a opção desativada, o depurador também para em pequenas funções auxiliares do .NET; **Sair** traz você de volta.

Uma biblioteca grande demora no primeiro uso: a biblioteca principal do .NET levou de 20 a 25 segundos no meu computador, e mais de dois minutos em uma máquina
virtual lenta. A barra de status mostra o progresso, e **Cancelar** o interrompe. O código então não fica disponível até você iniciar a depuração de novo.

Se nenhum código for aberto:

- **Descompilar código sem símbolos ao depurar** pode estar desativado em **Ferramentas > Opções > Descompilador**. A barra de status informa isso.
- Algumas bibliotecas não têm uma entrada de diretório de depuração, e o OpenDevelop não consegue criar símbolos para elas. O painel **Saída** informa isso.

Testei isso no macOS e no Linux, e os desenvolvedores o testaram no Windows, com bibliotecas do .NET e o Newtonsoft.Json.

## Depurar C# e C++ juntos {#native-code}

No Windows x64, uma única sessão de depuração pode abranger um programa C# e as bibliotecas C++ que ele chama.

1. Compile a biblioteca C++ com informações de depuração e guarde o arquivo `.pdb` dela.
2. Abra as opções do projeto C# com **Projeto > Opções do Projeto**. Na página **Depurar**, selecione **Depurar também o código nativo (C++, no Windows x64)**.
   Essa opção fica desativada por padrão.
3. Defina pontos de interrupção nos arquivos `.cs` e `.cpp` e pressione F5.

A janela **Pilha de chamadas** mostra então as chamadas das duas linguagens em uma só lista. As variáveis locais e os parâmetros das funções C++ são mostrados com suas estruturas, e **Intervir**,
**Contornar** e **Sair** passam do C# para o C++ e voltam.

A opção é a propriedade `EnableUnmanagedDebugging` do projeto. Para ativá-la em um único perfil de inicialização, escreva isto em `Properties/launchSettings.json`:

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

O que ela não faz:

- Funciona somente no Windows x64. Em outros sistemas, somente o código C# é depurado.
- Serve para programas que você inicia com F5, não para **Anexar ao processo**.
- Você pode ver os valores das variáveis C++, mas não alterá-los. Uma inspeção só pode citar variáveis, membros e elementos, como `a.b->c[1]`.
- Um ponto de interrupção em código C++ não pode ter uma condição.
- O Hot Reload fica desativado. A saída **Depurar** informa isso.
- O programa é encerrado quando você para a depuração. Você não pode se desanexar dele.
- Código C++ sem símbolos não tem código-fonte em que parar.

As bibliotecas C++/CLI, que são compiladas com `/clr`, não precisam da opção: o código gerenciado delas é depurado como C#.

Os desenvolvedores testaram isso no IDE no Windows x64, com uma versão de teste da 6.0.0 e o depurador que vem com ela. Eu não testei.

Para abrir e compilar também a biblioteca C++ no OpenDevelop, consulte [Projetos C++](cpp-projects.md).

## Alterar código durante a execução {#change-code-while-it-runs}

**Depurar > Iniciar Hot Reload** inicia o programa com o Hot Reload, se o tipo de projeto der suporte a ele. Edite o código e depois
escolha **Depurar > Aplicar Alterações do Hot Reload**. **Ferramentas > Opções > Depuração > Geral** pode fazer com que as alterações sejam aplicadas a cada vez que você salva.
O Hot Reload fica desativado enquanto você [depura também código C++](#native-code).

O Hot Reload de C# também funciona depois de **Depurar > Anexar ao processo** se o programa foi iniciado com a variável de ambiente
`DOTNET_MODIFIABLE_ASSEMBLIES=debug` e é a compilação que está na pasta de saída do seu projeto. Testei isso
no macOS com um aplicativo de console: uma alteração não salva foi aplicada. Isso não foi executado no Linux. Quando o programa não pode aceitar alterações, por exemplo porque
falta a variável, a saída **Depurar** tem uma linha que começa com "No Hot Reload:" e dá o motivo. Para contêineres, consulte [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Mais janelas e comandos {#more-debugger-windows}

Testei esta parte em uma versão de teste da 6.0.0 no macOS com Apple silicon, com um pequeno aplicativo
de console, por meio da automação do IDE. O que não testei está indicado. Os testes do próprio projeto para esses recursos são executados no Windows e no macOS. No Linux, somente a depuração
básica é verificada.

**Mais janelas.** **Automáticos**, **Pilhas paralelas**, **Memória**, **Registradores** e **Desmontagem** são novas. **Inspeção Rápida**
(Shift+F9) avalia uma expressão e a acompanha enquanto você avança passo a passo. Na janela **Threads**, você pode congelar threads, alternar entre
eles e sinalizar os que quer encontrar de novo; não testei a sinalização.

- **Tarefas** lista as tarefas não concluídas do programa: os métodos `async` que aguardam em um `await` e as tarefas que um thread executa. A lista na parte superior de
  **Pilhas paralelas** alterna entre threads e tarefas.
- **Inspeção paralela** mostra os valores das suas expressões em cada chamada do método atual, em todos os threads.
- **Gerenciador de Rastreamento de Pilha** recebe um rastreamento de pilha que você cola, por exemplo de um log. Clique duas vezes em uma linha para ir ao código dela na
  solução aberta. Um caminho de outro computador é associado pelo nome do arquivo.
- **Árvore Visual Dinâmica** e **Gerenciador de Propriedades Dinâmicas** mostram os elementos de um programa WPF em execução e suas propriedades. Inicie o programa com o
  Hot Reload. **Selecionar elemento** permite clicar em um elemento no programa para encontrá-lo na árvore, e ali você pode alterar um valor local. Enquanto o
  programa está pausado, elas não mostram nada de novo. Não testei essas duas janelas.

  A partir da 6.0.1, quando você aponta para o selo do Hot Reload na barra de título do programa em execução, ele mostra dois botões para elas. **Árvore Visual Dinâmica** traz o IDE para a frente com essa janela, e **Selecionar elemento** inicia ou encerra a seleção de um elemento.

A janela **Registradores** também tem os registradores de vetor e os de controle de ponto flutuante: de `V0` a `V31` em ARM64 e de `XMM0` a `XMM15` em
x64. Um programa x86 de 32 bits não tem nenhum. Eles aparecem somente enquanto o quadro superior da pilha de chamadas está selecionado. A dica de ferramenta de um registrador de vetor o lê como
valores double, float e inteiros. Vi de `V0` a `V31` no macOS com Apple silicon; x64 não foi testado.

**Programas de console no terminal.** Um programa de console que você depura é executado no painel **Terminal**, onde você pode digitar a entrada dele. O painel fica na
frente enquanto você depura e depois que o programa termina. Para ter a saída na saída **Depurar**, desative **Executar programas de console na janela Terminal, que recebe
a entrada deles** em **Ferramentas > Opções > Depuração**. Se o programa
não puder ser iniciado, a saída **Depurar** vem para a frente, com o motivo. Não testei um programa
que não pode ser iniciado.

No macOS e no Linux, um programa de console que você inicia sem o depurador (Ctrl+F5, no macOS Alt+F5) também é executado no painel **Terminal**, conforme a mesma opção. No Windows, ele mantém a própria janela de console. **Parar processo** (Shift+F5) não está disponível para um programa assim: pressione Ctrl+C na guia dele ou feche a guia.

**Alterar um valor.** Na janela **Variáveis Locais**, dê um novo valor a uma variável local. Ali você também pode alterar os membros e os elementos de matriz
de um valor expandido. Alterá-los em **Inspeção**, em **Inspeção Rápida** e na dica de ferramenta não foi testado.

**Localizar um valor.** **Variáveis Locais**, **Automáticos** e **Inspeção** têm uma barra de pesquisa que procura um nome, um valor ou um tipo, também dentro de valores expandidos.
Ela fica oculta até você precisar dela: pressione Ctrl+F (Cmd+F no macOS) no painel, ou clique com o botão direito ao lado das linhas e escolha **Localizar** no menu. Escape a fecha e mostra todos os valores de novo.
**Mostrar valores em hexadecimal**, no menu de contexto de um valor, altera como todos os números são mostrados.

**Coleções.** O visualizador de uma lista ou matriz mostra uma linha para cada item e uma coluna para cada um de seus membros. Você pode filtrar
e classificar as linhas e exportá-las para um arquivo CSV. Não testei isso.

**Pontos de interrupção que fazem mais.** Clique com o botão direito em um ponto de interrupção para torná-lo **Temporário**, de modo que seja removido assim que parar o programa, para limitá-lo a um thread
ou processo com **Filtro**, ou para fazê-lo **Aguardar** outro ponto de interrupção. Dê **Rótulos** aos pontos de interrupção para agrupá-los na janela **Pontos de interrupção**.
A caixa de seleção de um grupo ativa ou desativa todos os pontos de interrupção dele. **Exportar pontos de interrupção** e **Importar pontos de interrupção** os salvam em um arquivo e
os leem de volta. Não testei **Filtro** nem **Aguardar**.

**Mover-se pelo programa.** **Forçar execução até o cursor** vai até a linha do cursor e ignora os pontos de interrupção no caminho. **Mostrar a próxima instrução** volta à
instrução que será executada a seguir, depois que você olhou outro código. A barra de ferramentas **Depurar** lista os threads e os quadros de pilha enquanto o programa está pausado. Testei somente o primeiro destes três.

**Uma segunda instância.** **Depurar > Iniciar nova instância**, no menu de contexto de um projeto, o inicia de novo ao lado dos programas que você já depura.

**Geradores de código-fonte.** Um projeto de gerador ou analisador com um perfil de inicialização `DebugRoslynComponent` é iniciado com F5, e
os pontos de interrupção nele são atingidos. Não testei isso.

**Pontos de interrupção e execução passo a passo.** Um ponto de interrupção de função para em um método pelo nome dele: **Depurar > Novo ponto de interrupção de função**. Um
ponto de instantâneo registra as variáveis sem parar o programa, na janela **Instantâneos**. **Depurar > Intervir em chamada específica**
lista as chamadas da linha, e você escolhe em qual entrar. **Executar até aqui** mostra uma seta ao lado de uma linha enquanto o
programa está pausado, e um clique o executa até ela. A opção que mantém os outros threads suspensos durante a execução passo a passo não foi testada.

**No editor.** Enquanto o programa está pausado, os valores das variáveis aparecem em pequenos balões coloridos depois das linhas que as
usam: azul-acinzentado para um valor, laranja para um que mudou desde a última parada e verde-claro para o tempo que uma etapa levou. Um valor que
não cabe na largura do editor é encurtado ou omitido, portanto um editor mais largo mostra mais. Para desativar os valores, desmarque **Mostrar os
valores das variáveis no fim das linhas durante a depuração** em **Ferramentas > Opções > Depuração**.

O PerfTips mostra quanto tempo uma etapa levou, e uma dica de dados pode ser fixada na linha dela. As cadeias de caracteres JSON têm um visualizador
que as mostra como uma árvore. Os de HTML e imagens não foram testados.

**Exceções.** Quando uma exceção para o programa, um cartão abaixo da linha mostra o tipo e a mensagem dela, em vez de uma caixa de diálogo.

**Bibliotecas.** O depurador procura os símbolos originais de uma biblioteca nas suas pastas de símbolos e, quando você ativa isso,
em servidores de símbolos. Ele mostra o código-fonte original antes de recorrer à [descompilação](#decompiled-code). Testei isso
com o Newtonsoft.Json. O código-fonte que um PDB incorpora também é mostrado; isso não foi testado.

**Despejos de memória.** **Depurar > Depurar despejo de memória** abre um arquivo de despejo, para que você possa ler os threads, as pilhas e as variáveis dele.
O despejo precisa vir do mesmo sistema operacional e da mesma arquitetura que o IDE. Abri um despejo que o runtime do .NET gravou quando um
programa falhou (`DOTNET_DbgEnableMiniDump=1`) e um que salvei em um ponto de interrupção com **Depurar > Salvar despejo como**.

**Just My Code.** A opção em **Ferramentas > Opções > Depuração** fica ativada no início. Com
a opção desativada, **Intervir** entra [nas bibliotecas](#decompiled-code).

## Se um ponto de interrupção não for atingido {#if-a-breakpoint-is-not-hit}

- Compile a configuração Debug. O código Release é otimizado, então uma linha pode não existir mais separadamente.
- Compile de novo se o código mudou desde a última compilação.
