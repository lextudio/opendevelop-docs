# AddIns

Les AddIns ajoutent des fonctionnalités à OpenDevelop, comme un concepteur ou un langage. OpenDevelop en est livré avec beaucoup. Le **Gestionnaire d'AddIns** en installe d'autres et peut aussi les mettre à jour et les supprimer.

Ouvrez-le avec **Outils > Gestionnaire d'AddIns**.

![Le Gestionnaire d'AddIns](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Publier un complément](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Les listes {#the-lists}

Le gestionnaire comporte trois listes :

- **Installé** montre les AddIns que vous avez installés. Sélectionnez **Voir les Add-Ins pré-installés** pour voir aussi ceux livrés avec OpenDevelop.
- **Disponible** montre les AddIns que vous pouvez installer.
- **Mises à jour** montre les versions plus récentes des AddIns que vous avez.

Saisissez du texte dans la zone **Rechercher** pour restreindre une liste.

## Installer un AddIn {#install-an-addin}

Sélectionnez un AddIn dans **Disponible** et choisissez **Installer**. Pour installer un AddIn à partir d'un fichier, choisissez **Installer depuis un fichier** et sélectionnez son fichier `.odaddin` ou `.addin`. Quand vous ouvrez un fichier `.odaddin` avec **Fichier > Ouvrir > Fichier**, OpenDevelop demande aussi s'il faut l'installer ; je ne l'ai pas essayé. Une modification prend effet après le redémarrage d'OpenDevelop. Un AddIn se désactive avec **Désactiver** et se supprime avec **Désinstaller**.

## D'où viennent les AddIns {#where-addins-come-from}

Le gestionnaire répertorie les AddIns publiés sur GitHub par des dépôts auxquels vous faites confiance. OpenDevelop 6.0 approuve `lextudio/opendevelop-addins` dès le début. Ajoutez-en d'autres dans **Outils > Options > Add-Ins > Dépôts approuvés**, sous la forme `owner/repository`. **Outils > Options > Add-Ins > Général** propose l'option de recherche automatique des mises à jour.

Un AddIn s'exécute à l'intérieur d'OpenDevelop avec tous vos droits ; il peut donc faire tout ce que vous pouvez faire. N'approuvez que les dépôts dont vous connaissez les auteurs.

Un AddIn qui ne prend pas en charge votre système est refusé à l'installation, avec un message qui nomme les systèmes pris en charge.

## AddIns du dépôt opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Le dépôt `lextudio/opendevelop-addins` publie les AddIns qui ne sont pas livrés dans le package d'OpenDevelop, comme un client HTTP, un profileur, la couverture de code, les projets C++ et le Workflow Designer. Ils sont moins stables et bénéficient de moins de support que les AddIns livrés avec OpenDevelop. [AddIns supplémentaires (préversion)](extra-addins.md) les énumère avec ce qui a été observé lors des essais.

## Écrire le vôtre {#write-your-own}

Voir le [guide d'extensibilité](../extensibility/README.md).
