# Automatizar o OpenDevelop

O OpenDevelop aloja um agente DevFlow. Um script pode arrancar o IDE, abrir um projeto, compilá-lo e ler o resultado. A documentação do OpenDevelop utiliza isto para tirar as suas capturas de ecrã e para verificar que existem todos os comandos de menu e atalhos que o manual refere. Os scripts estão na pasta `tests` do [repositório da documentação](https://github.com/lextudio/opendevelop-docs).

## Arrancar o IDE para um script {#start-the-ide-for-a-script}

Arranque o programa com estas definições:

| Definição | Porquê |
|---|---|
| Variável de ambiente `DEVFLOW_AGENT_PORT=<port>` | A porta do agente. A predefinida é 9299. |
| Variável de ambiente `OD_TEST_MODE=1` | Ignora o ecrã de arranque e as perguntas da primeira execução. |
| Argumento `-configdir:<folder>` | Uma nova pasta para as definições, para que as suas próprias definições não sejam lidas nem alteradas. |
| Argumento `-addindir:<folder>` | Carrega mais um AddIn a partir de uma pasta. Opcional. |

Escolha uma porta livre, aguarde até o agente responder a `GET /api/v1/agent/status` e aguarde mais alguns segundos: um pedido durante o arranque pode bloquear o IDE.

## Ações do IDE {#actions-of-the-ide}

O IDE oferece mais de 500 ações personalizadas. `GET /api/v1/invoke/actions` apresenta-as. Os respetivos nomes começam por `od.`. Algumas das que estas páginas utilizaram:

| Ação | O que faz |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Abrir a janela Novo projeto e preenchê-la e submetê-la. |
| `od.open-solution`, `od.open-file` | Abrir uma solução e um ficheiro. |
| `od.build-solution` | Compilar e devolver os erros. |
| `od.run-project`, `od.run-output` | Executar o projeto de arranque e ler a sua saída de consola. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Depurar. |
| `od.menu.describe-path` | Apresentar os itens de menu num caminho da árvore de AddIn, como `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | O painel Testes de unidade. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Operar os designers visuais. |

Uma ação é chamada com `POST /api/v1/invoke/actions/<name>` e o corpo `{"args":[...]}`. Na resposta, verifique `success` e `returnValue`; o silêncio não significa êxito.

A árvore de janelas e controlos do IDE está em `GET /api/v1/ui/tree`. Os respetivos limites são relativos ao conteúdo da janela. Os menus e outros popups são nós separados do tipo `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` tira uma captura de uma janela pelo respetivo id. Em macOS só mostra as janelas do próprio programa, e um ecrã bloqueado produz capturas em branco.

## O lease no IDE {#the-lease-in-the-ide}

O IDE exige o lease como qualquer outro agente: um pedido que altere algo, sem um lease que detenha, recebe a resposta "Another DevFlow session is driving this app", mesmo quando mais ninguém detém um. Consulte [A API HTTP](http-api.md#lease). O IDE só desativa a verificação quando arranca com `OD_TEST_MODE=1`, que é o que os scripts da documentação utilizam, pelo que nunca reclamam um lease. Sem essa variável, reclame primeiro o lease.
