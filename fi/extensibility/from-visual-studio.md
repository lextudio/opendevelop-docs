# Siirtyminen Visual Studiosta

`OpenDevelop.Extensibility` noudattaa Microsoftin [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) SDK:n rakennetta. Jos tunnet kyseisen SDK:n, tunnistat useimmat nimet. Se on silti erillinen toteutus: binääri- tai lähdekoodiyhteensopivuutta ei ole, ja Visual Studion laajennus on siirrettävä ja koostettava uudelleen.

Vanhempaan VSSDK:hon perustuville laajennuksille (`AsyncPackage`, `.vsct`-tiedostot, MEF-editorikomponentit) ei ole tässä suoraa vastinetta.

## Nimet {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Samat |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Samat |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Samat; myös työkalurivit käyttävät `MenuChild`-olioita |
| `GroupPlacement` | `SeparatorBefore` ja `Order` tai `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Samat, avaimia on enemmän |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | `int`-siirtymä |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Samat |
| `LanguageServerProvider` | Sama |
| `DebuggerVisualizerProvider` | Sama |

## Erot {#differences}

- **Muokkaaminen:** erä ottaa tilannevedoksen suoraan: `batch.Replace(view.Document, range, text)`. Metodia `AsEditable(batch)` ei ole.
- **XAML:** annat XAML:n `RemoteUserControl`-oliolle merkkijonona. Sitä ei haeta upotetusta resurssista, jolla on luokan nimi.
- **Manifesti:** `.vsixmanifest`-tiedostoa ei ole. Koonti luo `.addin`-tiedoston koodistasi.
- **Paketti:** `.vsix`-tiedoston sijaan `.odaddin`-tiedosto, joka julkaistaan GitHub Releases -julkaisuissa eikä Marketplacessa.
- **Järjestelmät:** OpenDevelop toimii myös macOS:ssä ja Linuxissa. Vältä vain Windowsissa toimivia rajapintoja tai rajaa laajennus `InstallationTargetOperatingSystems`-ominaisuudella sen `ExtensionMetadata`-oliossa.
- **Kielipalvelut:** kaikkea Visual Studioon itseensä kuuluvaa, kuten Roslyn-työtiloja, ei ole saatavilla.
