# Chat y finalización de código con IA

La ventana Chat forma parte de OpenDevelop. No incluye un modelo de IA. Funciona con las herramientas de línea de comandos Codex, Claude Code y OpenCode, que instala y en las que inicia sesión usted. El complemento [Copilot CLI for Chat](#github-copilot) añade GitHub Copilot. Lo que envía, y el código que lo rodea, va al servicio de la herramienta que usa, según sus condiciones.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Configure Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Ábralo con **Ver > Chat**. Puede elegir el modelo, y su esfuerzo de razonamiento y modo rápido cuando el modelo los tiene. Mientras el agente trabaja, puede enviar otro mensaje: puede orientar la respuesta, esperar en una cola o detener la respuesta y enviarse de inmediato.

Los agentes pueden leer lo que sabe el IDE: el documento abierto con los cambios que no ha guardado, la **Lista de errores**, la solución, la pila de llamadas y las variables de un programa en pausa, y los resultados de las últimas pruebas. De este modo no pueden iniciar una compilación ni una ejecución de pruebas. Lo que lee un agente va al servicio de su herramienta, igual que sus mensajes.

También puede dar a los agentes sus propios servidores MCP, una sola vez para todos ellos, en **Herramientas > Opciones > Herramientas > Servidores MCP**. Un archivo `.mcp.json` en la carpeta de la solución abierta agrega sus servidores cuando [confía en la carpeta](workspace-trust.md). No lo he probado.

## GitHub Copilot {#github-copilot}

El complemento **Copilot CLI for Chat**, de [Complementos adicionales](extra-addins.md), añade GitHub Copilot CLI a los agentes de la ventana Chat. Instale Copilot CLI 1.0 o posterior con `npm install -g @github/copilot` e inicie sesión con `copilot login`. Si OpenDevelop no lo encuentra, establezca la variable `OD_COPILOT_BIN` con su ruta completa. Los desarrolladores instalaron el complemento en OpenDevelop 6.0.2 en Ubuntu y encontraron Copilot CLI en la lista de agentes, marcado como no instalado. No se probó ninguna conversación con él.

## Finalización de código con IA {#ai-code-completion}

El agente que elija en Chat puede sugerir código en la posición del cursor. Presione **Alt+\\** para pedir una sugerencia y **Tabulador** para aceptarla. Las sugerencias mientras escribe están desactivadas de forma predeterminada. Para usar otro agente o modelo en la finalización, abra **Herramientas > Opciones > Editor de texto > Finalización con IA**.

## Qué se probó {#what-was-tried}

En macOS con Apple silicon, con una versión de prueba de 6.0.0, mediante la automatización del IDE: **Ver > Chat** está presente, y el editor de un archivo de C# ofrece el origen de finalización de Chat. No envié ningún mensaje ni pedí una sugerencia, así que todo lo demás de esta página procede de las notas de la versión. No se probaron Windows ni Linux.
