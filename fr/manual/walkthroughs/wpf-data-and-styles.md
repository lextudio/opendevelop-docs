<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Afficher des données dans une fenêtre WPF

Liez des contrôles à des données, donnez-leur un aspect commun et affichez une liste.

Ceci est la visite guidée **Afficher des données dans une fenêtre WPF** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un projet WPF {#create}

Choisissez une application WPF, entrez un nom et créez la solution. « OpenAvalon WPF Application » fonctionne sous Windows, macOS et Linux.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Lier un contrôle à un autre {#bind}

Ouvrez MainWindow.xaml et écrivez ces lignes entre \<Grid> et \</Grid> :

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Une liaison relie une propriété à des données ; ici, le texte suit ce que l'on tape dans la zone au-dessus.

## 3. Donner le même aspect à tous les textes {#style}

Ajoutez ces lignes au-dessus de \<Grid> :

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Un style sans nom s'applique à chaque TextBlock que vous placez dans la fenêtre. La liste que vous ajouterez plus tard a son propre modèle, que le style n'atteint pas. La vue de conception montre aussitôt la modification.

Marquez ensuite cette étape comme terminée.

## 4. Donner des données à la fenêtre {#data}

Ouvrez le code de la fenêtre. En C#, ajoutez les lignes sous InitializeComponent ; en Visual Basic, ajoutez-les à l'intérieur de la classe.

C#:

```csharp
DataContext = new[] {
    new { Name = "Basil", Height = 40 },
    new { Name = "Mint", Height = 60 }
};
```

Visual Basic:

```vb
Public Sub New()
    InitializeComponent()
    DataContext = {
        New With {.Name = "Basil", .Height = 40},
        New With {.Name = "Mint", .Height = 60}
    }
End Sub
```

Les contrôles d'une fenêtre cherchent leurs données dans son DataContext.

Marquez ensuite cette étape comme terminée.

## 5. Les afficher dans une liste {#list}

Dans MainWindow.xaml, ajoutez ces lignes au-dessus de \</StackPanel> :

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Le modèle indique l'aspect d'un élément. Dans le concepteur, la liste est vide, car le programme ne s'exécute pas.

Marquez ensuite cette étape comme terminée.

## 6. Activer le générateur de source XAML {#generator}

Les deux étapes suivantes demandent C# et le générateur de source XAML d'OpenAvalon, qui compile le XAML en C# lors de la génération. Dans un projet Visual Basic, ou un projet pour le WPF de Microsoft, ignorez-les.

Dans le volet Projets, cliquez avec le bouton droit sur le projet et choisissez « Modifier le fichier projet ». Ajoutez cette ligne dans \<PropertyGroup>, puis enregistrez le fichier :

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Le générateur est en préversion.

## 7. Écrire du C# dans le XAML {#expression}

Dans MainWindow.xaml, ajoutez cette ligne au-dessus de \</StackPanel> :

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

Ce qui suit \{= est une expression C#. Elle est calculée une fois, à la création de la fenêtre ; utilisez une liaison pour une valeur qui change.

Marquez ensuite cette étape comme terminée.

## 8. Lier avec x:Bind {#xbind}

Ajoutez ces lignes à la classe de la fenêtre, dans son code :

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

Dans MainWindow.xaml, ajoutez ces lignes au-dessus de \</StackPanel> :

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind lit dans la fenêtre elle-même, et non dans son DataContext, et peut appeler une méthode pour un événement. La génération le vérifie : écrivez mal UserName, et elle s'arrête en indiquant la ligne. Par défaut, la valeur est lue une fois ; ajoutez Mode=OneWay pour une valeur qui change.

Marquez ensuite cette étape comme terminée.

## 9. Exécuter le programme {#run}

Appuyez sur F5. Tapez dans la zone, et le texte en dessous suit. La liste affiche Basil et Mint. Avec les trois dernières étapes, vous voyez aussi le jour et votre nom d'utilisateur, et le bouton vide la zone.

Bouton dans l'IDE : **Démarrer le débogage**

## En savoir plus {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
