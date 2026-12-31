# Chat et complétion de code par IA

La fenêtre Chat fait partie d'OpenDevelop. Elle n'est pas fournie avec un modèle d'IA. Elle fonctionne avec les outils en ligne de commande Codex, Claude Code et OpenCode, que vous installez et auxquels vous vous connectez vous-même. Ce que vous envoyez, et le code qui l'entoure, est transmis au service de l'outil que vous utilisez, selon ses conditions.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Configurer Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Ouvrez-la avec **Affichage > Chat**. Vous pouvez choisir le modèle, ainsi que son effort de raisonnement et son mode rapide lorsque le modèle les propose. Pendant que l'agent travaille, vous pouvez envoyer un autre message : il peut orienter la réponse, attendre dans une file, ou arrêter la réponse et partir immédiatement.

Les agents peuvent lire ce que l'IDE connaît : le document ouvert avec les modifications que vous n'avez pas enregistrées, la **Liste d'erreurs**, la solution, la pile des appels et les variables d'un programme en pause, ainsi que les derniers résultats de tests. Ils ne peuvent pas lancer de cette façon une génération ou une exécution de tests. Ce qu'un agent lit est transmis au service de son outil, comme vos messages.

Vous pouvez aussi donner aux agents vos propres serveurs MCP, une fois pour tous, dans **Outils > Options > Outils > Serveurs MCP**. Un fichier `.mcp.json` dans le dossier de la solution ouverte ajoute ses serveurs quand vous [approuvez le dossier](workspace-trust.md). Je ne l'ai pas essayé.

## Complétion de code par IA {#ai-code-completion}

L'agent que vous choisissez dans Chat peut suggérer du code au point d'insertion. Appuyez sur **Alt+\\** pour demander une suggestion et sur **Tab** pour l'accepter. Les suggestions pendant la saisie sont désactivées par défaut. Pour utiliser un autre agent ou modèle pour la complétion, ouvrez **Outils > Options > Editeur de texte > Complétion IA**.

## Ce qui a été essayé {#what-was-tried}

Sous macOS avec une puce Apple, avec une version de test de 6.0.0, au moyen de l'automatisation de l'IDE : **Affichage > Chat** est présent, et l'éditeur d'un fichier C# propose la source de complétion de Chat. Je n'ai pas envoyé de message ni demandé de suggestion ; tout le reste de cette page provient donc des notes de version. Windows et Linux n'ont pas été essayés.
