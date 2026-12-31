# Keystone Shell : des produits construits sur l'hôte OpenDevelop {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell est une expérience qui réduit OpenDevelop à des produits autonomes. Un produit est la fenêtre d'OpenDevelop et son chargeur d'add-ins, avec son propre nom et sa propre icône, uniquement les parties de l'IDE dont il a besoin, et une ou plusieurs extensions. Visual Studio avait la même idée avec son shell isolé. « Keystone Shell » est un nom de code, comme Keystone lui-même.

Cette page explique son fonctionnement et ses raisons. Elle n'explique pas comment construire un produit, car il n'existe pas encore de SDK pour cela.

::: warning État
La norme est un brouillon et reste expérimentale pendant les versions 6.x. Trois produits existent ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) et [OpenProbe](../tools/openprobe.md)), et je ne les ai construits et essayés que localement sous macOS avec une puce Apple. Rien n'est téléchargeable, et Windows et Linux n'ont pas été essayés.
:::

## L'idée {#the-idea}

Une partie de ce que fait OpenDevelop est utile sans IDE autour : gérer des conteneurs, lire une bibliothèque compilée, profiler un programme. Au lieu d'écrire une seconde application pour chacun, l'extension qui fait le travail est la même que celle que l'IDE charge. Le produit n'ajoute qu'un nom, une icône et une liste.

Quatre règles en découlent :

- **Une extension, deux foyers.** Un produit ne contient aucun code de fonctionnalité. Ses fonctionnalités résident dans des extensions qui se chargent aussi sans modification dans l'IDE, et une extension ne demande jamais dans quel produit elle s'exécute. Elle demande si une capacité est présente.
- **Keystone uniquement.** Les extensions d'un produit n'utilisent que l'[API Keystone](concepts.md). L'ancien système d'add-ins expose les rouages internes de l'hôte, et une norme bâtie dessus les figerait.
- **Parties à activer.** Un produit affiche les fenêtres de l'hôte qu'il répertorie et rien d'autre. Une partie ajoutée par un hôte ultérieur est désactivée dans les produits existants ; mettre à jour l'hôte ne leur ajoute donc jamais de menu.
- **Aucun état partagé.** Un produit a son propre dossier de paramètres, sa propre identité d'instance unique, son propre dossier temporaire et son propre identifiant de bundle macOS. Il ne lit ni n'écrit jamais les paramètres d'OpenDevelop ; les deux peuvent donc fonctionner côte à côte.

## Ce qu'est un produit {#what-a-product-is}

Un produit est un dossier contenant un fichier `product.json` à la racine de l'application. L'hôte le lit avant toute autre chose, écran de démarrage compris. Sans lui, l'hôte est OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` est un nom DNS inversé. Le dossier des paramètres, l'identité d'instance unique et l'identifiant de bundle en sont dérivés ; il ne change donc jamais.
- `name`, `version`, `publisher` et `icon` sont utilisés dans la barre de titre, le menu macOS, les boîtes de message et la fenêtre À propos. Il n'y a pas de nom de repli : un produit qui n'en a pas ne se génère pas.
- `extensions` répertorie exactement les extensions qui se chargent. Tout le reste du dossier est ignoré.
- `workspace` est le plus grand espace de travail que le produit peut ouvrir : `none`, `folder` ou `solution`. L'hôte n'accepte pas encore `solution`.
- `updates` est facultatif. Sans lui, le produit ne recherche jamais de mises à jour et n'utilise jamais le flux d'OpenDevelop.

## Parties {#parts}

Une partie est un élément nommé des fenêtres propres à l'hôte. Un produit nomme des parties, jamais des chemins de menu ni des noms de classes ; l'hôte peut donc déplacer librement ses menus et ses volets. La première version comprend celles-ci :

| Partie | Ce qu'elle ajoute |
|---|---|
| (toujours) | La fenêtre, la barre d'état et les menus Fichier > Quitter, Affichage, Fenêtre et Aide > À propos |
| `options` | Outils > Options |
| `themes` | Le choix du thème. Sans elle, le produit suit le système |
| `terminal` | Le volet Terminal |
| `output` | Le volet Sortie |
| `editor` | Les documents texte et les menus Editer, Format et Rechercher |
| `folders` | Ouvrir un dossier, la vue Dossier et Confiance de l'espace de travail. Nécessite `editor` |
| `decompiler` | Le navigateur d'assemblys et le décompilateur de l'add-in ILSpy, avec les éléments de menu propres à ILSpy. Nécessite `editor` |

