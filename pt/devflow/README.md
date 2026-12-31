# DevFlow

O DevFlow permite que um programa ou um script observe uma aplicação de ambiente de trabalho em execução e a opere: ler a árvore dos seus controlos, tirar uma captura de ecrã, clicar, escrever e chamar funções que a aplicação oferece para este fim. O OpenDevelop utiliza-o para se testar a si próprio, e pode fazer o mesmo com a sua aplicação.

## Como funciona {#how-it-works}

Uma aplicação que inclua um **agente** DevFlow arranca um pequeno servidor Web na máquina local. O servidor responde a pedidos HTTP com JSON. Qualquer coisa capaz de enviar pedidos HTTP pode então utilizá-lo: um script de shell, um teste ou um assistente de programação com IA. O servidor escuta em `localhost`; não se destina a ser acessível a partir de outros computadores.

As partes são:

| Parte | O que faz |
|---|---|
| Agente | Um pacote NuGet que adiciona à sua aplicação. Aloja o servidor Web e conhece a sua framework de interface. |
| API HTTP | Os pedidos a que um agente responde. Consulte [A API HTTP](http-api.md). |
| Ações personalizadas | Funções no seu próprio código que marca para que um chamador as possa invocar pelo nome. |
| Driver | Uma biblioteca de cliente .NET para a API HTTP. |
| Ferramentas de linha de comandos | Um comando `devflow` que envolve a API. Cada framework de interface tem a sua própria ferramenta. |
| Inspetor e broker | Uma vista no browser de uma aplicação em execução e um serviço em segundo plano que encontra os agentes numa máquina. |

As páginas indicam, para cada pedido, se foi executado para elas. As ferramentas de linha de comandos, o inspetor e o broker não foram experimentados de todo.

## Os agentes {#the-agents}

Existe um pacote de agente para cada framework de interface. O código-fonte está no [repositório ui-labs](https://github.com/lextudio/ui-labs).

| Pacote | Para |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform e WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Todos respondem aos mesmos pedidos, pelo que um script que funcione com um funciona com os outros.

## Para onde ir a seguir {#where-to-go-next}

- [Adicionar o DevFlow à sua aplicação](add-to-your-app.md): o pacote, três linhas de código e um primeiro pedido.
- [A API HTTP](http-api.md): todos os pedidos e o lease de que um chamador precisa antes de alterar alguma coisa.
- [Automatizar o OpenDevelop](opendevelop.md): arrancar o IDE para um script e utilizar as ações que oferece.
