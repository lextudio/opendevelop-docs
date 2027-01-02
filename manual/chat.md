# Chat and AI code completion

The Chat window is part of OpenDevelop. It does not come with an AI model. It works with the Codex,
Claude Code and OpenCode command line tools, which you install and sign in to yourself. The AddIn [Copilot CLI for Chat](#github-copilot) adds GitHub Copilot. What you send, and the code around
it, goes to the service of the tool that you use, under its terms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Set up Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Open it with **View > Chat**. You can pick the model, and its reasoning effort and fast mode where the model has them. While
the agent works you can send another message: it can steer the reply, wait in a queue, or stop the reply and go at once.

The agents can read what the IDE knows: the open document with changes that you have not saved, the **Error List**, the
solution, the call stack and variables of a paused program, and the last test results. They cannot start a build or a test run this way. What
an agent reads goes to the service of its tool, like your messages.

You can also give the agents your own MCP servers, once for all of them, in **Tools > Options > Tools > MCP Servers**. A `.mcp.json` file in the folder of the
open solution adds its servers when you [trust the folder](workspace-trust.md). I have not tried this.

## GitHub Copilot {#github-copilot}

The AddIn **Copilot CLI for Chat**, from [Extra AddIns](extra-addins.md), adds GitHub Copilot CLI to the agents of the Chat window.
Install Copilot CLI 1.0 or later with `npm install -g @github/copilot` and sign in with `copilot login`. If OpenDevelop does not
find it, set the variable `OD_COPILOT_BIN` to its full path. The developers installed the AddIn in OpenDevelop 6.0.2 on Ubuntu
and found Copilot CLI in the list of agents, marked as not installed. A conversation with it was not tried.

## AI code completion {#ai-code-completion}

The agent that you pick in Chat can suggest code at the caret. Press **Alt+\\** to ask for a suggestion, and **Tab** to
accept it. Suggestions while you type are off by default. To use another agent or model for completion, open
**Tools > Options > Text Editor > AI Completion**.

## What was tried {#what-was-tried}

On macOS with Apple silicon, with a test version of 6.0.0, through the IDE's automation: **View > Chat** is there, and the editor of a C#
file offers the completion source of Chat. I did not send a message or ask for a suggestion, so everything else on this page
comes from the release notes. Windows and Linux were not tried.
