# Empaqueter et publier

Les extensions sont publiées sous forme de fichiers `.odaddin` sur les GitHub Releases. Il n'y a ni inscription ni approbation centralisée.

Les extensions nécessitent OpenDevelop 6.0.0 ou ultérieur ; indiquez-le donc dans votre README et vos notes de version.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Publier un complément](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Créer le package {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Le résultat est `bin/odaddin/<project name>.odaddin`. La version est écrite pour vous dans le manifeste. Il doit s'agir d'une [version sémantique](https://semver.org/) telle que `1.2.3` ou `1.2.3-rc.1`.

Pour tester le package, choisissez **Installer depuis un fichier...** dans le Gestionnaire d'AddIns.

## Le publier {#publish-it}

Créez une release dans un dépôt GitHub **public**. Son étiquette est `v` suivi de la version du package :

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- L'étiquette et la version contenue dans le package doivent correspondre. Sinon, OpenDevelop ne l'installe pas.
- Conservez le même nom de fichier dans chaque release. OpenDevelop s'en sert pour reconnaître l'extension.
- Une release peut contenir plusieurs extensions. Elles en partagent alors la version.
- Marquez les versions de test comme des préversions. Une version finale d'OpenDevelop ne les affiche que lorsque **Voir les pré-releases** est coché dans le Gestionnaire d'AddIns.

## Comment les utilisateurs l'installent {#how-users-install-it}

Les utilisateurs ajoutent votre dépôt, sous la forme `owner/repo`, dans **Outils > Options > Add-Ins > Dépôts approuvés**. Le Gestionnaire d'AddIns propose ensuite vos extensions et leurs mises à jour. Expliquez aux utilisateurs pourquoi ils peuvent vous faire confiance, car une extension s'exécute avec tous leurs droits, même dans son propre processus.

## Autres façons de publier {#other-ways-to-publish}

Des extensions utiles sous licence MIT peuvent être proposées pour [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), qui est approuvé par défaut. Proposez-en une avec une issue « New add-in proposal » dans [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). L'acceptation n'est pas garantie. Le [guide de contribution d'OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) compare les possibilités.