`properties`, `errors`, `projects` et `debugger` sont aussi nommées dans la norme, mais l'hôte ne les implémente pas encore. Un nom que l'hôte ne connaît pas interrompt le démarrage avec un message.

Un menu sans élément n'est pas affiché. Un menu auquel une extension répertoriée ajoute des éléments est affiché, même s'il s'agit d'un menu de l'hôte que le produit n'aurait pas autrement, comme Analyse dans OpenProbe.

## Ce que l'hôte charge {#what-the-host-loads}

L'hôte ne charge que les add-ins qui sous-tendent les parties répertoriées et les extensions répertoriées. Les trois add-ins qui appartiennent à l'hôte lui-même sont filtrés par partie. Ce qu'ajoute une extension est sa propre affaire.

Une extension peut dépendre d'un add-in appartenant à une partie que le produit laisse de côté. Le Profileur, par exemple, dépend de l'add-in de tests unitaires pour sa commande **Profile Selected Tests**. L'hôte charge alors l'extension sans cet add-in et laisse de côté les références à celui-ci. On parle alors de dépendance levée. Les commandes qui ont besoin de la partie manquante doivent être masquées.

## Demander une partie {#asking-for-a-part}

Une extension qui utilise une partie absente reçoit une `ExtensibilityUnavailableException` qui nomme la partie. Ce n'est jamais un silence. Pour masquer une commande dans un produit dépourvu d'une partie, utilisez la contrainte d'activation :

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Elle lit la valeur de contexte `Shell.AbsentParts`, qui répertorie les parties qu'un produit laisse de côté. Dans l'IDE, toutes les parties sont présentes ; la commande s'affiche donc comme avant. `ShellPart` est une API propre à OpenDevelop, sans équivalent dans le modèle d'extensibilité de Visual Studio ; elle est donc expérimentale et porte le diagnostic `ODEXT003`.

## Pourquoi ils sont volumineux {#why-they-are-big}

Un produit construit jusqu'ici fait 180 à 200 Mo une fois décompressé et environ 50 Mo compressé. Environ 24 Mo correspondent au runtime .NET que le produit embarque. OpenDevelop lui-même fait 922 Mo.

| Application | Parties | Décompressé | Compressé |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 Mo | 49 Mo |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 Mo | 51 Mo |
| OpenProbe | `options`, `themes`, et le Profileur | 180 Mo | 48 Mo |

Il s'agit de versions macOS pour puce Apple, obtenues à partir d'une version Debug de l'hôte. L'essentiel du gain vient de ce qui n'est jamais chargé : .NET ne charge un assembly que lorsqu'une méthode qui l'utilise est compilée ; un hôte sans projets n'a donc besoin ni de Roslyn, ni de MSBuild, ni de NuGet, tant qu'aucun chemin de démarrage n'y touche. Rien à l'intérieur d'un assembly n'est élagué. L'hôte trouve les types par leur nom à partir des manifestes et du XAML ; l'IL linker et Native AOT ne s'appliquent donc pas.

## Ce qui n'est pas fait {#what-is-not-done}

- Windows et Linux. Le script d'empaquetage est écrit pour eux et n'y a pas été exécuté.
- Un SDK pour les produits : un type de projet avec vérifications de génération, F5, empaquetage et vérification de conformité. Aujourd'hui, un produit est empaqueté avec un script du dépôt OpenDevelop.
- Les parties qui ne sont que nommées dans la norme.
- Aucune version publiée ne construit de produit, et le schéma n'est pas figé. Il le sera après qu'un second produit, différent, aura été construit dessus.

## Voir aussi {#see-also}

- [Fonctionnement des extensions](concepts.md)
- [Outils autonomes](../tools/README.md) : ce que font les trois produits.
- La note de conception [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) dans le dépôt OpenDevelop, qui est le texte faisant autorité.
