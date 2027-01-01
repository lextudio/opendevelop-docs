# La fenêtre Options

**Outils > Options** ouvre la fenêtre des paramètres d'OpenDevelop. Une arborescence à gauche répertorie les pages, regroupées en catégories, et la page sélectionnée s'affiche à droite. Dans ce manuel, **Outils > Options > Editeur de texte > Général** signifie : ouvrez la fenêtre, sélectionnez **Editeur de texte**, puis **Général**.

Les pages affichées dépendent de votre système et des [AddIns](addins.md) que vous avez. **macOS Window**, par exemple, n'existe que sous macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Découvrir OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Général {#general}

| Page | Ce qu'elle définit |
|---|---|
| **Langue de l'interface** | La langue des menus et des fenêtres. À partir de la version 6.0.1, chaque langue a son propre nom dans la liste. À partir de la version 6.0.2, un [bouton dans la ligne de menus](installation.md#language-of-the-ide) offre le même choix. |
| **Style visuel** | Le style visuel, la barre d'état et les barres d'outils, et l'emplacement des onglets de document. |
| **Thème de l'IDE** | Le thème clair, sombre ou bleu des fenêtres. Voir [Polices, couleurs et thèmes](appearance.md). |
| **Clavier** | Les raccourcis et, à partir de la version 6.0.1, le schéma de clavier. Voir [Raccourcis clavier](shortcuts.md). |
| **Projets et Solutions** | La manière dont les projets sont générés. Voir [Génération](building.md#build-options). |
| **.NET SDK** | Le SDK qui génère, débogue et teste vos projets. Voir [Installer OpenDevelop](installation.md#choose-the-net-sdk). |
| **Charger/Sauver** | Le chargement des données utilisateur, la détection des modifications faites hors de l'IDE, l'encodage de fichier par défaut et l'envoi ou non des fichiers supprimés à la [corbeille](projects.md#delete). |
| **Fenêtre de sortie** | Le format, le retour automatique à la ligne et la police du volet **Sortie**. |
| **Liste des tâches** | Les balises de commentaires que le volet **Liste des tâches** rassemble. |
| **Mises à jour** | La recherche de versions plus récentes. Voir [Installer OpenDevelop](installation.md#updates). |

Une nouvelle **Langue de l'interface** s'applique sans redémarrage à la barre de menus, aux titres des volets, à la barre d'état, au navigateur d'assemblys et au volet **Chat**. J'ai basculé entre l'anglais, le chinois simplifié et le japonais sous macOS. Quelques textes conservent l'ancienne langue jusqu'au redémarrage, comme le message du Mode restreint déjà affiché dans la barre d'état et le total du volet **Tests unitaires**.

**macOS Window** et **Terminal** sont décrits dans [Polices, couleurs et thèmes](appearance.md). La catégorie contient aussi **Fonctionnalités en préversion**.

## Codage {#coding}

**Génération de code**, **Editer les en-têtes standards** et **Modèles de code**. Les modèles sont décrits dans [Modifier du code](editor.md#code-templates).

## Editeur de texte {#text-editor}

**Complétion de code**, **Général**, **Marqueurs et Règles** et **Comportement** sont décrits dans [Modifier du code](editor.md#display-options). **Thème syntaxique** et **Surlignement** sont décrits dans [Polices, couleurs et thèmes](appearance.md). La catégorie contient aussi **Polices et couleurs**, **Options XML**, **Schémas XML** et **Editeur WPF**.

## Outils {#tools}

**Signature iOS**, **Signature Android** et **Signature Windows** conservent vos équipes, clés et certificats. Voir [Publier un programme](publishing.md#signing) et [Signer une application iOS](ios-apps.md#sign-the-app).

**Outils Externes** répertorie les programmes que vous lancez depuis OpenDevelop. **Références du service** définit le chemin de l'outil qui crée les références de service. **Tests unitaires** contient les options du [volet Tests unitaires](unit-testing.md).

## Gestion des packages {#package-management}

**Général** et **Sources de packages**. Voir [Génération](building.md#packages).

## Add-Ins {#addins}

**Général** et **Dépôts approuvés**. Voir [AddIns](addins.md).

## Débogage {#debugging}

**Général** peut appliquer les modifications du Rechargement à chaud à chaque enregistrement ; voir [Débogage](debugging.md#change-code-while-it-runs). La catégorie contient aussi **Symboles**.

## Concepteurs et contrôle de version {#designers-and-version-control}

**Concepteur Windows Forms** comporte les pages **Général**, **Options de la grille** et **Modèle de localisation**. **Surface du concepteur** contient les options du concepteur WPF, et **Git AddIn** celles des commandes Git. Voir [Concepteurs visuels](designers.md) et [Git](git.md).
