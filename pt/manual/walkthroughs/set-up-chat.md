<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Configurar o Chat

Ligue o Codex, o Claude Code ou o OpenCode à janela Chat.

Este é o guia passo a passo **Configurar o Chat** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Instalar uma ferramenta de linha de comandos {#install}

O Chat funciona com uma ferramenta que instala por si. Basta uma. Com o Node.js no computador, abra o painel "Terminal" e execute a linha que escolher.

Codex:

```bash
npm install -g @openai/codex
```

Claude Code:

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode:

```bash
npm install -g opencode-ai
```

## 2. Iniciar sessão {#sign-in}

Execute a linha da sua ferramenta no painel "Terminal" e responda às perguntas:

```bash
codex login
claude auth login
opencode auth login
```

O que enviar vai para o serviço dessa ferramenta, segundo os respetivos termos.

## 3. Escolher a ferramenta no Chat {#open}

Abra a janela Chat e escolha a sua ferramenta na lista de agentes. Se indicar "não instalado", reinicie o OpenDevelop para que encontre a nova ferramenta.

Botão no IDE: **Abrir o Chat**

## 4. Perguntar algo {#ask}

Abra uma solução, introduza uma pergunta como "O que faz este projeto?" e prima Ctrl+Enter. Se o agente quiser alterar ficheiros ou executar um comando, pode pedir a sua permissão.

## 5. Deixar completar o seu código {#complete}

Num editor, prima Alt+\\ para pedir uma sugestão e Tab para a aceitar. O agente e o modelo para isto estão em Ferramentas > Opções > Editor de texto > Conclusão por IA.

## Saber mais {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
