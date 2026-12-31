# OpenAvalon

[OpenAvalon](/fr/openavalon/) est une distribution open source de WPF et de Windows Forms, maintenue par LeXtudio. Elle apporte un modèle de programmation familier au bureau, au mobile et au navigateur. OpenDevelop utilise OpenAvalon, et d'autres applications peuvent l'utiliser sans OpenDevelop. Les packages sont des préversions, et la compatibilité dépend de l'application et de la plateforme.

OpenAvalon réunit le code de trois projets open source de Wiesław Šoltés, LibreWPF, LibreWinForms et ProGPU, et y ajoute notre propre travail de conception et nos correctifs. Nous sommes reconnaissants envers ces projets : nous intégrons leurs nouveautés et leur proposons en retour nos modifications. Les packages se nomment `OpenAvalon.*` et s'accordent entre eux ; votre programme ne fait donc référence qu'à eux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Exécuter un programme WPF ou Windows Forms sur tous les systèmes](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Comment le texte est dessiné {#how-text-is-drawn}

La mise en page et la position des glyphes viennent du moteur graphique propre à OpenAvalon ; les lignes se coupent donc aux mêmes endroits dans tous les modes. Seuls les pixels des glyphes diffèrent. Ils peuvent venir du rastériseur du système, et ressemblent alors au texte des autres programmes de ce système, ou de celui d'OpenAvalon (ProGPU), et ont alors le même aspect sur tous les systèmes.

Sous Windows, ceci concerne les fenêtres que dessine le moteur de rendu propre à OpenAvalon, un mode à activer. Les fenêtres WPF ordinaires y utilisent le moteur de rendu propre à WPF.

| Système | Mode | Adapté à | Limites | Comment l'obtenir |
|---|---|---|---|---|
| Windows | **ClearType**, par DirectWrite : le rouge, le vert et le bleu sont couverts séparément | Le texte le plus net sur les écrans LCD ordinaires à 100 %, et ce que montrent normalement les programmes WPF | Nécessite une fenêtre opaque. Des bords colorés apparaissent quand le texte est agrandi, aussi dans les captures d'écran | Par défaut si ClearType est activé dans Windows ; `UseClearType` = `true` |
| Windows | **Niveaux de gris**, par DirectWrite : une couverture par pixel | Pas de bords colorés. Correct aussi sur les fenêtres transparentes et dans les couches mises en cache. L'aspect de WinUI | Un peu plus doux que ClearType à 100 % | Par défaut si ClearType est désactivé dans Windows ; `UseClearType` = `false` |
| macOS | **Core Text**, avec lissage des polices : une couverture par pixel | Proche des programmes Mac natifs, avec des fûts un peu plus épais. Pas de bords colorés. Gère les polices variables | Diffère de l'aspect du même programme sur d'autres systèmes | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 bits | **FreeType**, sans hinting, fûts légèrement renforcés | Proche des autres programmes Linux | Nécessite `libfreetype.so.6`. Les polices variables sont dessinées par OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Tous | **Le mode propre à OpenAvalon** | Le même aspect sur tous les systèmes | Diffère de l'aspect des autres programmes du système | Par défaut sous macOS et Linux ; sous Windows, `UseNativeGlyphRasterization` = `false`. Seul mode pour l'instant sur iPad, Android et dans le navigateur |

Lequel choisir :

- **Ne réglez rien sous Windows** pour un programme de bureau normal. **Choisissez les niveaux de gris** pour les fenêtres transparentes, ou quand vous faites des images de votre programme.
- **Activez le rastériseur du système** sous macOS et Linux quand votre programme doit ressembler aux autres. OpenDevelop le fait sur les deux ; sous macOS, **Dessiner le texte à la manière de macOS** dans ses options le désactive.
- **Choisissez celui d'OpenAvalon** quand il doit avoir le même aspect partout.

### Définir le mode {#set-the-text-mode}

Dans le fichier projet :

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Ou dans le code, avec la classe `System.Windows.Media.ProGPU.ProGpuWpfTextRendering` :

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` se définit des deux mêmes façons. Un changement apparaît au prochain dessin de la fenêtre.

### Quand un autre mode prend le relais {#when-another-mode-takes-over}

- Là où ClearType ne peut pas fonctionner, le texte est dessiné en niveaux de gris. `UseClearType` ne change rien en dehors de Windows, et le texte qui y demande ClearType est dessiné par OpenAvalon lui-même.
- OpenAvalon dessine les glyphes que le rastériseur du système ne dessine pas : le texte pivoté sous Windows, et sous macOS et Linux les glyphes en couleur et les tailles inférieures à 6 ou supérieures à 48 pixels physiques.
- `TextOptions.TextRenderingMode` sur un élément l'emporte sur les paramètres.
- La variable d'environnement `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` désactive le rastériseur du système sur tous les systèmes. Utilisez-la pour comparer.

Sous Windows, les développeurs ont comparé les modes avec DirectWrite, avec la police Inter de 12 à 24 pixels, sur une échelle de 0 à 255 : ClearType diffère d'au plus 4, les niveaux de gris d'au plus 2, et le dessin propre à OpenAvalon de 13 à 36 en moyenne.

Cette section décrit OpenAvalon 12.0.0-preview.242. J'ai construit un programme avec les deux paramètres sous macOS, mais je n'ai pas comparé les modes sur chaque système. La disponibilité des polices et les méthodes d'entrée varient selon la plateforme. Voir [Polices, couleurs et thèmes](/fr/manual/appearance#editor-font) pour les paramètres de texte d'OpenDevelop.

## WPF et Windows Forms dans un même programme {#wpf-and-windows-forms-in-one-program}

Un programme peut utiliser les deux frameworks, et le dépôt en contient un exemple (`WpfWinFormsHello`). Ils partagent une partie de la pile située sous eux, mais pas encore la totalité :

| Couche | État |
|---|---|
| Texte et rendu | Partagés : les deux frameworks dessinent via `OpenAvalon.Rendering` et `OpenAvalon.Text` (polices, mise en forme, rastérisation des glyphes, texte enrichi) |
| Méthode d'entrée et boîtes de dialogue de fichiers | Partagées : une seule copie du code sert WPF et Windows Forms |
| WebView2 | Partagé : les contrôles WPF et Windows Forms reposent sur le même cœur WebView2 |
| Accessibilité sous macOS | Partagée : un même pont vers les API d'accessibilité natives sert les deux |
| Assemblys d'exécution | Partagés : une seule copie de `System.Private.Windows.Core` et d'Accessibility |
| Presse-papiers et glisser-déposer avec d'autres programmes | Partagés à partir de 12.0.0-preview.225. Sous Windows, WPF conserve son propre code de presse-papiers |
| Fenêtres et fenêtres contextuelles, moniteurs, boîtes de dialogue de message, de couleur et de police | Pas encore partagées : chaque framework a les siennes |
| `WindowsFormsHost` (Windows Forms dans WPF) | Fonctionne sous macOS et Linux (arm64, Wayland et X11). Sous Windows, le formulaire hébergé apparaît dans la fenêtre WPF ; la saisie, le focus et le redimensionnement à l'intérieur n'ont pas été vérifiés |

J'ai tiré cela de la matrice de prise en charge du dépôt, et je n'ai pas exécuté les exemples pour cette page. « Le texte enrichi est partagé » correspond à la conception de la pile de texte ; je ne l'ai pas vérifié séparément.

## Utilisé chaque jour par un grand programme {#used-every-day-by-a-large-program}

OpenDevelop est un grand programme WPF : un IDE avec ancrage, un éditeur de code, des concepteurs, un terminal, un débogueur et de nombreuses fenêtres Outil. Il s'exécute sur OpenAvalon sous Windows, macOS et Linux, et ses propres tests démarrent le véritable IDE et le pilotent : ils s'exécutent sous Windows et Linux en intégration continue, et sous macOS sur le Mac du développeur. Un problème de mise en page, de saisie, de texte, de fenêtres contextuelles ou de fenêtres apparaît donc d'abord dans OpenDevelop, et il est corrigé dans OpenAvalon. C'est plus d'usage que n'en reçoivent les exemples d'un framework. Cela ne remplace pas le test de votre propre programme sur chaque cible.

## Ce qu'OpenAvalon fournit {#what-openavalon-provides}

En plus d'exécuter des programmes WPF et Windows Forms sur le bureau, OpenAvalon fournit :

| Fonctionnalité | Ce qu'elle vous apporte | État |
|---|---|---|
| Générateur de source XAML | Compile le XAML en code, avec des chemins de liaison typés quand un type de données est fourni | Exécuté sous Windows, macOS, Linux, iOS et Android |
| C#, Visual Basic et F# de la même façon | Le SDK donne aux trois le code de démarrage. Le générateur de source XAML prend en charge Visual Basic avec le même générateur, qui écrit du Visual Basic, et F# avec un outil MSBuild. La voie F# n'a ni expressions C# ni Rechargement à chaud | Des exemples pour F#, et pour Visual Basic avec le générateur et avec du XAML compilé (BAML), ouvrent leur fenêtre sous macOS, Windows et Linux (x64 et ARM64). Leur dessin correct n'a été vérifié que sous macOS |
| NativeAOT | XAML compilé avec publication native pour les chemins d'application pris en charge | Un prototype sous macOS avec une puce Apple ; sur iOS, une application a été compilée à l'avance et exécutée sur le simulateur et un iPad ; prévu ailleurs. Toutes les fonctionnalités WPF ne fonctionnent pas avec le découpage (trimming) ou l'AOT |
| Mobile | Des têtes iOS et Android qui exécutent une application partagée | Les essais ont eu lieu sur le simulateur iOS et l'émulateur Android ; les téléphones sont donc une préversion. La cadence des images sur un appareil Android et une version signée pour le store n'ont pas été essayées |
| Navigateur | Une tête navigateur : la même vue WPF sur un canevas WebGPU en WebAssembly, sur .NET 11, avec Mono AOT pour la publication. La saisie, le presse-papiers, le tactile, le curseur de la souris et les méthodes d'entrée (au moyen de TextCore) sont transmis depuis la page | Une préversion. La tête n'a ni accessibilité, ni vue web, ni impression, ni boîtes de dialogue de fichiers, ni Windows Forms. Essayée dans Chromium et Safari sous macOS et dans Safari sur un iPhone (première image après environ 12 secondes avec Mono AOT et Brotli). Nécessite la charge de travail `wasm-tools` et un navigateur avec WebGPU et exnref de WebAssembly (Chrome 137 ou ultérieur). Non essayés : Firefox, un vrai téléphone Android et un bureau Linux avec GPU. Un navigateur n'a pas de polices système ; une application en chinois, japonais ou coréen sert donc sa propre police |
| Contenu web | Le contrôle `WebBrowser`, avec la vue web du système | Fonctionne sous macOS, iOS et Android ; pas sous Linux. Il n'a pas de `Document`, et sa page se place au-dessus de tout ce que WPF dessine d'autre dans la fenêtre |
| WebView2 | L'API WebView2 dans les espaces de noms de Microsoft, sous la forme `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) au-dessus de la vue web du système. C'est un sous-ensemble de l'API de Microsoft (37 des 127 types du cœur) ; le code ne se compile donc sans modification que s'il n'utilise que ce sous-ensemble. Le `WebBrowser` de WPF et de Windows Forms repose dessus | À partir de preview.199 : macOS, le simulateur iOS, l'émulateur Android et Windows (x64 et ARM64), avec les cookies, les objets hôtes, les autorisations, les téléchargements et les nouvelles fenêtres. Sous Windows, l'exemple WPF a réussi 40 des 42 vérifications ; les deux échecs concernent les téléchargements, qui sont inclus mais pas entièrement vérifiés. Le contrôle Windows Forms n'a pas été essayé sous Windows. Il n'y a pas de backend pour Linux ni pour le navigateur |
| Presse-papiers et glisser-déposer | Texte, HTML, RTF, images, fichiers et formats à vous, échangés avec d'autres programmes, pour WPF et Windows Forms | À partir de 12.0.0-preview.225, sous Windows, macOS et Linux. Le glissement depuis et vers d'autres programmes ne fonctionne pas sur les téléphones ni dans le navigateur. Les [notes d'OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) énumèrent les limites. Essayé sous Windows, avec un programme WPF et un programme Windows Forms : coller une image depuis l'Outil Capture d'écran et déposer un fichier depuis l'Explorateur de fichiers. Les autres formats, le glissement hors d'un programme, macOS et Linux n'ont pas été essayés |
| Impression dans WPF | CUPS sous macOS et Linux, l'écran d'impression du système sur iOS et Android | Exécutée sur ces systèmes. Windows Forms n'imprime que sous Windows |
| Accessibilité | Des ponts de plateforme depuis les homologues d'automatisation WPF vers les API d'accessibilité natives | Partielle sous Windows, macOS, iOS et Android, et absente sous Linux et dans le navigateur. Aucun lecteur d'écran ne l'a encore qualifiée. Testez avec la technologie d'assistance que vous prenez en charge |
| `WindowsFormsHost` | Héberger Windows Forms dans WPF | Fonctionne sous macOS et Linux (arm64). Sous Windows, le formulaire hébergé apparaît ; la saisie, le focus et le redimensionnement n'ont pas été vérifiés |

Pour les exemples actuels et leurs configurations testées, voir le [dépôt OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Obtenir les packages {#get-the-packages}

[Utiliser les packages OpenAvalon](use-openavalon.md) explique la source de packages, la version du SDK et le générateur de source XAML.

## Signaler un problème {#report-a-problem}

Ouvrez une issue dans [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Indiquez la version du package, le système d'exploitation et l'architecture, et joignez un petit programme qui reproduit le problème.
