<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Écrire un programme TypeScript

Créez, exécutez et déboguez un programme pour Node.js. Node.js doit être installé.

Ceci est la visite guidée **Écrire un programme TypeScript** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un programme {#create}

Choisissez Fichier > Nouveau > Solution. Dans la fenêtre, choisissez « Node Project », réglez le langage sur TypeScript, entrez un nom et créez la solution.

## 2. Écrire le programme {#write}

Ouvrez index.ts dans le dossier src et remplacez son texte par ces lignes :

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

La complétion des noms et les marques d'erreur viennent du serveur de langage TypeScript, que vous installez une seule fois. Enregistrez le fichier, ouvrez le volet « Terminal », exécutez cette ligne, puis redémarrez OpenDevelop :

```bash
npm install -g typescript
```

Sans le serveur, l'éditeur ne fait que colorer le texte. Dans ce cas, sautez l'étape suivante.

## 3. Laisser le compilateur trouver une erreur {#type}

Ajoutez le nombre 7 à la liste words. L'éditeur signale une erreur à l'endroit où words est passé à longest, car la fonction n'accepte que des textes. Retirez ensuite le nombre.

Marquez ensuite cette étape comme terminée.

## 4. Exécuter le programme {#run}

Appuyez sur F5. La première génération télécharge le compilateur TypeScript avec npm ; elle est donc plus longue. Le programme affiche apple dans le volet « Sortie ».

## 5. S'arrêter à un point d'arrêt {#breakpoint}

Cliquez dans la marge à gauche de la ligne contenant return pour placer un point d'arrêt, puis appuyez sur F5. Le programme s'y arrête, et le volet « Variables locales » (Affichage > Déboguer > Variables locales) affiche list. F5 continue.

## En savoir plus {#read-more}

- [Projets et solutions](../projects.md#node-projects)
- [Débogage](../debugging.md)
