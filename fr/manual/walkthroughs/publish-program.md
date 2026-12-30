<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Publier une application OpenAvalon

Créez un package de votre programme que d'autres peuvent installer.

Ceci est la visite guidée **Publier une application OpenAvalon** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Ouvrir ou créer le programme {#create}

Ouvrez votre projet OpenAvalon, ou choisissez Fichier > Nouveau > Solution, puis « OpenAvalon WPF Application ».

## 2. Vérifier qu'il fonctionne {#run}

Appuyez sur F5 et essayez le programme. Fermez-le ensuite.

## 3. Démarrer l'assistant {#wizard}

Sélectionnez le projet dans le volet « Projets » et appuyez sur ce bouton, ou cliquez avec le bouton droit sur le projet et choisissez « Publier ». Choisissez ce que les autres reçoivent : un package .msix se crée sous Windows, un .app ou .dmg sous macOS, un paquet .deb sous Linux et macOS.

Bouton dans l'IDE : **Publier**

## 4. Décrire l'application {#about}

Entrez le nom, l'identifiant d'application et la version. L'identifiant reste le même pour toutes les versions, par exemple com.example.myapp. Ces valeurs sont enregistrées dans le fichier projet. Pour un paquet Linux, entrez aussi le responsable.

## 5. Décider de la signature {#sign}

Un package signé s'installe sans avertissement. Il faut pour cela un certificat pour Windows, ou un Developer ID d'Apple pour macOS. Vous pouvez omettre la signature pendant que vous essayez l'assistant.

## 6. Obtenir le package {#result}

La dernière page génère le package. « Afficher dans le dossier » mène au fichier. La page montre aussi la commande, que vous pouvez utiliser dans vos propres scripts.

## 7. L'essayer sur un autre ordinateur {#try}

Installez le package sur un ordinateur sans SDK .NET. Avant de publier à nouveau, augmentez la version.

## En savoir plus {#read-more}

- [Publish a program](../../../manual/publishing.md)
