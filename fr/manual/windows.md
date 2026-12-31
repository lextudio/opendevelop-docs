# Fenêtres, volets et dispositions

La fenêtre de l'IDE est faite de **volets** autour de l'éditeur. Le volet Projets, le volet Propriétés et le volet Sortie sont des volets. Une **disposition** est un agencement de ceux-ci.

Certaines parties de cette page proviennent de la lecture du code source d'OpenDevelop et n'ont pas été essayées dans l'IDE. Ces parties le signalent.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Découvrir OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Afficher et masquer un volet {#show-and-hide-a-pad}

Le menu **Affichage** répertorie les volets : Outils, Structure du document, Erreurs, Liste des tâches, Sortie, Propriétés (F4), Projets, Console de gestion des packages et Vignettes du Concepteur WPF. L'élément **Outils** en dessous en contient d'autres : Résultats de la recherche, Marque-pages, Affichage de la définition, Tests unitaires et Requête XPath. L'élément **Déboguer** contient les volets de débogage : Points d'arrêt, Pile des appels, Console, Modules chargés, Variables locales, Threads et Espions. **Terminal**, [C# Interactive et F# Interactive](interactive.md) sont aussi dans le menu Affichage.

Un volet qui n'est pas ouvert n'apparaît pas dans la fenêtre. Choisissez son élément dans le menu Affichage pour l'afficher. Le bouton de fermeture de la barre de titre d'un volet le masque de nouveau. Un volet que vous avez masqué se rouvre de son propre côté, comme le Terminal en bas. Dans une fenêtre neuve, le volet Structure du document est masqué sur le côté gauche et les volets Résultats de la recherche, Marque-pages et Affichage de la définition sont masqués en bas.

D'après le code source, la barre de titre d'un volet a trois boutons :

- La flèche ouvre un menu avec les commandes Float, Detach to window, Dock, Auto hide et Hide. Vérifiez les noms exacts à l'écran.
- L'épingle active et désactive le masquage automatique. Un volet qui se masque automatiquement se replie sur le bord de la fenêtre.
- La croix ferme le volet.

Faites glisser un volet vers un autre côté de la fenêtre ou laissez-le flotter. La bibliothèque d'ancrage le permet et rien dans OpenDevelop ne le désactive ; cela n'a pas été essayé. Il n'y a pas de commande qui réinitialise un seul volet.

Sous macOS et Linux, vous pouvez aussi faire sortir un volet ou un document dans une fenêtre flottante, déplacer cette fenêtre par son unique onglet et l'ancrer de nouveau, y compris dans une autre fenêtre flottante. Avec Wayland sous Linux, un programme ne peut pas choisir où se placent ses fenêtres. Un volet flottant se rouvre donc à un endroit choisi par le système ; sa taille, son ancrage et son masquage automatique sont conservés.

Lorsque vous fermez le dernier onglet d'un groupe ou d'une fenêtre, le document que vous utilisiez auparavant devient actif, de sorte que les commandes du menu **Fenêtre** restent disponibles.

## Dispositions {#layouts}

Une disposition est l'agencement des volets, enregistré sous un nom. Les dispositions sont dans le menu **Fenêtre** d'OpenDevelop 6.0 :

| Élément de menu | Ce qu'il fait |
|---|---|
| **Enregistrer la disposition des fenêtres...** | Enregistre l'agencement actuel sous un nom que vous saisissez. |
| **Appliquer la disposition des fenêtres** | Un sous-menu. Il répertorie **Par défaut**, **Disposition du décompilateur** et **Documents uniquement**, puis les dispositions que vous avez enregistrées. |
| **Gérer les dispositions des fenêtres...** | Ouvre une fenêtre pour vos dispositions enregistrées. |
| **Réinitialiser la disposition des fenêtres** | Revient à l'agencement standard. |

À partir de la version 6.0.1, pour retrouver votre propre disposition après **Documents uniquement** ou une disposition enregistrée, choisissez de nouveau la disposition cochée. Les changements que vous avez apportés aux volets entre-temps sont perdus.

L'ancienne liste de la barre d'outils qui indiquait **Default layout**, et l'entrée **&lt;Edit&gt;** avec sa fenêtre **Edit layouts**, ne sont pas dans cette version.

Ces étapes ont été essayées avec une version de test de 6.0.0 sous macOS au moyen de l'automatisation de l'IDE, qui fait ce que font les éléments de menu sans leurs fenêtres. Je n'ai pas ouvert à la souris **Enregistrer la disposition des fenêtres...**, **Gérer les dispositions des fenêtres...** ni le sous-menu **Appliquer la disposition des fenêtres** ; les noms du sous-menu viennent de la liste des menus de l'automatisation :

- Avec les volets Projets, Propriétés et Liste des tâches ouverts, j'ai enregistré la disposition sous le nom `Mine`. J'ai ensuite masqué tous les volets. La fenêtre ne montrait que les barres d'outils et la zone de l'éditeur. L'application de `Mine` a ramené les trois volets à leur place.
- **Documents uniquement** a masqué tous les volets de la même façon.
- Le renommage et la suppression d'une disposition ont fonctionné, et la liste enregistrée a suivi. L'application d'un nom qui n'existe pas a signalé un échec et n'a rien changé.
- **Réinitialiser la disposition des fenêtres** a remis les onglets Projets, Tests unitaires et Outils à gauche, le volet Propriétés à droite et a gardé la Liste des tâches en bas, comme dans la disposition Par défaut. Le volet Liste des tâches ouvert est resté ouvert.

Autres constats de la même version :

- Une disposition que j'avais enregistrée était toujours répertoriée après la fermeture de l'IDE et son redémarrage avec le même dossier de paramètres, et son application a signalé une réussite.
- Le passage à la **Disposition du décompilateur** a placé les onglets Projets, Boîte à outils et Tests unitaires à gauche, le volet Rechercher au-dessus de l'éditeur, les onglets Propriétés et Chat à droite, et les volets Analyser, Liste d'erreurs, Sortie et Liste des tâches en bas.
- J'ai débogué un petit programme console jusqu'à un point d'arrêt. Pendant la session, la disposition active s'appelait Debug, et après l'arrêt de la session elle était de nouveau Default.

Ce que je n'ai pas essayé : ouvrir **Enregistrer la disposition des fenêtres...** et **Gérer les dispositions des fenêtres...** à la souris. Quand j'ai lancé ces commandes depuis l'automatisation de l'IDE, aucune fenêtre n'est apparue ; je n'ai donc pas pu voir à quoi elles ressemblent. Les menus eux-mêmes sont des fenêtres contextuelles sur lesquelles mon outil de test ne peut pas cliquer.

## Plein écran {#full-screen}

**Affichage > Plein écran** fait couvrir à la fenêtre tout l'écran principal sans cadre. Choisissez-le de nouveau pour quitter. Il n'a pas de raccourci. Cela vient du code source ; l'aspect sous macOS n'a pas été vérifié.

## Où sont stockées les dispositions {#where-layouts-are-stored}

Les dispositions enregistrées sont des fichiers dans le dossier `layouts/saved` du dossier de paramètres. Un fichier, `Index.xml`, les répertorie, et chaque disposition est un fichier au nom généré, comme `27bb7569974c484eadfeae97ace0019a.xml`. L'agencement intégré est `layouts/Default.xml`.

| Système | Dossier de paramètres |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Je n'ai examiné les fichiers que dans le dossier de paramètres d'une exécution de test sous macOS ; les dossiers Windows et Linux viennent du code source. L'option de démarrage `-configdir:<folder>` déplace tout le dossier de paramètres.
