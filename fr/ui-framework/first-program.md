# Votre premier programme OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Cette page crée une petite fenêtre et l'exécute. Les étapes sont les mêmes sous Windows, macOS et Linux.

Il vous faut OpenDevelop 6.0.0 ou plus récent et le SDK .NET 10 ou ultérieur ; voir [Installer OpenDevelop](../manual/installation.md). Les packages viennent de nuget.org ; il n'y a donc rien d'autre à configurer. [OpenAvalon](openavalon.md) explique ce qu'est le framework.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Votre premier programme WPF](../manual/walkthroughs/first-wpf-program.md), [Afficher des données dans une fenêtre WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Créer le projet {#create-the-project}

1. Choisissez **Fichier > Nouveau > Solution**.
2. Saisissez `openavalon` dans la zone de recherche et sélectionnez la **WPF Application** C# d'OpenAvalon.
3. Saisissez le nom de projet `HelloWpf` et choisissez un emplacement.
4. Réglez l'option **Framework** sur la version de .NET que vous avez.
5. Choisissez **Créer**.

## Utiliser plutôt un projet Microsoft WPF {#switch-to-librewpf}

L'autre modèle **WPF Application** crée un projet pour le WPF de Microsoft, qui ne fonctionne que sous Windows. Une ligne change cela : faites un clic droit sur le projet dans le volet **Projets**, choisissez **Modifier le fichier projet** et remplacez la première ligne `<Project Sdk="Microsoft.NET.Sdk">` par :

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Le nombre après la barre oblique est la version. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) répertorie les plus récentes. [Migrer un programme](migrating.md) en dit davantage à ce sujet.

## Ajouter du texte {#add-some-text}

Ouvrez `MainWindow.xaml` et remplacez ses dernières lignes, à partir de `Title`, par celles-ci :

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Générer et exécuter {#build-and-run}

1. Choisissez **Construire > Construire la solution**. La première génération télécharge les packages, ce qui peut prendre quelques minutes.
2. Sélectionnez l'onglet **Design** de `MainWindow.xaml`. Il montre la fenêtre avec votre texte :

   ![La vue de conception montre la fenêtre avec son texte](../../ui-framework/images/first-program.png)

3. Choisissez **Déboguer > Exécuter sans débogueur**. La fenêtre s'ouvre.

Jusqu'à la première génération, l'éditeur peut signaler comme erreurs des types WPF et d'autres noms. La génération télécharge les packages et crée le code manquant, puis les marques disparaissent.

## Étapes suivantes {#next-steps}

- [Migrer un programme que vous avez déjà](migrating.md).
- [Modifier du code](../manual/editor.md) et [Débogage](../manual/debugging.md) fonctionnent comme pour tout autre projet.

J'ai essayé un projet issu de ce modèle dans une version de test de 6.0.0 sous macOS avec une puce Apple et .NET 11, au moyen de l'automatisation de l'IDE : il s'est ouvert dans le concepteur et a démarré. J'ai créé le projet en ligne de commande, et non dans la boîte de dialogue. Avec OpenAvalon 12.0.0-preview.242, je l'ai seulement généré sous macOS. Sous Windows, un nouveau projet a été généré et démarré avec 12.0.0-preview.225. Je n'ai pas essayé Linux.
