# Concepteurs visuels

Un concepteur montre une fenêtre ou un formulaire tels qu'ils apparaissent, à côté de leur code. OpenDevelop en a un pour les fichiers XAML des programmes WPF et un pour Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Votre premier programme WPF](walkthroughs/first-wpf-program.md), [Afficher des données dans une fenêtre WPF](walkthroughs/wpf-data-and-styles.md), [Votre premier programme Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## La vue de conception {#the-design-view}

Quand vous ouvrez un fichier `.xaml`, ou le fichier principal d'un formulaire, l'éditeur montre deux parties : le design en haut et le code en bas. Les onglets sous le design permettent de passer d'une vue à l'autre. Une ligne au-dessus des onglets indique quel concepteur a dessiné l'image, par exemple « Rendered by OpenAvalon design host ».

![La vue de conception d'une fenêtre, avec son XAML en dessous](../../manual/images/designer.png)

La barre d'outils au-dessus du design contient le zoom de l'image. Choisissez **Propriétés** dans le menu **Affichage** pour voir les propriétés de l'élément sélectionné. **Affichage > Structure du document** montre les éléments sous forme d'arborescence.

### Donner plus de place à une partie {#split-bar}

La barre qui contient les onglets se trouve entre le design et le code. Faites-la glisser pour agrandir l'une des deux parties. Ses boutons échangent les deux parties, déplacent la seconde dans une fenêtre à part, les placent côte à côte ou l'une au-dessus de l'autre, et replient la seconde. Je ne l'ai pas encore essayé.

### Saisir du XAML à côté du design {#live-design}

Le design d'une fenêtre WPF suit le XAML que vous saisissez en dessous, environ une demi-seconde après la dernière touche. Une modification dans le design apparaît immédiatement dans le XAML. Un design ouvert montre aussi les contrôles modifiés après une génération.

Tant que le XAML contient une erreur, le dernier design complet reste affiché, et la ligne d'état indique ce qui ne va pas. Vous ne pouvez rien modifier dans le design tant que le XAML n'est pas de nouveau correct. Le fichier conserve ce que vous avez saisi.

Je ne l'ai pas encore essayé.

::: warning Mettre à jour depuis la 6.0.0
Dans la 6.0.0, le texte que vous saisissez après un clic sur l'onglet **Design** peut manquer dans le fichier enregistré. La version 6.0.1 corrige ce problème. Voir [Mises à jour](installation.md#updates).
:::

## Programmes WPF {#wpf-programs}

Sous Windows, un programme qui utilise Microsoft WPF est dessiné par l'hôte de conception propre à Microsoft. Sous macOS et Linux, cet hôte n'existe pas ; la vue de conception indique alors que le projet utilise Microsoft WPF, qui ne fonctionne que sous Windows. Un programme qui utilise OpenAvalon est dessiné sur tous les systèmes. Voir [Migrer un programme WPF ou Windows Forms](../ui-framework/migrating.md) et [Votre premier programme OpenAvalon](../ui-framework/first-program.md).

## Programmes Windows Forms {#windows-forms-programs}

Un formulaire est dessiné par l'hôte de conception d'OpenAvalon. Les onglets sont **Design** et **Source**. Voir [Migrer un programme WPF ou Windows Forms](../ui-framework/migrating.md#windows-forms) pour un formulaire créé pour Windows Forms de Microsoft.

## Modifier une fenêtre ou un formulaire {#edit-a-window-or-a-form}

OpenDevelop est lui-même un programme OpenAvalon, et OpenAvalon est le concepteur qui fonctionne sur tous les systèmes. Ces étapes ont été essayées avec une fenêtre OpenAvalon ; les différences pour Windows Forms suivent. Les concepteurs de Microsoft WPF et de Microsoft Windows Forms, qui n'existent que sous Windows, n'ont pas été essayés.

1. Affichez le volet **Boîte à outils**. Il répertorie les contrôles que vous pouvez ajouter, dans les groupes de Visual Studio : **Contrôles WPF communs** et **Tous les contrôles WPF** pour une fenêtre WPF. Les contrôles de votre propre projet et de ses références viennent en premier. Faites défiler la liste, ou saisissez du texte dans la zone en haut pour la restreindre.
2. Faites glisser un contrôle du volet sur le design. Le concepteur ajoute un élément au XAML et le sélectionne. Il y a [d'autres façons](#place-a-control).
3. Cliquez sur un élément du design pour le sélectionner, ou choisissez-le dans **Affichage > Structure du document**. Le volet **Propriétés** montre ses propriétés. Modifiez-en une, par exemple `Content` d'un bouton, et le XAML change en conséquence. Un clic sur la barre de titre de la fenêtre dessinée sélectionne la fenêtre elle-même, et un clic à côté du design ne sélectionne rien.
4. Appuyez sur le bouton en forme d'éclair dans le volet Propriétés pour répertorier les événements de l'élément. Double-cliquez sur le nom `Click`, et le concepteur ajoute `Click="Button_Click"` au XAML et une méthode `Button_Click` vide à `MainWindow.xaml.cs`, puis ouvre la méthode. Pour choisir [vous-même le nom](#event-names), saisissez-le à côté de l'événement et appuyez sur Entrée.
5. Enregistrez le fichier. Les modifications sont dans les fichiers source ; vous pouvez les lire dans l'onglet **XAML**.

À partir d'OpenDevelop 6.0.2, un côté non ancré de l'élément sélectionné affiche en gris sa distance au bord du conteneur ou de la cellule Grid.

![Le volet Boîte à outils à côté d'une fenêtre OpenAvalon](../../manual/images/designer-tools.png)

Un nouveau contrôle a une taille adaptée à son type : un bouton fait 75 de large et 23 de haut, valeurs définies dans le XAML. Une étiquette ou une case à cocher n'y a pas de taille et a la taille de son texte. Je l'ai essayé dans une version de test de 6.0.0 sous macOS, aussi avec une zone de texte et une zone de liste, au moyen de l'automatisation de l'IDE.

<a id="place-a-control"></a>**Autres façons d'ajouter un contrôle.** Sélectionnez le contrôle dans le volet Boîte à outils, puis cliquez dans le design pour le placer avec sa taille habituelle, ou dessinez son rectangle à la souris. Échap annule le choix. Un double-clic ou Entrée dans le volet Boîte à outils l'ajoute au conteneur sélectionné. Tout cela fonctionne aussi pour un formulaire. Je ne l'ai pas encore essayé.

**Des valeurs plus faciles dans le volet Propriétés.** Cela concerne les fenêtres WPF. Je l'ai essayé sur une version de test de 6.0.0 sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` et les propriétés qui peuvent aussi être vides, comme `IsChecked` d'une case à cocher, ont une liste déroulante des valeurs connues. Vous pouvez toujours saisir une valeur, par exemple `450` pour une graisse. `TextDecorations` ne pouvait pas être modifié auparavant.
- `FontFamily` répertorie les polices installées, chacune écrite avec ses propres caractères. Les entrées de `TextDecorations` montrent leurs lignes.
- `RowDefinitions` et `ColumnDefinitions` d'une `Grid` affichent les tailles sous forme de texte, comme `40, *, Auto`, et vous pouvez saisir à cet endroit. Le bouton à côté ouvre une ligne pour chaque ligne ou colonne, avec son numéro, son unité et sa taille actuelle, et des boutons pour insérer et supprimer. Quand vous insérez ou supprimez une ligne ou une colonne, les contrôles des autres restent où ils étaient. Un seul **Défaire** reprend une modification. Quand une taille est liée à des données, ou que toutes les tailles sont écrites dans un seul attribut comme `RowDefinitions="40,*"`, vous ne pouvez les modifier que dans le XAML. Je n'ai pas essayé ces deux cas. Cet éditeur n'a été vérifié que sous macOS.

**Le menu Editer.** **Couper**, **Copier**, **Coller**, **Supprimer**, **Défaire** et **Refaire** fonctionnent aussi dans le design, depuis le menu et avec leurs touches. À partir de la 6.0.1, ils fonctionnent également juste après un clic sur l'onglet **Design** et depuis le volet **Structure du document**. Maj+clic ou Ctrl+clic ajoute un élément à la sélection, ou l'en retire.

### Nommer vous-même un gestionnaire d'événement {#event-names}

Un nom que vous saisissez à côté d'un événement dans le volet Propriétés reçoit aussi sa méthode.

- Appuyez sur Entrée, et le concepteur ajoute la méthode. Vous restez dans le volet. Si la classe a déjà une méthode de ce nom, le concepteur l'utilise.
- Un nom qu'une méthode ne peut pas avoir, comme `class`, est refusé, et le volet réaffiche l'ancien nom.
- Effacez le nom pour retirer le gestionnaire de l'élément. La méthode reste dans votre code.
- La flèche à côté du nom répertorie les méthodes qui conviennent à l'événement. Choisissez-en une pour l'utiliser. Cela fonctionne en C# et en Visual Basic, pas en F#. F4 ouvre la liste au clavier.

Dans une fenêtre WPF, un seul **Défaire** annule à la fois le nom et la nouvelle méthode. J'ai essayé cela dans des fenêtres C#, Visual Basic et [F#](vb-fsharp-desktop.md#events-in-an-f-window) et dans un formulaire C#. En C#, j'ai aussi essayé le nom d'une méthode qui existait déjà, et la liste dans une fenêtre et dans un formulaire.

### Déplacer et redimensionner sur une grille {#raster}

Un élément d'une fenêtre WPF que vous déplacez ou redimensionnez s'accroche à une grille de 8, et la grille apparaît dans le design jusqu'à ce que vous relâchiez. Si vous aviez choisi autre chose dans une version antérieure, votre choix est conservé.

La barre d'outils au-dessus du design comporte un bouton qui désactive l'accrochage, une liste avec d'autres largeurs et un bouton qui masque la grille pendant que vous faites glisser. Un autre bouton active et désactive les repères vers d'autres éléments.

Au départ, un formulaire s'accroche à des lignes sur les autres contrôles et n'affiche alors aucune grille. Pour utiliser une grille, choisissez **Accrocher à la Grille** pour **Mode d'Alignement** dans les options de grille sous **Outils > Options > Concepteur Windows Forms**. Je n'ai pas essayé ce paramètre.

J'ai essayé de déplacer et de redimensionner un bouton dans une fenêtre WPF, et d'en redimensionner un dans un formulaire avec les premiers paramètres.

### Définir la police au même endroit {#font-area}

Le volet Propriétés réunit au même endroit la famille, la taille et les styles de la police de l'élément sélectionné. Pour un élément WPF, c'est dans la catégorie **Texte**, et pour un contrôle Windows Forms dans **Apparence**.

- Choisissez une famille dans la liste, ou saisissez son nom.
- Choisissez ou saisissez une taille. En WPF, un nombre seul est en pixels. Pour un contrôle Windows Forms, il conserve l'unité de la police, au départ les points. Vous pouvez aussi saisir l'unité, comme `18pt` ou `20px`. Les fenêtres WPF stockent des pixels ; `18pt` devient donc `24`.
- Des boutons activent et désactivent le gras, l'italique et le souligné. Un contrôle Windows Forms en a aussi un pour le barré.

Un texte qui n'est pas une taille ne change rien. Un seul **Défaire** reprend une modification. Vous pouvez toujours afficher les propriétés individuelles, comme `FontWeight`, pour les valeurs que les boutons n'ont pas. Vous ne voyez que les propriétés individuelles quand vous faites une recherche dans le volet ou le triez par nom.

J'ai essayé cela avec un bloc de texte, un bouton et une étiquette, dans des projets WPF et Windows Forms avec OpenAvalon, avec une version de test de 6.0.0 sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE. Les développeurs d'OpenDevelop l'ont essayé sous Windows. Je n'ai pas essayé la liste des familles ni plusieurs éléments sélectionnés ensemble.

### Définir taille, position et marges au même endroit {#layout-area}

Les premières lignes de la catégorie **Disposition** définissent la disposition de l'élément sélectionné, pour les éléments WPF et pour les contrôles Windows Forms.

| Ligne | WPF | Windows Forms |
|---|---|---|
| Taille | Une zone pour la largeur et une pour la hauteur. Une zone vide signifie `Auto` | Une seule zone avec la largeur et la hauteur |
| Position | | `Location`, une zone avec X et Y |
| Alignement | Quatre boutons pour `HorizontalAlignment` et quatre pour `VerticalAlignment`. Cliquez sur celui qui est actif pour revenir à la valeur par défaut | |
| `Margin`, `Padding` | Une zone avec la valeur entière : gauche, haut, droite, bas | Idem |

- Appuyez sur Entrée ou quittez la ligne pour définir une valeur. Échap rétablit l'ancienne. Les nombres d'une ligne sont définis ensemble.
- Pour définir les quatre côtés à la fois, saisissez-les dans la zone, par exemple `8,4` pour la gauche et la droite, puis le haut et le bas.
- Le bouton à côté d'une valeur à plusieurs nombres déplie une zone pour chaque côté. Je ne l'ai pas essayé.
- Windows Forms n'accepte ici que des nombres entiers. Ce qui n'est pas un nombre ne change rien.
- La marque à la fin d'une ligne indique que l'élément définit lui-même la valeur. Cliquez dessus pour revenir à la valeur par défaut.
- Le bouton **...** de la première ligne affiche aussi les propriétés individuelles.

Les zones de largeur, de hauteur ou de taille de police d'une fenêtre WPF ont des flèches et acceptent un mot ou une unité, comme `Auto` ou `2in`. Une valeur incorrecte reçoit un cadre rouge avec la raison pendant la saisie. Je ne l'ai pas encore essayé.

`BorderThickness` et `CornerRadius` d'une fenêtre WPF ont la même zone dans leur propre ligne. Les coins vont dans le sens des aiguilles d'une montre à partir du coin supérieur gauche. Une valeur qui n'est pas composée de quatre nombres, comme une liaison, est affichée sous forme de texte.

### Choisir des couleurs et des pinceaux {#brush-area}

Cliquez sur la couleur d'une propriété telle que `Background` ou `BackColor` dans le volet Propriétés. Un éditeur s'ouvre sous la ligne, et chaque modification apparaît immédiatement dans le design. Cliquez de nouveau sur la couleur, ou sur la croix, pour le fermer.

Pour un élément WPF, l'éditeur comporte les onglets suivants :

- **Aucun pinceau** retire le pinceau.
- **Couleur unie** a un champ pour choisir et des zones pour les valeurs numériques de la couleur.
- **Dégradé** a une barre avec les couleurs du dégradé et un petit curseur sous la barre pour chaque couleur. Cliquez sur la barre pour ajouter une couleur. Faites glisser son curseur pour la déplacer, ou faites glisser le curseur vers le bas et relâchez pour retirer la couleur. Choisissez **Linéaire** ou **Radial** au-dessus de la barre. Les boutons à côté inversent le dégradé ou passent à la couleur précédente ou suivante.
- **Image** remplit la propriété avec une image.
- **Ressources** contient les pinceaux des ressources de la fenêtre et les couleurs système.

Un contrôle Windows Forms n'a que **Couleur unie** et **Ressources**. Le second répertorie les couleurs qui ont un nom, comme `Highlight`.

Dans une zone, Échap annule ce que vous avez saisi, et après Entrée vous restez dans la zone.

Quand vous faites une recherche dans le volet, l'éditeur s'ouvre toujours sous la ligne. Quand vous triez le volet par nom, il s'ouvre dans une fenêtre à part. Dans les deux cas, les lignes de disposition redeviennent des propriétés individuelles.

Un seul **Défaire** reprend une modification de l'un ou l'autre éditeur. J'ai essayé les lignes de disposition, une ancienne version des zones pour les quatre côtés, la couleur unie et le dégradé avec un bouton et une bordure en WPF, ainsi que les lignes de disposition et une couleur avec un bouton en Windows Forms. C'était dans des projets avec OpenAvalon, avec une version de test de 6.0.0 sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE. Je n'ai pas essayé l'image, le glissement dans la barre de dégradé, ni plusieurs éléments sélectionnés ensemble.

### Afficher des exemples de valeurs dans une fenêtre WPF {#design-data}

Le texte qui provient d'une liaison de données est vide dans le design, car le programme ne s'exécute pas. Le concepteur montre les valeurs que vous écrivez avec le préfixe `d:`. Le programme les ignore.

```xml
<Window x:Class="Sample.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
        xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:local="clr-namespace:Sample"
        mc:Ignorable="d"
        d:DataContext="{d:DesignInstance Type=local:Person, IsDesignTimeCreatable=True}">
  <StackPanel>
    <TextBlock Text="{Binding Name}" />
    <TextBlock d:Text="A sample text" />
    <ListBox d:ItemsSource="{d:SampleData ItemCount=5}" />
  </StackPanel>
</Window>
```

- `d:DataContext` avec `d:DesignInstance` donne un objet aux liaisons. Avec `IsDesignTimeCreatable=True`, le concepteur crée un `Person` et montre ses valeurs. Sans cela, les textes liés restent vides.
- `d:` devant une autre propriété, comme `d:Text`, définit sa valeur dans le design uniquement.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` remplit une liste avec des éléments inventés. Ils correspondent aux liaisons du modèle d'élément ou des colonnes.
- Un élément tel que `<d:Button>` n'existe que dans le design.

Une `ListBox`, un `ListView` ou un `DataGrid` que vous faites glisser depuis le volet Boîte à outils reçoit immédiatement des données d'exemple. Pour désactiver cela, décochez **Afficher des exemples de données dans les nouvelles listes** dans **Outils > Options > Editeur de texte > Editeur WPF**.

### Modifier les propriétés courantes sur l'élément {#suggested-actions}

Un élément sélectionné dans une fenêtre WPF a une ampoule à côté de lui. Cliquez dessus, ou appuyez sur Ctrl+. (la touche point).

- **Propriétés communes** contient les propriétés que vous modifiez le plus, comme `Text`, `FontSize` et `Margin`. Pour une liste, `ShowSampleData` active et désactive les données d'exemple.
- **Liaison** lie une propriété à des données. Choisissez la propriété, saisissez le chemin, comme `Name`, et choisissez **Lier**. **Supprimer** efface la liaison.

J'ai essayé les valeurs d'exemple et l'ampoule dans une fenêtre OpenAvalon, dans une version de développement sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE, pas avec la souris ni le clavier.

### Déplacer une valeur dans une ressource {#convert-to-resource}

Vous pouvez transformer une valeur d'un élément en ressource de la page, puis l'utiliser aussi pour d'autres éléments.

1. Sélectionnez l'élément, par exemple un bouton avec un `Background` rouge.
2. Dans le volet Propriétés, faites un clic droit sur le nom de la propriété et choisissez **Convertir en nouvelle ressource...**.
3. Saisissez un nom, comme `Accent`.

Le concepteur déplace la valeur dans les ressources de la fenêtre et y fait référence :

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

La commande n'existe que lorsque l'élément lui-même définit la propriété, et pas pour une liaison ni pour une valeur qui est déjà une ressource. Le nom doit être nouveau. La ressource va dans le fichier que vous modifiez, pas dans `App.xaml`.

### Modifier le modèle d'un contrôle {#copy-template}

Un modèle décrit comment un contrôle est dessiné. Vous pouvez partir de celui que le contrôle a actuellement : faites un clic droit sur le contrôle dans le design et choisissez **Modifier le modèle > Modifier une copie**. Le concepteur écrit le modèle dans les ressources de la fenêtre, avec les pinceaux et les styles qu'il utilise, et définit le `Template` du contrôle. Modifiez-le ensuite dans le XAML.

Cela ajoute de nombreuses lignes : un bouton reçoit neuf pinceaux et un modèle. Les noms comportent un numéro, comme `ButtonTemplate1`. Le concepteur refuse les modèles provenant de `App.xaml`, d'un autre fichier de ressources ou d'une bibliothèque de contrôles.

Un seul **Défaire** annule l'une ou l'autre commande. J'ai essayé les deux dans une fenêtre OpenAvalon, avec une version de test de 6.0.0 sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE. Les modèles étaient ceux d'un bouton, d'une case à cocher, d'une zone de liste déroulante modifiable et d'un curseur, et le programme se générait toujours. Je n'ai pas essayé Microsoft WPF, ni les cas où le concepteur refuse un modèle.

### Windows Forms {#windows-forms}

Les étapes sont les mêmes avec un formulaire. Pour un formulaire, le volet Boîte à outils a les groupes que Visual Studio propose pour Windows Forms, comme **Contrôles communs** et **Conteneurs**. Quand vous déposez un contrôle d'un autre projet de la solution, le concepteur ajoute la référence au projet. Je ne l'ai pas essayé. Un bouton déposé devient un champ `button1` et le code qui le crée. Un `Text` modifié devient une ligne `button1.Text = "Clear";`, et un événement devient une ligne telle que `button1.Click += ClearClicked;`. Ces lignes se trouvent dans le fichier `.Designer.cs` du formulaire. En Visual Basic, la méthode reçoit `Handles Button1.Click` au lieu d'une telle ligne ; je ne l'ai pas essayé non plus. Une modification ne touche que ses propres instructions dans `InitializeComponent`, et elles sont dans l'ordre qu'écrit Visual Studio. Je n'ai pas comparé le résultat avec Visual Studio.

Une `Font` dans le volet Propriétés s'ouvre sur la liste des polices installées, la taille et les styles, qui sont [toujours visibles](#font-area). Quand un formulaire nomme une police non installée sur votre ordinateur, le concepteur conserve ce nom. Je ne l'ai pas essayé.

Vous pouvez modifier les propriétés qu'un `ToolTip` ou un `ErrorProvider` donne aux autres contrôles. Sélectionnez un contrôle, et le volet Propriétés les montre avec le nom du composant, par exemple **ToolTip on toolTip1**. Un texte vide supprime l'info-bulle. Je l'ai essayé pour un bouton dans un projet C#, dans une version de développement sous macOS avec une puce Apple, au moyen de l'automatisation de l'IDE. Les développeurs d'OpenDevelop indiquent que cela fonctionne aussi dans les projets Visual Basic.

**Images et textes du projet.** Le concepteur affiche une image, un texte ou un paramètre que le formulaire tire des ressources ou des paramètres du projet, comme `Properties.Resources.logo`. Vous n'avez pas besoin de générer le projet d'abord. Pour choisir une image, sélectionnez un contrôle tel qu'un `PictureBox` et cliquez sur **...** à côté de `Image` dans le volet Propriétés. Le menu répertorie les images des ressources du projet. **À partir d’un fichier...** place une autre image dans les ressources du formulaire, et **(aucune)** retire l'image. Si le projet n'a pas d'images, le bouton ouvre directement la boîte de dialogue des fichiers. J'ai essayé une image et un texte dans un projet C#, dans une version de test de 6.0.0 sous macOS, au moyen de l'automatisation de l'IDE. Je n'ai pas essayé les paramètres, **À partir d’un fichier...** ni Visual Basic.

![Un formulaire avec un nouveau bouton sélectionné et ses propriétés](../../manual/images/designer-properties.png)

**Déplacer, copier et coller.**

- Déposez un contrôle dans n'importe quel conteneur, comme une cellule d'un `TableLayoutPanel` ou un panneau d'un `SplitContainer`, ou faites-le glisser d'un conteneur à un autre. Le concepteur marque l'emplacement sous la souris.
- Un contrôle collé conserve sa taille, et un conteneur copié conserve son contenu. Vous pouvez aussi coller dans un autre formulaire.
- **Coller** place la copie dans le conteneur que vous avez sélectionné.

**Paramètres, formats et masques.** La ligne **(ApplicationSettings)** du volet Propriétés lie une propriété à un paramètre du projet. Les lignes `FormatString` d'une liste et `Mask` d'un `MaskedTextBox` ont un bouton qui ouvre une boîte de dialogue avec les choix usuels.

**Code que vous avez modifié à la main.** Le concepteur peut modifier ou supprimer, dans `InitializeComponent`, du code qu'aucun concepteur n'écrit, comme `#if` ou une boucle. Sa barre d'état indique la première ligne de ce genre. Gardez votre propre code dans le constructeur, après l'appel à `InitializeComponent`, ou dans une autre méthode.

J'ai essayé cela dans une version de test de 6.0.0 sous macOS avec un formulaire C#, au moyen de l'automatisation de l'IDE : un bouton dans un `Panel` et une case à cocher dans un `FlowLayoutPanel`, un panneau copié avec son bouton dans un autre conteneur, les deux boîtes de dialogue et l'avertissement pour un `#if`. Je n'ai pas essayé le glissement à la souris, les autres conteneurs, le collage dans un autre formulaire ni **(ApplicationSettings)**.

**Modifications venant de l'extérieur.** À partir de la 6.0.1, lorsqu'un autre programme modifie le formulaire, le design affiche aussitôt la modification. Tant que le code contient une erreur de syntaxe, la dernière image reste affichée, estompée, et la barre d'état indique le fichier et la ligne. Le design revient quand le code est correct.

### Formulaires créés pour .NET Framework {#net-framework-forms}

.NET utilise une police par défaut plus grande que .NET Framework. Un programme affiche donc un ancien formulaire plus grand que ne l'indique son code, et le concepteur l'affiche aussi à cette taille. On le voit dans le code : `AutoScaleDimensions` vaut `6, 13` au lieu de `7, 15`.

- L'ouverture du formulaire ne modifie pas le fichier.
- Votre première modification écrit les nouvelles tailles et positions de tout le formulaire, et la barre d'état le signale. Attendez-vous à une grosse différence pour chacun de ces formulaires. Un seul **Défaire** annule tout.
- Ces formulaires conservent leurs nombres : les formulaires localisables, les formulaires dérivés d'un autre formulaire, les formulaires avec leur propre police, et tous les formulaires d'un projet .NET Framework ou avec `ApplicationDefaultFont`.

Cela provient du code du programme et de ses tests. Je ne l'ai pas essayé dans l'IDE.

### Double-cliquer sur un contrôle {#double-click}

Un double-clic sur un contrôle dans le design crée le gestionnaire de son événement par défaut, ou le trouve, et ouvre le code. Dans un formulaire, cela fonctionne aussi pour un composant situé sous le formulaire, comme l'événement `Tick` d'un `Timer`.

Dans une fenêtre WPF, un bouton reçoit `Click`, une zone de liste `SelectionChanged`. Le texte d'un `TextBlock`, d'un `Label`, d'un `TextBox` et d'un élément de menu se modifie sur place à la place. Modifiez le texte d'un bouton dans le volet Propriétés.

Cela provient du code source des concepteurs. Je ne l'ai pas essayé à la souris.

### Ce qui a été essayé {#what-was-tried}

Dans les deux concepteurs, le glissement et le clic de sélection ont été faits avec une véritable saisie au pointeur. La modification de propriété et l'événement ont été exécutés au moyen des actions d'automatisation de l'IDE, pas avec la souris dans le volet Propriétés.

## Si la vue de conception est vide {#if-the-design-view-is-empty}

Générez d'abord la solution. Le concepteur charge le programme produit par la génération ; un projet qui n'a jamais été généré n'a donc rien à montrer.
