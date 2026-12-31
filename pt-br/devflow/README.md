# DevFlow

O DevFlow permite que um programa ou um script observe um aplicativo de desktop em execução e o opere: ler a árvore dos controles, tirar uma captura de tela, clicar, digitar e chamar funções que o aplicativo oferece para esse fim. O OpenDevelop o usa para testar a si mesmo, e ele pode fazer o mesmo pelo seu próprio aplicativo.

## Como funciona {#how-it-works}

Um aplicativo que inclui um **agente** DevFlow inicia um pequeno servidor web na máquina local. O servidor responde a solicitações HTTP com JSON. Qualquer coisa que consiga enviar solicitações HTTP pode então usá-lo: um script de shell, um teste ou um assistente de programação com IA. O servidor escuta em `localhost`; ele não foi feito para ser acessível a partir de outros computadores.

As partes são:

| Parte | O que faz |
|---|---|
| Agente | Um pacote NuGet que você adiciona ao seu aplicativo. Ele hospeda o servidor web e conhece o seu framework de interface. |
| API HTTP | As solicitações que um agente responde. Consulte [A API HTTP](http-api.md). |
| Ações personalizadas | Funções no seu próprio código que você marca para que um chamador possa invocá-las pelo nome. |
| Driver | Uma biblioteca de cliente .NET para a API HTTP. |
| Ferramentas de linha de comando | Um comando `devflow` que encapsula a API. Cada framework de interface tem a sua própria ferramenta. |
| Inspetor e broker | Uma exibição de um aplicativo em execução no navegador e um serviço em segundo plano que localiza os agentes em uma máquina. |

As páginas informam, para cada solicitação, se ela foi executada para elas. As ferramentas de linha de comando, o inspetor e o broker não foram testados de modo algum.

## Os agentes {#the-agents}

Há um pacote de agente para cada framework de interface. O código-fonte está no [repositório ui-labs](https://github.com/lextudio/ui-labs).

| Pacote | Para |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform e WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Todos eles respondem às mesmas solicitações, portanto um script que funciona com um funciona com os outros.

## Para onde ir a seguir {#where-to-go-next}

- [Adicionar o DevFlow ao seu aplicativo](add-to-your-app.md): o pacote, três linhas de código e uma primeira solicitação.
- [A API HTTP](http-api.md): todas as solicitações e a concessão de que um chamador precisa antes de alterar qualquer coisa.
- [Automatizar o OpenDevelop](opendevelop.md): inicie o IDE para um script e use as ações que ele oferece.
