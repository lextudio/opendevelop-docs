# Polices, couleurs et thèmes

## Thème de l'IDE {#theme-of-the-ide}

Choisissez le thème des fenêtres et des menus dans **Outils > Options > Général > Thème de l'IDE** : Visual Studio Clair, Sombre ou Bleu.

Les barres de titre de la fenêtre et des boîtes de dialogue suivent le thème sous Windows. Sous Windows 10, elles ne sont que claires ou sombres. Sous Linux, elles le suivent là où le bureau laisse le programme choisir. Je ne l'ai pas essayé.

La barre de titre d'une boîte de dialogue sous macOS est elle aussi claire ou sombre selon le thème.

Sous macOS, **Outils > Options > Général > macOS Window** détermine si le menu se trouve dans la barre de menus de macOS et si la fenêtre est translucide.

## Questions et avertissements {#message-boxes}

Les boîtes de questions et d'avertissements suivent le thème. Appuyez sur Y ou N pour répondre à une question par oui ou par non, et sur Ctrl+C pour copier le texte, par exemple pour un rapport de bogue. Échap annule, mais une question qui ne propose que **Oui** et **Non** reste ouverte. Je ne l'ai pas encore essayé.

## Police de l'éditeur {#editor-font}

Choisissez la police et sa taille dans **Outils > Options > Editeur de texte > Général**. La même page active les ligatures. La police de l'éditeur ne change pas les menus ni les volets.

La police par défaut est OpenMono, livrée avec OpenDevelop ; il n'est donc pas nécessaire de l'installer. Le terminal a sa propre police, dans **Outils > Options > Général > Terminal**.

Pour utiliser une autre police, installez-la d'abord dans le système d'exploitation :

- Windows : choisissez **Installer** dans le menu contextuel du fichier de police.
- macOS : ouvrez le fichier dans le Livre des polices.
- Linux : copiez le fichier dans `~/.local/share/fonts` et exécutez `fc-cache`.

Redémarrez OpenDevelop si la police n'est pas dans la liste. Choisissez une police à chasse fixe, sinon les colonnes du code ne s'alignent pas. Les caractères que la police ne possède pas, comme le chinois ou les emoji, s'affichent dans une autre police.

À noter

- Sous Windows, OpenDevelop utilise ClearType.
- Sous macOS, OpenDevelop utilise Core Text pour le petit texte de l'éditeur, des menus et des volets.
- Sous Linux, OpenDevelop utilise FreeType. Si la bibliothèque FreeType du système est absente, OpenDevelop utilise le moteur de rendu intégré.

## Couleurs du code {#colors-of-the-code}

**Outils > Options > Editeur de texte > Thème syntaxique** choisit les couleurs du code dans tous les fichiers colorés, C# compris. Vous choisissez un thème pour les thèmes clairs de l'IDE et un pour les thèmes sombres. L'éditeur passe de l'un à l'autre avec l'IDE, et un nouveau choix s'applique immédiatement.

| Pour | Thèmes |
|---|---|
| Thèmes clairs de l'IDE | AtomOneLight, HighContrastLight, Light, LightPlus (par défaut), QuietLight, SolarizedLight, VisualStudioLight |
| Thème sombre de l'IDE | Abbys, AtomOneDark, Dark, DarkPlus (par défaut), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Le thème colore aussi les noms que le service de langage connaît, comme les classes, les méthodes, les paramètres et les champs.

### Vos propres thèmes syntaxiques {#your-own-syntax-themes}

Les thèmes syntaxiques personnalisés sont nouveaux dans la version 6.0.0. Ils se trouvent sur la page **Outils > Options > Editeur de texte > Thèmes syntaxiques personnalisés**. Chaque thème a un nom et il est conservé jusqu'à ce que vous le supprimiez. Il apparaît sous **Thème syntaxique** sous la forme « *name* (custom) », du côté clair ou du côté sombre.

Pour modifier certaines couleurs d'un thème qui vous plaît :

1. Choisissez le thème sous **Thème syntaxique**.
2. Sur **Thèmes syntaxiques personnalisés**, choisissez **Copier le thème actuel...** et donnez un nom à la copie.
3. Choisissez **Modifier les couleurs...**. Chaque élément, comme Comment, Keyword ou class name, a une couleur (`#RRGGBB`), une case **Gras** et **Réinitialiser**. Une couleur vide conserve la couleur du thème.
4. Choisissez la copie sous **Thème syntaxique**.

Pour reprendre un thème d'un autre éditeur, choisissez **Importer...** sur **Thèmes syntaxiques personnalisés** et donnez un nom au thème. Chaque importation crée un nouveau thème. L'importation accepte :

| Fichier | Remarques |
|---|---|
| Visual Studio `.vssettings` | Les couleurs du code. L'arrière-plan de Plain Text détermine clair ou sombre. Les couleurs réglées sur automatique viennent du thème Visual Studio Light ou Dark. |
| Visual Studio `.vstheme` | Uniquement les couleurs Text Editor. Le format ne connaît pas le gras ; rien n'est donc en gras. |
| Thème de couleurs VS Code `.json` | Son `type` détermine clair ou sombre. Un type de code que le thème laisse sans couleur reçoit la couleur de Light+ ou Dark+, et non la couleur du texte brut. |

Une extension VS Code (`.vsix`) n'est pas lue. Décompressez-la et importez le fichier `.json` de son dossier `themes`. Un fichier `.tmTheme` n'est pas lu non plus.

**Renommer** et **Supprimer** se trouvent sur la même page ; la suppression demande d'abord confirmation. Si vous supprimez le thème en cours d'utilisation, l'éditeur revient à LightPlus ou DarkPlus.

Ces étapes ont été vérifiées dans une version de test de 6.0.0 sous macOS au moyen de l'automatisation de l'IDE, et non à la main. La fenêtre **Modifier les couleurs** elle-même n'a pas été ouverte.

**Outils > Options > Editeur de texte > Surlignement** change les couleurs autour du code : l'arrière-plan et le texte normal, la sélection, les numéros de ligne, les marqueurs et la règle de colonne. Son bouton d'importation reprend ces couleurs d'un fichier `.vssettings` de Visual Studio et ignore les couleurs du code. L'importation n'a pas été essayée.

Ces paramètres ne changent que les couleurs. La complétion, les erreurs et la navigation n'en dépendent pas.

## Si un fichier n'a pas de couleurs {#if-a-file-has-no-colors}

Le langage d'un fichier est reconnu à son extension ; vérifiez donc d'abord celle-ci. Une solution en Mode restreint n'a qu'une coloration de base ; voir [Votre premier projet](first-project.md#open-a-project-you-already-have).
