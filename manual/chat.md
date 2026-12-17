# Chat and AI code completion

From 6.0.0 RC5 the Chat window is part of OpenDevelop again. It does not come with an AI model. It works with the Codex,
Claude Code and OpenCode command line tools, which you install and sign in to yourself. What you send, and the code around
it, goes to the service of the tool that you use, under its terms.

## Chat

Open it with **View > Chat**. You can pick the model, and its reasoning effort and fast mode where the model has them. While
the agent works you can send another message: it can steer the reply, wait in a queue, or stop the reply and go at once.

## AI code completion

The agent that you pick in Chat can suggest code at the caret. Press **Alt+\\** to ask for a suggestion, and **Tab** to
accept it. Suggestions while you type are off by default. To use another agent or model for completion, open
**Tools > Options > Text Editor > AI Completion**.

## What was tried

On macOS with Apple silicon, with 6.0.0 RC5, through the IDE's automation: **View > Chat** is there, and the editor of a C#
file offers the completion source of Chat. I did not send a message or ask for a suggestion, so everything else on this page
comes from the release notes. Windows and Linux were not tried.
