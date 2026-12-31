# Raccourcis clavier

À partir de la 6.0.1, vous choisissez un schéma de touches dans **Outils > Options > Général > Clavier**, sous **Schéma** :

- **Visual Studio** est le schéma par défaut, y compris après une mise à jour. Ses touches figurent dans les premiers tableaux, à partir de [Fichiers](#files).
- **[SharpDevelop](#sharpdevelop)** reprend les touches de la 6.0.0. Choisissez-le pour les retrouver.
- **[Rider](#rider)** reprend les touches de ce programme.

Les raccourcis que vous avez modifiés vous-même sont conservés. Vous pouvez modifier n'importe quel raccourci sur la même page et enregistrer vos touches comme votre propre schéma.

Une virgule signifie une touche après l'autre, un point-virgule sépare deux touches qui font la même chose, et `/` sépare les commandes d'une ligne. Un tiret signifie qu'il n'y a pas de touche. Les claviers et les environnements de bureau peuvent intercepter certaines touches : voir [macOS](#macos), [Linux](#linux) et [Windows](#windows).

## Fichiers {#files}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Créer un fichier | **Fichier > Nouveau > Fichier** | Ctrl+N | Cmd+N |
| Créer une solution | **Fichier > Nouveau > Solution** | Ctrl+Maj+N | Cmd+Maj+N |
| Ajouter un nouvel élément à un projet | **Ajouter > Nouvel élément** | Ctrl+Maj+A | Cmd+Maj+A |
| Ajouter un fichier existant à un projet | **Ajouter > Élément existant** | Alt+Maj+A | Cmd+Option+A |
| Ouvrir un fichier | **Fichier > Ouvrir > Fichier** | Ctrl+O | Cmd+O |
| Ouvrir un projet ou une solution | **Fichier > Ouvrir > Projet/Solution** | Ctrl+Maj+O | Cmd+Maj+O |
| Enregistrer | **Fichier > Enregistrer** | Ctrl+S | Cmd+S |
| Enregistrer tout | **Fichier > Enregistrer Tout** | Ctrl+Maj+S | Cmd+Maj+S |
| Fermer le fichier | **Fichier > Fermer > Fichier** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Fermer la solution | **Fichier > Fermer > Solution** | Ctrl+Maj+F4 | Cmd+Maj+F4 |
| Recharger le fichier depuis le disque | **Fichier > Recharger le fichier** | – | – |
| Imprimer | **Fichier > Imprimer** | Ctrl+P | Cmd+P |

## Modification {#editing}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Défaire, refaire | **Editer > Défaire**, **Editer > Refaire** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Couper, copier, coller | **Editer > Couper**, **Copier**, **Coller** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Coller depuis l'historique du presse-papiers | **Editer > Insérer > Coller depuis le presse-papier circulaire** | Ctrl+Maj+V | Cmd+Maj+V |
| Insérer un nouveau GUID | **Editer > Insérer > Insérer un nouveau GUID** | Ctrl+Maj+G | Cmd+Maj+G |
| Tout sélectionner | **Editer > Sélectionner tout** | Ctrl+A | Cmd+A |
| Supprimer la ligne | **Supprimer la ligne** | Ctrl+Maj+L | Cmd+Maj+L |
| Entourer la sélection de code | **Editer > Format > Entourer de** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Mettre la sélection en commentaire | **Editer > Format > Commentaires** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Indenter | **Editer > Format > Indenter** | Ctrl+I | Cmd+I |
| Reformater | **Editer > Format > Reformater** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Supprimer et trier les directives using | **Supprimer et trier les directives using** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Afficher les correctifs rapides | L'ampoule | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Réduire ou développer le bloc au point d'insertion | **Editer > Mode plan > Basculer le mode plan** | Ctrl+M, Ctrl+M | Cmd+Maj+M |
| Réduire ou développer tous les blocs | **Editer > Mode plan > Activer/Désactiver tout le mode plan** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Réduire les corps de méthodes | **Editer > Mode plan > Afficher uniquement les définitions** | Ctrl+M, Ctrl+O | Cmd+Maj+P |

## Recherche et navigation {#search-and-navigation}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Rechercher | **Rechercher > Rechercher** | Ctrl+Maj+F | Cmd+Maj+F |
| Trouver la correspondance suivante | **Rechercher > Rechercher suivant** | F3 | F3 |
| Remplacer | **Rechercher > Remplacer** | Ctrl+H; Ctrl+Maj+H | Cmd+Maj+H |
| Aller à une ligne, un type ou un fichier | **Rechercher > Aller à** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Aller à la définition | **Rechercher > Aller à la définition** | F12 | F12 |
| Aller à la définition du type | **Atteindre la définition du type** | – | – |
| Trouver toutes les utilisations | **Rechercher > Trouver les références** | Maj+F12 | Maj+F12 |
| Trouver les appelants | **Rechercher les appelants** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Aller à l'implémentation | **Rechercher > Atteindre l'implémentation** | Ctrl+F12 | Cmd+F12 |
| Trouver les symboles dérivés | **Rechercher > Trouver les symboles dérivés** | F6 | F6 |
| Trouver les symboles de base | **Rechercher > Trouver les symboles de base** | Alt+Home | Option+Home |
| Aller à l'accolade correspondante | **Rechercher > Accolade correspondante** | Ctrl+] | Cmd+] |
| Revenir en arrière, avancer | **Navigation arrière**, **Naviguation avant** | Ctrl+- / Ctrl+Maj+- | Cmd+- / Cmd+Maj+- |
| Renommer un symbole | **Rechercher > Renommer** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Poser ou retirer un marque-page | **Rechercher > Activer/Désactiver un marque-page** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Aller au marque-page suivant ou précédent | **Rechercher > Marque-page suivant**, **Marque-page précédent** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Retirer tous les marque-pages | **Rechercher > Effacer les marque-pages** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Génération et débogage {#building-and-debugging}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Générer la solution | **Construire > Construire la solution** | Ctrl+Maj+B | Cmd+Maj+B |
| Regénérer la solution | **Construire > Reconstruire la solution** | Alt+F8 | Option+F8 |
| Générer ou regénérer le projet sélectionné | Les commandes du projet dans le menu **Construire** | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Arrêter une génération en cours | **Construire > Interrompre la construction** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Exécuter, ou continuer après un arrêt | **Déboguer > Exécuter**, **Continuer le débogage** | F5 / F5 | F5 / F5 |
| Exécuter sans le débogueur | **Déboguer > Exécuter sans débogueur** | Ctrl+F5 | Option+F5 |
| Exécuter la dernière génération | **Déboguer > Exécuter le dernier build** | Ctrl+Maj+F5 | Cmd+Maj+F5 |
| Arrêter le programme | **Déboguer > Arrêter le processus** | Maj+F5 | Maj+F5 |
| Interrompre le programme | **Déboguer > Interrompre** | Ctrl+Alt+Break | Cmd+Option+Break |
| S'attacher à un programme en cours d'exécution | **Déboguer > Attacher au processus** | Ctrl+Alt+P | Cmd+Option+P |
| Appliquer les modifications du code au programme en cours d'exécution | **Appliquer les modifications Hot Reload** | Alt+F10 | Option+F10 |
| Pas-à-pas principal, détaillé, sortant | **Déboguer > Pas-à-pas principal**, **Pas-à-pas détaillé**, **Pas-à-pas sortant** | F10 / F11 / Maj+F11 | F10 / F11 / Maj+F11 |
| Effectuer un pas-à-pas détaillé dans un seul appel de la ligne | **Pas à pas détaillé spécifique** | Maj+Alt+F11 | Maj+Option+F11 |
| Poser ou retirer un point d'arrêt | **Déboguer > Activer/Désactiver un point d'arrêt** | F9 | F9 |
| Exécuter jusqu'à la ligne du point d'insertion pendant le débogage (à partir de la 6.0.1) | **Exécuter jusqu'au curseur** | Ctrl+F10 | Cmd+F10 |
| Exécuter jusqu'à la ligne du point d'insertion en ignorant les points d'arrêt | **Forcer l'exécution jusqu'au curseur** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Exécuter ensuite l'instruction d'une autre ligne | **Définir l'instruction suivante** | Ctrl+Maj+F10 | Cmd+Maj+F10 |
| Revenir à la ligne qui sera exécutée ensuite | **Afficher l'instruction suivante** | Alt+Num * | Option+Num * |
| Examiner une valeur pendant que le programme est arrêté | **Espion express** | Maj+F9 | Maj+F9 |
| Envoyer du code à [C# ou F# Interactive](interactive.md) | **Editer > Envoyer à C# Interactive**, **Envoyer à F# Interactive** | Alt+Enter | Option+Enter |
| Surveiller une expression | **Déboguer > Ajouter une expression espion** | Ctrl+F7 | Cmd+F7 |

À partir de la 6.0.1, Maj+F10 ou la touche Menu ouvre le menu contextuel dans le volet **Projets** et dans les volets du débogueur. Dans l'éditeur, le menu s'ouvre au point d'insertion.

## Fenêtres et volets {#windows-and-pads}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Afficher le volet Propriétés | **Affichage > Propriétés** | F4 | F4 |
| Afficher le volet Projets | **Affichage > Projets** | Ctrl+Alt+L | Cmd+Option+L |
| Afficher le volet Outils | **Affichage > Outils** | Ctrl+Alt+X | Cmd+Option+X |
| Afficher le volet Sortie | **Affichage > Sortie** | Ctrl+Alt+O | Cmd+Option+O |
| Afficher le volet Structure du document | **Affichage > Structure du document** | Ctrl+Alt+T | Cmd+Option+T |
| Afficher la Liste d'erreurs | **Affichage > Liste d'erreurs** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Afficher la Liste des tâches | **Affichage > Liste des tâches** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Afficher le volet Résultats de la recherche | **Affichage > Outils > Résultats de la recherche** | – | – |
| Afficher le volet Marque-pages | **Affichage > Outils > Marque-pages** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Afficher le volet Tests unitaires | **Affichage > Outils > Tests unitaires** | – | – |
| Afficher le volet Modifications Git | **Affichage > Modifications Git** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Ouvrir le Git Workbench | **Git Workbench** | – | – |
| Afficher les volets du débogueur : Points d'arrêt, Pile des appels, Threads | **Affichage > Débogage** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Afficher les volets du débogueur : Modules chargés, Registres, Code Machine | **Affichage > Débogage** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Afficher les volets du débogueur : Processus, Console | **Affichage > Débogage** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Afficher le terminal | **Affichage > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Démarrer un autre terminal | **Affichage > Nouveau terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Aller à l'onglet suivant ou précédent | **Fenêtre > Fenêtre suivante**, **Fenêtre précédente** | Ctrl+Tab; Ctrl+F6 / Ctrl+Maj+Tab; Ctrl+Maj+F6 | Control+Tab; Cmd+F6 / Control+Maj+Tab; Cmd+Maj+F6 |
| Garder un onglet d'aperçu ouvert | **Fenêtre > Garder l'onglet ouvert** | Ctrl+Alt+Home | Cmd+Option+Home |
| Plein écran | **Plein écran** | Alt+Maj+Enter | Option+Maj+Enter |
| Afficher le code d'une conception Windows Forms | **Afficher Code** | F7 | F7 |
| Ouvrir les options | **Outils > Options** | – | – |
| Aide contextuelle | **Aide > Aide contextuelle** | F1 | F1 |
| Rubriques d'aide | **Aide > Rubriques d'aide** | Alt+F1 | Option+F1 |

## Schéma SharpDevelop {#sharpdevelop}

Ce sont les touches de la 6.0.0.

### Fichiers {#sd-files}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Créer un fichier | **Fichier > Nouveau > Fichier** | Ctrl+N | Cmd+N |
| Créer une solution | **Fichier > Nouveau > Solution** | Ctrl+Maj+N | Cmd+Maj+N |
| Ouvrir un fichier | **Fichier > Ouvrir > Fichier** | Ctrl+O | Cmd+O |
| Ouvrir un projet ou une solution | **Fichier > Ouvrir > Projet/Solution** | Ctrl+Maj+O | Cmd+Maj+O |
| Enregistrer | **Fichier > Enregistrer** | Ctrl+S | Cmd+S |
| Enregistrer tout | **Fichier > Enregistrer Tout** | Ctrl+Maj+S | Cmd+Maj+S |
| Fermer le fichier | **Fichier > Fermer > Fichier** | Ctrl+F4 | Cmd+F4 |
| Fermer la solution | **Fichier > Fermer > Solution** | Ctrl+Maj+F4 | Cmd+Maj+F4 |
| Recharger le fichier depuis le disque | **Fichier > Recharger le fichier** | Ctrl+Maj+U | Cmd+Maj+U |
| Imprimer | **Fichier > Imprimer** | Ctrl+P | Cmd+P |

### Édition {#sd-editing}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Défaire, refaire | **Editer > Défaire**, **Editer > Refaire** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Couper, copier, coller | **Editer > Couper**, **Copier**, **Coller** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Coller depuis l'historique du presse-papiers | **Editer > Insérer > Coller depuis le presse-papier circulaire** | Ctrl+Maj+V | Cmd+Maj+V |
| Insérer un nouveau GUID | **Editer > Insérer > Insérer un nouveau GUID** | Ctrl+Maj+G | Cmd+Maj+G |
| Tout sélectionner | **Editer > Sélectionner tout** | Ctrl+A | Cmd+A |
| Supprimer la ligne | **Supprimer la ligne** | Ctrl+D | Cmd+D |
| Entourer la sélection de code | **Editer > Format > Entourer de** | Ctrl+J | Cmd+J |
| Mettre la sélection en commentaire | **Editer > Format > Commentaires** | Ctrl+/ | Cmd+/ |
| Indenter | **Editer > Format > Indenter** | Ctrl+I | Cmd+I |
| Reformater | **Editer > Format > Reformater** | Ctrl+Maj+I | Cmd+Maj+I |
| Afficher les correctifs rapides | L'ampoule | Ctrl+T | Cmd+T |
| Réduire ou développer le bloc au point d'insertion | **Editer > Mode plan > Basculer le mode plan** | Ctrl+Maj+M | Cmd+Maj+M |
| Réduire ou développer tous les blocs | **Editer > Mode plan > Activer/Désactiver tout le mode plan** | Ctrl+Maj+L | Cmd+Maj+L |
| Réduire les corps de méthodes | **Editer > Mode plan > Afficher uniquement les définitions** | Ctrl+Maj+P | Cmd+Maj+P |

### Recherche et navigation {#sd-search-and-navigation}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Rechercher | **Rechercher > Rechercher** | Ctrl+Maj+F | Cmd+Maj+F |
| Trouver la correspondance suivante | **Rechercher > Rechercher suivant** | F3 | F3 |
| Remplacer | **Rechercher > Remplacer** | Ctrl+H | Control+H |
| Aller à une ligne, un type ou un fichier | **Rechercher > Aller à** | Ctrl+G | Cmd+G |
| Aller à la définition | **Rechercher > Aller à la définition** | Ctrl+Enter | Cmd+Enter |
| Trouver toutes les utilisations | **Rechercher > Trouver les références** | F12 | F12 |
| Aller à l'implémentation | **Rechercher > Atteindre l'implémentation** | Ctrl+F12 | Cmd+F12 |
| Trouver les symboles dérivés | **Rechercher > Trouver les symboles dérivés** | F6 | F6 |
| Trouver les symboles de base | **Rechercher > Trouver les symboles de base** | Maj+F6; Ctrl+F6 | Maj+F6; Cmd+F6 |
| Aller à l'accolade correspondante | **Rechercher > Accolade correspondante** | Ctrl+B | Cmd+B |
| Renommer un symbole | **Rechercher > Renommer** | Ctrl+R | Cmd+R |
| Poser ou retirer un marque-page | **Rechercher > Activer/Désactiver un marque-page** | Ctrl+M | Control+M |
| Aller au marque-page suivant ou précédent | **Rechercher > Marque-page suivant**, **Marque-page précédent** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Génération et débogage {#sd-building-and-debugging}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Générer la solution | **Construire > Construire la solution** | F8 | F8 |
| Regénérer la solution | **Construire > Reconstruire la solution** | Alt+F8 | Option+F8 |
| Générer ou regénérer le projet sélectionné | Les commandes du projet dans le menu **Construire** | F9 / Alt+F9 | F9 / Option+F9 |
| Arrêter une génération en cours | **Construire > Interrompre la construction** | Pause | Pause |
| Exécuter, ou continuer après un arrêt | **Déboguer > Exécuter**, **Continuer le débogage** | F5 / F5 | F5 / F5 |
| Exécuter sans le débogueur | **Déboguer > Exécuter sans débogueur** | Ctrl+F5 | Control+F5 |
| Exécuter la dernière génération | **Déboguer > Exécuter le dernier build** | Ctrl+Maj+F5 | Cmd+Maj+F5 |
| Arrêter le programme | **Déboguer > Arrêter le processus** | Maj+F5 | Maj+F5 |
| Pas-à-pas principal, détaillé, sortant | **Déboguer > Pas-à-pas principal**, **Pas-à-pas détaillé**, **Pas-à-pas sortant** | F10 / F11 / Maj+F11 | F10 / F11 / Maj+F11 |
| Effectuer un pas-à-pas détaillé dans un seul appel de la ligne | **Pas à pas détaillé spécifique** | Maj+Alt+F11 | Maj+Option+F11 |
| Poser ou retirer un point d'arrêt | **Déboguer > Activer/Désactiver un point d'arrêt** | F7 | F7 |
| Exécuter jusqu'à la ligne du point d'insertion pendant le débogage (à partir de la 6.0.1) | **Exécuter jusqu'au curseur** | Ctrl+F10 | Cmd+F10 |
| Exécuter jusqu'à la ligne du point d'insertion en ignorant les points d'arrêt | **Forcer l'exécution jusqu'au curseur** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Examiner une valeur pendant que le programme est arrêté | **Espion express** | Maj+F9 | Maj+F9 |
| Envoyer du code à [C# ou F# Interactive](interactive.md) | **Editer > Envoyer à C# Interactive**, **Envoyer à F# Interactive** | Alt+Enter | Option+Enter |
| Surveiller une expression | **Déboguer > Ajouter une expression espion** | Ctrl+F7 | Cmd+F7 |

### Fenêtres et volets {#sd-windows-and-pads}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Afficher le volet Propriétés | **Affichage > Propriétés** | F4 | F4 |
| Afficher le terminal | **Affichage > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Démarrer un autre terminal | **Affichage > Nouveau terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Aller à l'onglet suivant ou précédent | **Fenêtre > Fenêtre suivante**, **Fenêtre précédente** | Ctrl+Tab / Ctrl+Maj+Tab | Control+Tab / Control+Maj+Tab |
| Garder un onglet d'aperçu ouvert | **Fenêtre > Garder l'onglet ouvert** | Ctrl+Alt+Home | Cmd+Option+Home |
| Aide contextuelle | **Aide > Aide contextuelle** | F1 | F1 |
| Rubriques d'aide | **Aide > Rubriques d'aide** | Alt+F1 | Option+F1 |

## Schéma Rider {#rider}

Seules les commandes qui ont une touche dans ce schéma sont répertoriées.

### Fichiers {#rider-files}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Créer un fichier | **Fichier > Nouveau > Fichier** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Ouvrir un fichier | **Fichier > Ouvrir > Fichier** | Ctrl+O | Cmd+O |
| Ouvrir un projet ou une solution | **Fichier > Ouvrir > Projet/Solution** | Ctrl+Maj+O | Cmd+Maj+O |
| Enregistrer | **Fichier > Enregistrer** | Ctrl+S | Cmd+S |
| Enregistrer tout | **Fichier > Enregistrer Tout** | Ctrl+Maj+S | Cmd+Maj+S |
| Fermer le fichier | **Fichier > Fermer > Fichier** | Ctrl+F4 | Cmd+F4 |
| Fermer la solution | **Fichier > Fermer > Solution** | Ctrl+Maj+F4 | Cmd+Maj+F4 |
| Imprimer | **Fichier > Imprimer** | Ctrl+P | Cmd+P |

### Édition {#rider-editing}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Défaire, refaire | **Editer > Défaire**, **Editer > Refaire** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Couper, copier, coller | **Editer > Couper**, **Copier**, **Coller** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Coller depuis l'historique du presse-papiers | **Editer > Insérer > Coller depuis le presse-papier circulaire** | Ctrl+Maj+V | Cmd+Maj+V |
| Insérer un nouveau GUID | **Editer > Insérer > Insérer un nouveau GUID** | Ctrl+Maj+G | Cmd+Maj+G |
| Tout sélectionner | **Editer > Sélectionner tout** | Ctrl+A | Cmd+A |
| Entourer la sélection de code | **Editer > Format > Entourer de** | Ctrl+Alt+T | Cmd+Option+T |
| Mettre la sélection en commentaire | **Editer > Format > Commentaires** | Ctrl+/ | Cmd+/ |
| Indenter | **Editer > Format > Indenter** | Ctrl+Alt+I | Cmd+Option+I |
| Reformater | **Editer > Format > Reformater** | Ctrl+Alt+L | Cmd+Option+L |
| Afficher les correctifs rapides | L'ampoule | Alt+Enter | Option+Enter |
| Réduire ou développer le bloc au point d'insertion | **Editer > Mode plan > Basculer le mode plan** | Ctrl+. | Cmd+. |
| Réduire ou développer tous les blocs | **Editer > Mode plan > Activer/Désactiver tout le mode plan** | Ctrl+Maj+Num - | Cmd+Maj+Num - |
| Réduire les corps de méthodes | **Editer > Mode plan > Afficher uniquement les définitions** | Ctrl+Maj+P | Cmd+Maj+P |

### Recherche et navigation {#rider-search-and-navigation}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Rechercher | **Rechercher > Rechercher** | Ctrl+Maj+F | Cmd+Maj+F |
| Trouver la correspondance suivante | **Rechercher > Rechercher suivant** | F3 | F3 |
| Remplacer | **Rechercher > Remplacer** | Ctrl+R; Ctrl+Maj+R | Cmd+R; Cmd+Maj+R |
| Aller à une ligne, un type ou un fichier | **Rechercher > Aller à** | Ctrl+G; Ctrl+N; Ctrl+Maj+N | Cmd+G; Cmd+N; Cmd+Maj+N |
| Aller à la définition | **Rechercher > Aller à la définition** | Ctrl+B | Cmd+B |
| Aller à la définition du type | **Atteindre la définition du type** | Ctrl+Maj+B | Cmd+Maj+B |
| Trouver toutes les utilisations | **Rechercher > Trouver les références** | Alt+F7 | Option+F7 |
| Aller à l'implémentation | **Rechercher > Atteindre l'implémentation** | Ctrl+Alt+B | Cmd+Option+B |
| Trouver les symboles dérivés | **Rechercher > Trouver les symboles dérivés** | F6 | F6 |
| Trouver les symboles de base | **Rechercher > Trouver les symboles de base** | Ctrl+U | Cmd+U |
| Aller à l'accolade correspondante | **Rechercher > Accolade correspondante** | Ctrl+Maj+M | Cmd+Maj+M |
| Revenir en arrière, avancer | **Navigation arrière**, **Naviguation avant** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Renommer un symbole | **Rechercher > Renommer** | Maj+F6 | Maj+F6 |
| Poser ou retirer un marque-page | **Rechercher > Activer/Désactiver un marque-page** | F11 | F11 |

### Génération et débogage {#rider-building-and-debugging}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Générer la solution | **Construire > Construire la solution** | Ctrl+F9 | Cmd+F9 |
| Arrêter une génération en cours | **Construire > Interrompre la construction** | Pause | Pause |
| Exécuter, ou continuer après un arrêt | **Déboguer > Exécuter**, **Continuer le débogage** | Maj+F9 / F9 | Maj+F9 / F9 |
| Exécuter sans le débogueur | **Déboguer > Exécuter sans débogueur** | Maj+F10 | Maj+F10 |
| Exécuter la dernière génération | **Déboguer > Exécuter le dernier build** | Ctrl+Maj+F5 | Cmd+Maj+F5 |
| Arrêter le programme | **Déboguer > Arrêter le processus** | Ctrl+F2 | Cmd+F2 |
| S'attacher à un programme en cours d'exécution | **Déboguer > Attacher au processus** | Ctrl+Alt+F5 | – |
| Pas-à-pas principal, détaillé, sortant | **Déboguer > Pas-à-pas principal**, **Pas-à-pas détaillé**, **Pas-à-pas sortant** | F8 / F7 / Maj+F8 | F8 / F7 / Maj+F8 |
| Effectuer un pas-à-pas détaillé dans un seul appel de la ligne | **Pas à pas détaillé spécifique** | Maj+F7 | Maj+F7 |
| Poser ou retirer un point d'arrêt | **Déboguer > Activer/Désactiver un point d'arrêt** | Ctrl+F8 | Cmd+F8 |
| Exécuter jusqu'à la ligne du point d'insertion pendant le débogage (à partir de la 6.0.1) | **Exécuter jusqu'au curseur** | Alt+F9 | Option+F9 |
| Exécuter jusqu'à la ligne du point d'insertion en ignorant les points d'arrêt | **Forcer l'exécution jusqu'au curseur** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Examiner une valeur pendant que le programme est arrêté | **Espion express** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Envoyer du code à [C# ou F# Interactive](interactive.md) | **Editer > Envoyer à C# Interactive**, **Envoyer à F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Surveiller une expression | **Déboguer > Ajouter une expression espion** | Ctrl+F7 | Cmd+F7 |

### Fenêtres et volets {#rider-windows-and-pads}

| Pour | Commande | Windows, Linux | macOS |
|---|---|---|---|
| Afficher le volet Propriétés | **Affichage > Propriétés** | F4 | F4 |
| Afficher le volet Projets | **Affichage > Projets** | Alt+1 | Cmd+1 |
| Afficher le volet Sortie | **Affichage > Sortie** | Alt+4 | Cmd+4 |
| Afficher le volet Structure du document | **Affichage > Structure du document** | Alt+7 | Cmd+7 |
| Afficher la Liste d'erreurs | **Affichage > Liste d'erreurs** | Alt+6 | Cmd+6 |
| Afficher le volet Résultats de la recherche | **Affichage > Outils > Résultats de la recherche** | Alt+3 | Cmd+3 |
| Afficher le volet Marque-pages | **Affichage > Outils > Marque-pages** | Maj+F11 | Maj+F11 |
| Afficher le volet Tests unitaires | **Affichage > Outils > Tests unitaires** | Alt+Maj+8 | Cmd+Maj+8 |
| Afficher le volet Modifications Git | **Affichage > Modifications Git** | Alt+0 | Cmd+0 |
| Ouvrir le Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Afficher les volets du débogueur : Points d'arrêt, Pile des appels, Threads | **Affichage > Débogage** | Ctrl+Maj+F8 / – / – | Cmd+Maj+F8 / – / – |
| Afficher le terminal | **Affichage > Terminal** | Alt+F12 | Option+F12 |
| Démarrer un autre terminal | **Affichage > Nouveau terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Aller à l'onglet suivant ou précédent | **Fenêtre > Fenêtre suivante**, **Fenêtre précédente** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Maj+Tab | Option+Right; Control+Tab / Option+Left; Control+Maj+Tab |
| Garder un onglet d'aperçu ouvert | **Fenêtre > Garder l'onglet ouvert** | Ctrl+Alt+Home | Cmd+Option+Home |
| Ouvrir les options | **Outils > Options** | Ctrl+Alt+S | Cmd+Option+S |
| Aide contextuelle | **Aide > Aide contextuelle** | F1 | F1 |
| Rubriques d'aide | **Aide > Rubriques d'aide** | Alt+F1 | Option+F1 |

## macOS {#macos}

Dans les tableaux, la colonne macOS nomme les touches comme sur un Mac. La touche Control fonctionne là où la touche Command fonctionne ; une touche dont macOS réserve la combinaison avec Command est donc écrite avec Control.

- Les touches F pilotent le Mac tant que vous ne maintenez pas Fn ou que vous n’activez pas **Utiliser les touches F1, F2, etc. comme des touches de fonction standard** dans les réglages du clavier de macOS.
- macOS affiche le bureau avec F11. Changez cette touche dans les réglages du clavier, ou donnez une autre touche à la commande.
- Un clavier Mac n’a ni touche Pause ni touche Attn.

## Linux {#linux}

Linux a les mêmes touches que Windows. L’environnement de bureau peut intercepter une touche avant qu’OpenDevelop ne la reçoive. Par exemple, sous Ubuntu, Ctrl+Alt+T ouvre un terminal, Ctrl+Alt+L peut verrouiller l’écran, Ctrl+Alt+F10 n’arrive pas, Ctrl+Alt+Left et Ctrl+Alt+Right peuvent changer d’espace de travail, et Alt+F7, Alt+F8 et Alt+F10 déplacent, redimensionnent et agrandissent les fenêtres. Donnez une autre touche à la commande dans **Outils > Options > Général > Clavier**, ou changez la touche du bureau.

## Windows {#windows}

AltGr avec une lettre saisit toujours son caractère. Pour un raccourci avec Ctrl+Alt, utilisez la touche Alt de gauche.
