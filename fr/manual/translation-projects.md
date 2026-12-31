# Traduire ensemble de nombreux fichiers

Un projet de traduction rassemble tous les fichiers contenant des textes dans un seul espace de travail. Vous voyez tous les textes d'une langue dans une liste, avec le fichier où ils se trouvent, et les mêmes termes sont utilisés partout. OpenDevelop lui-même est traduit avec un tel projet. Pour modifier un seul fichier, voir [Traduire des fichiers .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Traduire un programme](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Traduire OpenDevelop {#translate-opendevelop}

1. Obtenez le code source : clonez `https://github.com/lextudio/OpenDevelop`.
2. Choisissez **Fichier > Ouvrir > Projet/Solution** et ouvrez-y `translations/OpenDevelop.transproj`. Vous n'avez pas besoin de générer OpenDevelop.
3. Un onglet répertorie les langues et les fichiers, avec l'avancement de chacun. S'il ne s'ouvre pas de lui-même, faites un clic droit sur le projet dans le volet **Projets** et choisissez **Traduire**.
4. Choisissez **Ouvrir** à côté de votre langue.
5. Vérifiez votre nom au-dessus de la liste, dans la zone avec l'image d'une personne. Il vient de votre compte GitHub quand vous êtes connecté, sinon de vos paramètres Git, et vous pouvez en saisir un autre. Il est écrit dans les fichiers de traduction avec ce que vous traduisez ou relisez ; tout le monde peut donc le lire.
6. Sélectionnez un texte et lisez l'original et la traduction dans les deux grandes zones sous la liste. Corrigez la traduction si elle est fausse. Appuyez ensuite sur Ctrl+Entrée, ou choisissez **Relu, suivant** : cela marque le texte comme relu et passe au suivant. Pour laisser un texte à quelqu'un d'autre, appuyez sur Ctrl+Maj+Entrée ou choisissez **Ignorer**.
7. Enregistrez avec **Fichier > Enregistrer Tout**. Cela écrit le fichier de traduction de votre langue, comme `translations/xliff/fr.xlf`.
8. Validez ce fichier avec Git, ainsi que `translations/OpenDevelop.tbx` si vous avez modifié des termes, et ouvrez une demande de tirage (pull request).

Les fichiers que lit OpenDevelop sont créés à partir des fichiers de traduction lors de sa génération ; il n'y a donc rien d'autre à changer. Les textes anglais sont dans `StringResources.resx` et dans les fichiers `string-resources.json` des add-ins.

Vous n'avez pas à terminer une langue. Une demande de tirage avec quelques textes relus est aussi utile. Quand vous rouvrez le projet, le Traducteur affiche la langue, les filtres et le texte où vous vous étiez arrêté.

### Si vous n'utilisez pas Git {#if-you-do-not-use-git}

*Pas encore essayé : ouvrir dans l'IDE le projet tiré d'un fichier ZIP extrait. Le générer ainsi a fonctionné.*

Git et une demande de tirage sont la méthode que nous recommandons : nous voyons exactement ce que vous avez changé, et votre nom figure dans l'historique. Si vous n'utilisez pas Git, vous pouvez envoyer le fichier à la place :

1. À la place de l'étape 1, téléchargez le [code source en fichier ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) et extrayez-le.
2. Effectuez les étapes 2 à 7.
3. Placez le fichier de traduction de votre langue dans un fichier ZIP. GitHub n'accepte pas les fichiers `.xlf` tels quels.
4. Joignez le fichier ZIP à un commentaire dans l'[issue de votre langue](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22), et indiquez le jour où vous avez téléchargé le code source. Nous ajoutons vos changements pour vous.

Envoyez le fichier peu après avoir téléchargé le code source. Plus vous attendez, plus de textes auront changé entre-temps.

## Trouver sur quoi travailler {#find-what-to-work-on}

- **Commencer ici** n'affiche que les textes que les utilisateurs voient le plus, comme le menu principal et la Page de démarrage. C'est un bon premier tour.
- **Masquer les entrées relues** écarte ce qui est fait. Il fonctionne avec les autres filtres.
- La première zone n'affiche qu'une partie des textes, par exemple ceux sans traduction ou avec un problème.
- **Non relu** dans la première zone affiche les traductions que personne n'a encore vérifiées.
- La deuxième zone n'affiche que les textes d'un fichier.
- **Langue de référence** affiche une autre langue à côté de l'original.

## Voir si une traduction convient {#see-whether-a-translation-fits}

Un texte court peut souvent se traduire de plusieurs façons. Sous la liste, vous voyez ce qui aide à décider :

