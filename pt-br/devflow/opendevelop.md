# Automatizar o OpenDevelop

O OpenDevelop hospeda um agente DevFlow. Um script pode iniciar o IDE, abrir um projeto, compilá-lo e ler o resultado. A documentação do OpenDevelop usa isso para tirar as capturas de tela e para verificar se todo comando de menu e atalho que o manual cita existe. Os scripts estão na pasta `tests` do [repositório de documentação](https://github.com/lextudio/opendevelop-docs).

## Iniciar o IDE para um script {#start-the-ide-for-a-script}

Inicie o programa com estas configurações:

| Configuração | Motivo |
|---|---|
| Variável de ambiente `DEVFLOW_AGENT_PORT=<port>` | A porta do agente. O padrão é 9299. |
| Variável de ambiente `OD_TEST_MODE=1` | Pula a tela de abertura e as perguntas da primeira execução. |
| Argumento `-configdir:<folder>` | Uma pasta nova para as configurações, de modo que as suas próprias configurações não sejam lidas nem alteradas. |
| Argumento `-addindir:<folder>` | Carrega mais um suplemento de uma pasta. Opcional. |

Escolha uma porta livre, espere até que o agente responda a `GET /api/v1/agent/status` e espere mais alguns segundos: uma solicitação durante a inicialização pode bloquear o IDE.

## Ações do IDE {#actions-of-the-ide}

O IDE oferece mais de 500 ações personalizadas. `GET /api/v1/invoke/actions` as lista. Os nomes delas começam com `od.`. Algumas das que estas páginas usaram:

| Ação | O que faz |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Abrir a janela Novo Projeto, preenchê-la e enviá-la. |
| `od.open-solution`, `od.open-file` | Abrir uma solução e um arquivo. |
| `od.build-solution` | Compilar e retornar os erros. |
| `od.run-project`, `od.run-output` | Executar o projeto de inicialização e ler a saída do console. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Depurar. |
| `od.menu.describe-path` | Listar os itens de menu sob um caminho da árvore de suplementos, como `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | O painel Testes de unidade. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Operar os designers visuais. |

Uma ação é chamada com `POST /api/v1/invoke/actions/<name>` e o corpo `{"args":[...]}`. Na resposta, verifique `success` e `returnValue`; o silêncio não significa sucesso.

A árvore de janelas e controles do IDE está em `GET /api/v1/ui/tree`. Os limites dela são relativos ao conteúdo da janela. Menus e outros pop-ups são nós separados do tipo `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` tira uma captura de tela de uma janela pelo id dela. No macOS, ela mostra apenas as janelas do próprio programa, e uma tela bloqueada resulta em imagens em branco.

## A concessão no IDE {#the-lease-in-the-ide}

O IDE exige a concessão como qualquer outro agente: uma solicitação que altera algo sem uma concessão em seu poder recebe a resposta "Another DevFlow session is driving this app", mesmo quando ninguém mais detém uma. Consulte [A API HTTP](http-api.md#lease). O IDE só desliga a verificação quando é iniciado com `OD_TEST_MODE=1`, que é o que os scripts da documentação usam, por isso eles nunca solicitam uma concessão. Sem essa variável, solicite a concessão primeiro.
