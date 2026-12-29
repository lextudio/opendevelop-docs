<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Set up Chat

Connect Codex, Claude Code or OpenCode with the Chat window.

This is the walkthrough **Set up Chat** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Install a command line tool {#install}

Chat works with a tool that you install yourself. One is enough. With Node.js on your computer, open the Terminal pad and run the line of your choice.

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

## 2. Sign in {#sign-in}

Run the line of your tool in the Terminal pad and follow its questions:

```bash
codex login
claude auth login
opencode auth login
```

What you send goes to the service of this tool, under its terms.

## 3. Choose the tool in Chat {#open}

Open the Chat window and choose your tool in the list of agents. If it says "not installed", restart OpenDevelop, so that it finds the new tool.

Button in the IDE: **Open Chat**

## 4. Ask something {#ask}

Open a solution, enter a question such as "What does this project do?" and press Ctrl+Enter. If the agent wants to change files or run a command, it may ask for your permission.

## 5. Let it complete your code {#complete}

In an editor, press Alt+\\ to ask for a suggestion and Tab to accept it. The agent and the model for this are in Tools > Options > Text Editor > AI Completion.

## Read more {#read-more}

- [Chat and AI code completion](../chat.md)
