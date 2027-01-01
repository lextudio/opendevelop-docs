# Modifier du code

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Lire et améliorer du code](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Complétion {#completion}

Dans les fichiers C# et Visual Basic, et dans les autres langages pris en charge, une liste de suggestions s'ouvre pendant que vous saisissez. Continuez à saisir pour la restreindre, utilisez les touches de direction pour vous déplacer et appuyez sur Tab ou Entrée pour insérer l'entrée sélectionnée.

![La liste de suggestions après la saisie de plants. dans un fichier C#](../../manual/images/completion.png)

- Ctrl+Espace ouvre la liste vous-même.
- Ctrl+Maj+Espace montre les paramètres de la méthode que vous appelez.

**Outils > Options > Editeur de texte > Complétion de code** détermine quand la liste s'ouvre et quelles touches insèrent une entrée.

La liste vous en dit aussi davantage, comme sur l'image :

- À côté d'un nom, vous voyez ses paramètres, et à la fin de la ligne son type ou son espace de noms. Les lettres que vous avez saisies sont en gras, et un membre obsolète est barré.
- Les boutons sous la liste n'affichent que certaines sortes d'entrées, comme les méthodes ou les types. Pointez sur un bouton pour voir sa sorte.
- **Non importés** affiche ou masque les entrées dont votre fichier n'utilise pas encore l'espace de noms. OpenDevelop mémorise ce choix.
- Une touche comme `.` ou `(` n'insère l'entrée que là où le langage le permet. Là où vous saisissez un nouveau nom, comme le paramètre d'un lambda, seules Tab et Entrée insèrent.
- Dans les langages avec un serveur de langage, Tab peut remplacer le mot entier au point d'insertion, si le serveur le prend en charge.

Ce que vous voyez dépend du langage. L'image vient de Windows. Je n'ai pas encore essayé les boutons ni les touches.

## Indications à la lecture {#hints-while-you-read}

L'éditeur montre davantage de ce que le langage sait. Cela fonctionne en C# et dans tout langage dont le serveur de langage le propose.

![Du code C# avec des indications en ligne, un symbole surligné et des marqueurs de repli dans la marge](../../manual/images/editor-language.png)

- Les **indications en ligne** sont de petits textes gris dans la ligne. Elles nomment le paramètre auquel va une valeur (`scale:`, `label:`) et le type que représente `var` (`: double`). Elles sont sur l'image ci-dessus.
- **Occurrences surlignées** : placez le point d'insertion sur un symbole, et ses autres utilisations dans le fichier reçoivent un arrière-plan.
- L'**aide sur les paramètres** s'ouvre quand vous saisissez une virgule dans un appel, et le paramètre sur lequel vous êtes est en gras. Les notes de version indiquent qu'elle s'ouvre aussi sur `(` et avec Ctrl+Maj+Espace, et qu'elle énumère les surcharges d'une méthode.

  ![L'aide sur les paramètres de Square.Area, avec le deuxième paramètre en gras](../../manual/images/parameter-help.png)

- Le **repli** suit la structure du code, voir [Repli](#folding).

Les indications en ligne peuvent être désactivées dans **Outils > Options > Editeur de texte > Marqueurs et Règles**, avec **Afficher les indicateurs de paramètres et de types en ligne**. **Surligner symboles** sur la même page désactive les occurrences.

## Ampoule {#light-bulb}

Quand OpenDevelop peut corriger ou améliorer le code au point d'insertion, il affiche une ampoule. Cliquez dessus pour voir les suggestions. Elles viennent de Roslyn et des analyseurs de votre projet.

## Se déplacer {#moving-around}

| Accéder à | Commande | Raccourci |
|---|---|---|
| Une ligne, un type ou un fichier | **Rechercher > Aller à** | Ctrl+G |
| La définition d'un symbole | **Rechercher > Aller à la définition** | F12, ou Ctrl+clic |
| L'implémentation d'un membre d'interface | **Rechercher > Atteindre l'implémentation** | Ctrl+F12 |
| Le type d'une variable ou d'un membre | **Rechercher > Atteindre la définition du type** | |
| Toutes les utilisations d'un symbole | **Rechercher > Trouver les références** | Maj+F12 |
| Les endroits qui appellent une méthode | **Rechercher > Rechercher les appelants** | |
| Les méthodes qu'appelle une méthode | **Rechercher > Rechercher les fonctions appelées** | |
| Les types dérivés et les substitutions | **Rechercher > Trouver les symboles dérivés** | F6 |
| Les types et membres de base | **Rechercher > Trouver les symboles de base** | Alt+Home |
| L'accolade correspondante | **Rechercher > Accolade correspondante** | Ctrl+] |
| L'onglet suivant | **Fenêtre > Fenêtre suivante** | Ctrl+Tab |

**Rechercher > Aller à** (Ctrl+G) répertorie aussi les symboles de la solution, comme les types et les méthodes, un instant après la saisie. Les appelants et les méthodes appelées s'affichent dans le volet **Résultats de la recherche**. Atteindre l'implémentation et Atteindre la définition du type vont à l'endroit voulu. Ce qu'ils font quand il y a plusieurs endroits n'a pas été essayé.

Dans une grande solution, **Trouver les références** peut prendre une minute ou plus. La barre d'état montre qu'elle s'exécute, et le bouton **Annuler** qui s'y trouve l'arrête.

### À quelle fréquence quelque chose est utilisé {#openlens}

En C# et Visual Basic, une ligne au-dessus de chaque type et membre indique combien de fois il est utilisé, par exemple « 3 references ». C'est OpenLens. Cliquez dessus pour la liste des endroits. Un compte s'arrête à « 99+ references », comme dans Visual Studio. La liste les contient toujours tous, mais dans une grande solution son ouverture peut prendre une minute ou plus ; la barre d'état montre que la recherche s'exécute.

Un marque-page marque une ligne à laquelle vous voulez revenir. Ctrl+K, Ctrl+K en pose ou en retire un, et Ctrl+K, Ctrl+N et Ctrl+K, Ctrl+P vont au suivant et au précédent. Le volet **Marque-pages** les répertorie tous.

## Glisser-déposer {#drag-and-drop}

Vous pouvez utiliser la souris entre OpenDevelop et d'autres programmes :

- Déposez un fichier sur l'éditeur pour l'ouvrir.
- Faites glisser du texte sélectionné vers un autre programme, ou du texte d'un autre programme dans l'éditeur. Échap annule le glissement.

Cela a été essayé sous Windows, de même que la copie de texte vers le Bloc-notes et retour. Je ne l'ai pas essayé sous macOS ni Linux.

## Insertion et écrasement {#insert-and-overwrite}

La barre d'état affiche **INS** quand la saisie insère du texte, et **OVR** quand elle écrase le texte après le point d'insertion. La touche Inser bascule entre les deux, comme dans Visual Studio. Les claviers Mac n'ont pas de touche Inser. Je ne l'ai pas encore essayé.

## Rechercher et remplacer {#find-and-replace}

**Rechercher > Rechercher** (Ctrl+Maj+F) et **Rechercher > Remplacer** (Ctrl+H) portent sur la sélection, le document actif, tous les documents ouverts, le projet ou la solution. Ils acceptent le texte brut, les caractères génériques et les expressions régulières. **Tout rechercher** répertorie toutes les correspondances dans le volet **Résultats de la recherche**. F3 va à la correspondance suivante.

## Renommer {#rename}

Placez le point d'insertion sur un symbole et choisissez **Rechercher > Renommer**, ou appuyez sur Ctrl+R, Ctrl+R. Cela modifie le symbole partout dans la solution, contrairement à rechercher et remplacer, qui ne compare que du texte.

À partir d'OpenDevelop 6.0.2, vous saisissez le nouveau nom dans une zone placée sur l'ancien, dans l'éditeur. Sous la zone se trouvent les choix **Renommer les surcharges** (affiché pour les membres, comme les méthodes), **Inclure les commentaires** et **Inclure les chaînes** ; ils sont décochés au départ. Appuyez sur Entrée pour renommer. Appuyez sur Échap ou cliquez ailleurs pour annuler. Si un nom ne peut pas être utilisé, la zone devient rouge, affiche la raison et reste ouverte. Les versions précédentes demandent le nouveau nom dans une boîte de dialogue. Un nom qui vient de .NET ou d'un package, comme `Console`, ne peut pas être renommé ; la barre d'état le signale.

## Mise en forme {#formatting}

Le menu **Editer > Format** indente, reformate et commente le code, change la casse, trie les lignes et convertit entre tabulations et espaces. Le menu contextuel de l'éditeur propose aussi des commandes pour commenter, indenter et reformater le code.

**Reformater** (Ctrl+K, Ctrl+D) fonctionne aussi dans les fichiers projet et les autres fichiers XML. Il met en forme la sélection, ou le fichier entier si rien n'est sélectionné. Il ne modifie que les espaces blancs entre les balises. Un fichier qui n'est pas un XML bien formé reste tel quel, et le volet Erreurs explique pourquoi. J'ai essayé le cas du fichier entier depuis le menu contextuel dans un fichier `.xml`, sous macOS avec une puce Apple, mais ni une sélection, ni un fichier projet, ni le raccourci.

L'éditeur peut le faire quand vous enregistrez. Dans **Outils > Options > Editeur de texte > Comportement**, sous **Enregistrement**, choisissez **Mettre en forme le document lors de Enregistrer et Enregistrer tout**. L'option à côté supprime et trie les directives `using` à l'enregistrement. Les deux sont désactivées au départ. J'ai essayé la mise en forme avec **Fichier > Enregistrer** sur un fichier C# ; je n'ai pas essayé l'option `using`.

### EditorConfig {#editorconfig}

Si le dossier d'un fichier, ou un dossier parent, contient un fichier `.editorconfig`, l'éditeur en reprend ces paramètres :

- le style d'indentation, la taille d'indentation et la largeur de tabulation ;
- `insert_final_newline` et `trim_trailing_whitespace`, à l'enregistrement.

Un paramètre du fichier l'emporte sur le même paramètre de **Outils > Options**. Après avoir modifié un fichier `.editorconfig`, choisissez **Editer > Format > EditorConfig: Recharger**. **Editer > Format > EditorConfig: Afficher les paramètres effectifs** montre ce qui s'applique au fichier ouvert.

## Gros fichiers {#large-files}

Un fichier de plus de 3 000 000 caractères s'ouvre avec un avis **Fichier volumineux**. Selon cet avis, la coloration syntaxique, la recherche, la modification et la complétion avec Ctrl+Espace fonctionnent toujours, tandis que la coloration sémantique, les diagnostics en direct, OpenLens, les indications en ligne, le repli et la complétion pendant la saisie sont désactivés pour ce fichier. J'ai seulement vérifié que l'avis apparaît et que le fichier a la coloration syntaxique.

## Grandes solutions {#large-solutions}

Après l'ouverture d'une solution comportant de nombreux projets, les erreurs et les nombres de références mettent un moment à apparaître, surtout sur un ordinateur lent. La complétion ne les attend pas : OpenDevelop arrête de compter pendant qu'il construit la liste. Les développeurs l'ont essayé avec la solution d'OpenDevelop lui-même sous Ubuntu, sur un ordinateur à quatre processeurs : la liste de complétion est arrivée après une à deux secondes pendant que le comptage continuait, et les erreurs sont apparues et ont disparu en moins de 20 secondes.

## Saisir du chinois, du japonais ou du coréen {#typing-chinese-japanese-or-korean}

Le texte que vous composez avec une méthode de saisie sous macOS ou Linux est souligné jusqu'à ce que vous l'acceptiez. Un seul **Défaire** supprime alors tout le texte. Je ne l'ai pas essayé.

## Fichiers non enregistrés {#unsaved-files}

OpenDevelop demande confirmation pour chaque fichier modifié quand vous le fermez, y compris pour un fichier qui n'appartient à aucune solution ouverte. Je l'ai essayé avec deux fichiers texte, au moyen de l'automatisation de l'IDE sous macOS : l'annulation a gardé l'IDE ouvert, et l'enregistrement a écrit les deux fichiers.

OpenDevelop copie aussi le texte non enregistré toutes les quelques secondes. Après un plantage ou une coupure de courant, le démarrage suivant propose de le restaurer. À partir d'OpenDevelop 6.0.2, **Restaurer** rouvre aussi la solution ou le dossier, puis replace le texte dans ses fichiers.

## Repli {#folding}

Cliquez sur le marqueur à gauche d'un bloc pour le réduire. Ctrl+M, Ctrl+M fait de même pour le bloc au point d'insertion, et Ctrl+M, Ctrl+L pour tous les blocs. **Editer > Mode plan > Afficher uniquement les définitions** réduit les corps de méthodes.

## Modèles de code {#code-templates}

Un modèle de code est un mot court qui représente un morceau de code. Saisissez le mot et appuyez sur Tab pour insérer le code. Vous pouvez modifier les modèles et ajouter les vôtres dans **Outils > Options > Codage > Modèles de code**.

## Options d'affichage {#display-options}

**Outils > Options > Editeur de texte** contient les pages de l'éditeur :

- **Général** : numéros de ligne, mini-carte, retour automatique à la ligne, repli et nombres de références au-dessus des types et des membres. La mini-carte montre le fichier entier au bord droit, entre le texte et la barre de défilement verticale. Elle est désactivée par défaut.
- **Marqueurs et Règles** : espaces, tabulations, ligne actuelle, règle de colonne, symboles surlignés et indications en ligne.
- **Comportement** : tabulations, indentation et molette de la souris.

Pour les polices et les couleurs, voir [Polices, couleurs et thèmes](appearance.md).

## Ce qui a été essayé {#what-was-tried}

Dans une version de test de 6.0.0 sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE. Les vérifications se trouvent dans `tests/check-features.py`.

Dans un projet console C# :

- les trois indications en ligne de l'image ci-dessus, les utilisations surlignées de `area`, et le repli des deux classes et de `Main` ;
- l'aide sur les paramètres après la saisie d'une virgule (`double Square.Area(int scale, string label)`, avec `string label` comme paramètre actif), et après la saisie de `(` dans un appel d'une méthode à deux surcharges, qui les énumérait toutes deux ;
- le symbole `Square` dans **Aller à** ;
- **Atteindre l'implémentation** depuis `IShape.Area` vers `Square.Area`, **Atteindre la définition du type** depuis une variable vers sa classe, et **Rechercher les appelants** (un endroit trouvé) ;
- **Rechercher les fonctions appelées** sur `Main` : deux endroits trouvés, `Calc.Add` et le constructeur de `Calc` ; `Console.WriteLine` n'était pas répertorié ;
- la mini-carte était désactivée au départ et s'est affichée après que je l'ai activée.

Dans un projet console Visual Basic : la complétion après `name.` a répertorié 122 entrées, dont `Chars` ; le survol de `name` disait `(local variable) name As String` ; l'ampoule proposait 7 actions sur une ligne, comme **Extract method** ; et l'erreur de génération `'Len' is not a member of 'String'` était aussi marquée dans l'éditeur. Aucune indication en ligne ni utilisation surlignée n'est apparue en Visual Basic.

Avec le serveur de langage HTML (`vscode-langservers-extracted`, voir [IntelliSense pour HTML](html-intellisense.md)) : les liens `other.html` et `x.png` ont été trouvés, le repli fonctionnait, les deux balises d'un élément étaient surlignées, le survol de `div` décrivait l'élément, **Format Document** indentait avec des tabulations et la liste de complétion s'ouvrait après la saisie de `<`. Le serveur ne proposait aucun correctif rapide : l'IDE a répondu qu'il ne gère pas les actions de code.

Non essayés : Ctrl+Maj+Espace, la désactivation des indications en ligne et du surlignement, les autres serveurs de langage, Windows et Linux. L'automatisation n'a aucun moyen d'appuyer sur ce raccourci ou de changer ces options, et je n'ai pas cliqué dans les fenêtres à la main. L'ampoule n'a pas de cadre.
