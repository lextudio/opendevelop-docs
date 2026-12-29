<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Configurer Chat

Connectez Codex, Claude Code ou OpenCode à la fenêtre Chat.

Ceci est la visite guidée **Configurer Chat** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Installer un outil en ligne de commande {#install}

Chat fonctionne avec un outil que vous installez vous-même. Un seul suffit. Si Node.js est installé sur votre ordinateur, ouvrez le volet « Terminal » et exécutez la ligne de votre choix.

Codex :

```bash
npm install -g @openai/codex
```

Claude Code :

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode :

```bash
npm install -g opencode-ai
```

## 2. Se connecter {#sign-in}

Exécutez la ligne de votre outil dans le volet « Terminal » et répondez à ses questions :

```bash
codex login
claude auth login
opencode auth login
```

Ce que vous envoyez est transmis au service de cet outil, selon ses conditions.

## 3. Choisir l'outil dans Chat {#open}

Ouvrez la fenêtre Chat et choisissez votre outil dans la liste des agents. S'il indique « non installé », redémarrez OpenDevelop pour qu'il trouve le nouvel outil.

Bouton dans l'IDE : **Ouvrir Chat**

## 4. Poser une question {#ask}

Ouvrez une solution, saisissez une question telle que « Que fait ce projet ? » et appuyez sur Ctrl+Entrée. Si l'agent veut modifier des fichiers ou exécuter une commande, il peut demander votre autorisation.

## 5. Le laisser compléter votre code {#complete}

Dans un éditeur, appuyez sur Alt+\\ pour demander une suggestion et sur Tab pour l'accepter. L'agent et le modèle utilisés se trouvent dans Outils > Options > Editeur de texte > Complétion IA.

## En savoir plus {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
