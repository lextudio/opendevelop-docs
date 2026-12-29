<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Configure o Chat

Conecte o Codex, o Claude Code ou o OpenCode à janela Chat.

Este é o guia passo a passo **Configure o Chat** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Instale uma ferramenta de linha de comando {#install}

O Chat funciona com uma ferramenta que você mesmo instala. Uma basta. Com o Node.js no computador, abra o painel "Terminal" e execute a linha de sua escolha.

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

## 2. Entre na conta {#sign-in}

Execute a linha da sua ferramenta no painel "Terminal" e responda às perguntas:

```bash
codex login
claude auth login
opencode auth login
```

O que você envia vai para o serviço dessa ferramenta, sob os termos dele.

## 3. Escolha a ferramenta no Chat {#open}

Abra a janela Chat e escolha sua ferramenta na lista de agentes. Se aparecer "não instalado", reinicie o OpenDevelop para que ele encontre a nova ferramenta.

Botão no IDE: **Abrir o Chat**

## 4. Pergunte algo {#ask}

Abra uma solução, digite uma pergunta como "O que este projeto faz?" e pressione Ctrl+Enter. Se o agente quiser alterar arquivos ou executar um comando, ele pode pedir sua permissão.

## 5. Deixe completar seu código {#complete}

Em um editor, pressione Alt+\\ para pedir uma sugestão e Tab para aceitá-la. O agente e o modelo para isso ficam em Ferramentas > Opções > Editor de texto > Preenchimento por IA.

## Saiba mais {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
