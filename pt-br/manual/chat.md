# Chat e conclusão de código com IA

A janela Chat faz parte do OpenDevelop. Ela não vem com um modelo de IA. Ela funciona com as ferramentas de linha de comando Codex, Claude Code e OpenCode, que você mesmo instala e nas quais inicia sessão. O suplemento [Copilot CLI for Chat](#github-copilot) adiciona o GitHub Copilot. O que você envia, e o código ao redor, vai para o serviço da ferramenta que você usa, sob os termos dela.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Configure o Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Abra-o com **Exibir > Chat**. Você pode escolher o modelo, e o esforço de raciocínio e o modo rápido quando o modelo os tiver. Enquanto o agente trabalha, você pode enviar outra mensagem: ela pode orientar a resposta, esperar em uma fila ou interromper a resposta e ir imediatamente.

Os agentes podem ler o que o IDE sabe: o documento aberto com alterações que você não salvou, a **Lista de Erros**, a solução, a pilha de chamadas e as variáveis de um programa pausado e os últimos resultados de testes. Eles não podem iniciar uma compilação nem uma execução de testes dessa forma. O que um agente lê vai para o serviço da ferramenta dele, como as suas mensagens.

Você também pode fornecer aos agentes os seus próprios servidores MCP, uma única vez para todos, em **Ferramentas > Opções > Ferramentas > Servidores MCP**. Um arquivo `.mcp.json` na pasta da solução aberta adiciona os servidores dele quando você [confia na pasta](workspace-trust.md). Não testei isso.

## GitHub Copilot {#github-copilot}

O suplemento **Copilot CLI for Chat**, de [Suplementos extras](extra-addins.md), adiciona o GitHub Copilot CLI aos agentes da janela Chat. Instale o Copilot CLI 1.0 ou posterior com `npm install -g @github/copilot` e inicie sessão com `copilot login`. Se o OpenDevelop não o encontrar, defina a variável `OD_COPILOT_BIN` com o caminho completo dele. Os desenvolvedores instalaram o suplemento no OpenDevelop 6.0.2 no Ubuntu e encontraram o Copilot CLI na lista de agentes, marcado como não instalado. Nenhuma conversa com ele foi testada.

## Conclusão de código com IA {#ai-code-completion}

O agente que você escolhe no Chat pode sugerir código na posição do cursor. Pressione **Alt+\\** para pedir uma sugestão e **Tab** para aceitá-la. As sugestões enquanto você digita ficam desativadas por padrão. Para usar outro agente ou modelo para a conclusão, abra **Ferramentas > Opções > Editor de Texto > Preenchimento por IA**.

## O que foi testado {#what-was-tried}

No macOS com Apple silicon, com uma versão de teste da 6.0.0, por meio da automação do IDE: **Exibir > Chat** está lá, e o editor de um arquivo C# oferece a origem de conclusão do Chat. Não enviei uma mensagem nem pedi uma sugestão, portanto todo o restante desta página vem das notas de versão. Windows e Linux não foram testados.
