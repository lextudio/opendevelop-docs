<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Configure Chat

Conecte Codex, Claude Code u OpenCode con la ventana Chat.

Esta es la guía paso a paso **Configure Chat** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya hizo.

## 1. Instale una herramienta de línea de comandos {#install}

Chat funciona con una herramienta que usted mismo instala. Con una basta. Si tiene Node.js en su computadora, abra el panel "Terminal" y ejecute la línea que prefiera.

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

## 2. Iniciar sesión {#sign-in}

Ejecute la línea de su herramienta en el panel "Terminal" y responda sus preguntas:

```bash
codex login
claude auth login
opencode auth login
```

Lo que envíe va al servicio de esta herramienta, según sus condiciones.

## 3. Elija la herramienta en Chat {#open}

Abra la ventana Chat y elija su herramienta en la lista de agentes. Si dice "no instalado", reinicie OpenDevelop para que encuentre la nueva herramienta.

Botón en el IDE: **Abrir Chat**

## 4. Pregunte algo {#ask}

Abra una solución, escriba una pregunta como "¿Qué hace este proyecto?" y presione Ctrl+Entrar. Si el agente quiere cambiar archivos o ejecutar un comando, puede pedirle permiso.

## 5. Deje que complete su código {#complete}

En un editor, presione Alt+\\ para pedir una sugerencia y Tab para aceptarla. El agente y el modelo para esto están en Herramientas > Opciones > Editor de texto > Autocompletado con IA.

## Más información {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