- **Où elle apparaît** nomme les endroits du programme où se trouve le texte, jusqu'à trois.
- Un texte de menu est affiché dans son menu, avec les traductions des éléments voisins. Une touche d'accès que le menu utilise plus d'une fois est signalée. Cliquez sur un élément pour aller à son texte.
- Un diagramme montre les textes liés : ceux dont l'original est identique ou similaire, qui partagent un terme ou viennent de la même zone. Pointez une carte pour voir comment elle est liée et cliquez dessus pour y aller. La flèche de la barre d'outils revient en arrière. Le bouton **Afficher sous forme de diagramme** bascule entre le diagramme et une liste.

Une partie qui n'a rien à montrer pour un texte est masquée. Le bouton **Détails de l'entrée sélectionnée** de la barre d'outils la masque entièrement et la réaffiche.

Certains textes ont une touche d'accès, comme `&Open`, ou un espace réservé, comme `{0}`. Laissez la souris sur la zone de l'original ou de la traduction pour lire ce qu'il faut en faire.

## Voir qui a traduit un texte et qui l'a vérifié {#see-who-translated-a-text-and-who-checked-it}

La colonne **État** montre où en est chaque texte, et donc ce qu'il reste à faire :

| État | Que faire |
|---|---|
| **Non traduit** | Écrire la traduction. |
| **À vérifier** | Comparer la traduction avec l'original et la corriger, par exemple parce que le texte original a changé. |
| **À relire** | Lire la traduction et la corriger si nécessaire. |
| **Relu en partie** | La même chose. Le texte est arrivé avec une demande de tirage dont une personne n'a vérifié qu'une partie. |
| **Relu** | Rien. Si vous modifiez la traduction, elle doit être relue de nouveau. |

Après chacun des quatre premiers, appuyez sur Ctrl+Entrée. Cliquez sur l'en-tête **État** pour trier la liste, avec en premier les textes qui demandent du travail.

Laissez la souris sur un état pour voir ces étapes sous forme de petit diagramme. Il marque l'étape actuelle, nomme qui a traduit et qui a relu le texte, pour autant que cela soit connu, et indique ce qu'il faut faire ensuite.

**Afficher toutes les colonnes** dans la barre d'outils montre ce que le fichier de traduction enregistre, dans des colonnes distinctes. Deux d'entre elles indiquent jusqu'où vous pouvez faire confiance à une traduction :

| Colonne | Ce qu'elle indique |
|---|---|
| **Origine** | Qui a fait la traduction : le nom d'une personne ou celui d'un outil d'IA. **Inconnue** signifie que rien n'indique qui l'a faite. Un outil d'IA dont le modèle n'est pas connu est désigné comme tel. |
| **Relecture** | Si une personne l'a vérifiée : **Non relu**, **Relu en partie** ou **Relu**, avec le nom du relecteur. |

Une traduction par IA est toujours désignée comme telle. Elle reste normalement **À relire** jusqu'à ce qu'une personne l'ait lue et marquée.

L'exception : certains textes sont **Relu** sans nom de relecteur. Ils sont identiques à la traduction de Microsoft de la même option, commande ou propriété, et la note du texte sélectionné contient le lien vers celle-ci.

Quand le texte original change, sa traduction doit être revérifiée.

## Travailler avec les fichiers de traduction {#work-with-the-translation-files}

Les traducteurs travaillent sur un fichier par langue, comme `xliff/fr.xlf` dans le dossier du projet. Il contient les textes de tous les fichiers du programme, ainsi que ce que ces fichiers ne peuvent pas contenir : l'origine, la relecture et les notes. Le programme ne le lit pas. Il lit ses propres fichiers `.resx` et `string-resources.json`, qui sont écrits à partir du fichier de traduction.

Dans le projet même d'OpenDevelop, la génération les écrit, et seuls les fichiers de traduction sont dans le dépôt. Si vous ajoutez un texte anglais à OpenDevelop, faites un clic droit sur le projet dans le volet **Projets**, choisissez **Mettre à jour les fichiers de traduction** et validez avec lui les fichiers `.xlf` modifiés.

Les fichiers de traduction sont au format XLIFF 2.1, un format standard ; un outil de traduction qui lit XLIFF 2.1 peut donc aussi les modifier. L'origine d'un texte modifié de cette façon est **Inconnue**, et il compte comme **Non relu** jusqu'à ce que quelqu'un le marque dans le Traducteur.

## Utiliser les mêmes termes {#use-the-same-terms}

Les termes sont à droite. Chacun a une traduction préférée et peut en avoir d'autres autorisées, des formes du mot et des traductions à ne pas utiliser.

