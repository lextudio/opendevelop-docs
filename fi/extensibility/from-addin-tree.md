# Siirtyminen AddIn-puun rajapinnasta

Versioon 5.9.8 asti OpenDevelopin apuohjelmat käyttivät SharpDevelopilta perittyä rajapintaa: käsin kirjoitettua `.addin`-tiedostoa, joka sijoittaa AddIn-puuhun luokkia, kuten `AbstractMenuCommand`. OpenDevelop 6.0.0 korvaa sen `OpenDevelop.Extensibility`-rajapinnalla ja merkitsee sen vanhentuneeksi.

Vanhentunut tarkoittaa, että nämä luokat ovat yhä olemassa versiossa 6.0.0 ja että kääntäjä antaa varoituksen `OD0001`, kun käytät niitä. Älä aloita uutta apuohjelmaa niillä, ja suunnittele nykyisten siirtämistä.

Jotkin muut vanhat tyypit ovat poistuneet. 6.0.0 poisti `ICSharpCode.SharpDevelop`-kokoonpanosta 49 julkista tyyppiä, joita eivät käyttäneet OpenDevelop eivätkä sen omat apuohjelmat, kuten käyttämättömän NuGet-moottorin ja osia vanhasta luokkamallista. Jotakin näistä käyttävä apuohjelma ei enää käänny versiota 6.0.0 vastaan. Niillä ei ole suoraa korvaajaa; etsi tehtävä alla olevasta taulukosta.

## Mikä korvaa mitä {#what-replaces-what}

| AddIn-puun rajapinta | OpenDevelop.Extensibility |
|---|---|
| Käsin kirjoitettu `.addin`-tiedosto | `[Contribution]`-luokat; koonti luo tiedoston |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` ja `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) ja `ClientContextKey` |
| `IDoozer` | Ei suoraa vastinetta. `HostContribution` kattaa joitakin IDE:n laajennuspisteitä, vain prosessin sisällä. |
| Komento, joka käynnistyy IDE:n mukana | `RunAtStartup` `CommandConfiguration`-oliossa |
| Paneeli | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Asetuspaneeli | [Asetukset](settings.md) tai `OptionsPage` omaa sivua varten |

Myös staattiset palveluluokat ovat vanhentuneita. `Extensibility` toimii kummassakin isännöintimallissa. IDE:n prosessissa suoritettava koodi, jolla ei ole `Extensibility`-oliota käsillä, voi käyttää `SD`:n palveluolioita, jotka eivät ole vanhentuneita.

| Staattinen luokka | Laajennusosassa | Prosessin sisällä, ilman `Extensibility`-oliota |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Setting`, jota luetaan `Extensibility.Settings()`-alueen kautta | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` ja muut koontikomennot | `Workspaces().BuildAsync`, `RebuildAsync` tai `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` tai `RunAsync` | `SD.Debugger` |

## Siirry kahdessa vaiheessa {#move-in-two-steps}

Kaikkea ei tarvitse kirjoittaa uudelleen kerralla.

1. **Muuta ensin lisäykset.** Korvaa `.addin`-tiedosto ja komentoluokat ja aseta `ExtensionConfiguration`-oliossasi `RequiresInProcessHosting = true`. Laajennus toimii silloin yhä IDE:n prosessissa, jossa nykyinen koodisi voi käyttää IDE:n palveluja.
2. **Poistu sitten IDE:n prosessista.** Korvaa IDE:n palvelujen kutsut `Extensibility`-oliolla ja poista `RequiresInProcessHosting`. Ohita tämä vaihe, jos tarvitset jotakin, mikä toimii vain prosessin sisällä.

## Mitä on syytä huomioida {#what-to-watch-for}

- **Säikeet:** `ExecuteCommandAsync` suoritetaan taustasäikeessä. Vanhat komennot suoritettiin käyttöliittymäsäikeessä. Prosessin sisäiset komennot, jotka käsittelevät IDE:n omia olioita, voivat periytyä luokasta `MainThreadCommand`.
- **Käyttäjän pikanäppäimet:** käyttäjän muuttama pikanäppäin on sidottu komennon täydelliseen luokan nimeen. Säilytä nimi, niin pikanäppäin säilyy.
- **Kohtien tunnisteet:** jos muut apuohjelmat sijoittavat kohtiaan sinun kohtiesi viereen, säilytä vanha id `ItemId`-ominaisuudella.
- **Tunniste:** säilytä vanhan manifestin tunniste `ExtensionMetadata`-olion ensimmäisenä argumenttina, jotta käyttäjät saavat päivityksen eivätkä toista apuohjelmaa.
- **IDE:n vanhemmat versiot:** siirretty apuohjelma ei toimi versiossa 5.9.8 eikä sitä vanhemmissa. Jätä viimeisin vanha julkaisusi näiden käyttäjien saataville.
