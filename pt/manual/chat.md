# Chat e conclusão de código por IA

A janela Chat faz parte do OpenDevelop. Não vem com um modelo de IA. Funciona com as ferramentas de linha de comandos Codex, Claude Code e OpenCode, que instala e nas quais inicia sessão você mesmo. O suplemento [Copilot CLI for Chat](#github-copilot) acrescenta o GitHub Copilot. O que envia, e o código à volta, vai para o serviço da ferramenta que utilizar, ao abrigo dos respetivos termos.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Configurar o Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Abra-o com **Ver > Chat**. Pode escolher o modelo, bem como o esforço de raciocínio e o modo rápido, quando o modelo os tiver. Enquanto o agente trabalha, pode enviar outra mensagem: esta pode orientar a resposta, aguardar numa fila, ou parar a resposta e seguir de imediato.

Os agentes podem ler o que o IDE sabe: o documento aberto com as alterações que não guardou, a **Lista de erros**, a solução, a pilha de chamadas e as variáveis de um programa em pausa e os últimos resultados de testes. Não podem arrancar uma compilação nem uma execução de testes desta forma. O que um agente lê vai para o serviço da respetiva ferramenta, tal como as suas mensagens.

Também pode fornecer aos agentes os seus próprios servidores MCP, uma vez para todos, em **Ferramentas > Opções > Ferramentas > Servidores MCP**. Um ficheiro `.mcp.json` na pasta da solução aberta adiciona os respetivos servidores quando [confia na pasta](workspace-trust.md). Não experimentei isto.

## GitHub Copilot {#github-copilot}

O suplemento **Copilot CLI for Chat**, de [Suplementos adicionais](extra-addins.md), acrescenta o GitHub Copilot CLI aos agentes da janela Chat. Instale o Copilot CLI 1.0 ou posterior com `npm install -g @github/copilot` e inicie sessão com `copilot login`. Se o OpenDevelop não o encontrar, defina a variável `OD_COPILOT_BIN` com o respetivo caminho completo. Os programadores instalaram o suplemento no OpenDevelop 6.0.2 em Ubuntu e encontraram o Copilot CLI na lista de agentes, marcado como não instalado. Não foi experimentada nenhuma conversa com ele.

## Conclusão de código por IA {#ai-code-completion}

O agente que escolher no Chat pode sugerir código no cursor. Prima **Alt+\\** para pedir uma sugestão e **Tab** para a aceitar. As sugestões enquanto escreve estão desativadas por predefinição. Para utilizar outro agente ou modelo na conclusão, abra **Ferramentas > Opções > Editor de texto > Conclusão por IA**.

## O que foi experimentado {#what-was-tried}

Em macOS com Apple silicon, com uma versão de teste da 6.0.0, através da automação do IDE: **Ver > Chat** existe, e o editor de um ficheiro C# oferece a origem de conclusão do Chat. Não enviei uma mensagem nem pedi uma sugestão, pelo que tudo o resto nesta página vem das notas de lançamento. O Windows e o Linux não foram experimentados.