- Sélectionnez un texte pour voir les termes qu'il contient.
- Sélectionnez un terme et choisissez le bouton de filtre pour voir tous les textes qui l'utilisent. La liste indique aussi combien d'entre eux ne respectent pas le terme.
- Modifiez la traduction préférée d'un terme, et le Traducteur répertorie les textes qui ont l'ancienne, avec le nouveau texte à côté. Décochez la case de ceux à laisser tels quels, puis choisissez **Remplacer la sélection**.
- Pour une langue à désinences, comme le russe ou le finnois, saisissez comme forme du mot la partie du mot qui ne change jamais.

Les termes sont dans un fichier TBX, un format standard que d'autres outils de traduction lisent aussi. Le bouton d'importation reprend les termes d'un autre fichier TBX que vos textes utilisent.

## Créer un projet pour votre propre application {#make-a-project-for-your-own-app}

Choisissez **Fichier > Nouveau > Solution** et sélectionnez **Translation Project**. Le fichier `.transproj` nomme les fichiers à traduire :

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Il nomme les fichiers contenant les textes originaux. Les traductions, comme `Text.fr.resx` pour `Text.resx`, sont trouvées par leur nom, et un fichier manquant est créé avec sa première traduction. `<Languages>` répertorie les langues, par exemple `de;fr`. Quand il est vide, le projet a les langues qu'ont ses fichiers.

`<XliffFolder>` nomme le dossier des fichiers de traduction. Un nouveau projet l'a. Ajoutez cette ligne à un `<PropertyGroup>` d'un projet plus ancien :

```xml
<XliffFolder>xliff</XliffFolder>
```

Sans elle, le projet n'a pas de fichiers de traduction, et le Traducteur n'indique pas qui a traduit ni qui a vérifié un texte.

### Garder les deux types de fichiers identiques {#keep-both-kinds-of-files-the-same}

Dans un projet créé à partir du modèle, placez dans le dépôt les fichiers de traduction et les fichiers du programme. L'enregistrement d'une langue dans le Traducteur écrit les deux. Pour le faire à la main, faites un clic droit sur le projet dans le volet **Projets** :

- **Mettre à jour les fichiers de traduction** reprend les textes qui ont été ajoutés, modifiés ou supprimés dans les fichiers du programme, par exemple après avoir récupéré de nouvelles validations.
- **Écrire les fichiers du programme** écrit les fichiers du programme à partir des fichiers de traduction, par exemple après avoir modifié un fichier `.xlf` avec un autre outil.

Si une traduction a été modifiée aux deux endroits, le texte du fichier du programme est conservé et doit être revérifié. L'autre est dans la note du texte.

### Ne conserver que les fichiers de traduction {#keep-only-the-translation-files}

Avec le package [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk), la génération crée les fichiers `.resx` des autres langues, comme dans le projet même d'OpenDevelop. Seuls les fichiers `.xlf` sont alors dans le dépôt. Le package est une préversion. Le modèle **Translation Project** ne l'utilise pas ; modifiez donc le projet à la main :

1. Si votre programme a déjà des traductions, choisissez d'abord **Mettre à jour les fichiers de traduction**, afin que les fichiers `.xlf` les contiennent toutes. Validez les fichiers `.xlf`, puis supprimez les anciens fichiers des autres langues, comme `Texts.fr.resx`. S'ils restent, la génération du programme s'arrête avec l'erreur MSB3577, car chaque langue y figure deux fois.
2. Nommez le SDK et sa version dans la première ligne du fichier `.transproj`, et répertoriez les langues. Cet exemple est dans un dossier `translations` à côté du dossier `App` du programme :

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` est un dossier qui contient, en dessous, tous les fichiers des textes originaux.
3. Ajoutez cette cible au fichier projet du programme. Le dossier indiqué dans `Link` est celui qui contient le fichier `.resx` original :

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Générez le programme et vérifiez qu'il affiche les traductions. La génération écrit les fichiers des autres langues sous `obj/culture` dans le dossier du projet de traduction.

OpenDevelop contient le SDK. `dotnet build` le prend sur nuget.org et nécessite .NET 10 ou ultérieur.

### Utiliser les termes d'un autre projet {#use-the-terms-of-another-project}

Une extension devrait utiliser les mêmes mots que le programme qu'elle étend. Avec le SDK, son projet de traduction peut faire référence à celui du programme :

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Les termes de l'autre projet comptent ici aussi. Ils ne peuvent être modifiés que là-bas.
- Un terme n'appartient qu'à un seul projet. Si un mot figure dans les deux listes, la génération s'arrête avec l'erreur LXTR005, qui le nomme. Retirez-le de votre propre liste.
- Sans `<Languages>`, le projet a les langues de l'autre.
- Les textes de l'autre projet y restent. Ils ne sont ni générés ni comptés ici.

Cela nécessite la version 0.1.0-preview.12.1 du SDK ou une version ultérieure.
