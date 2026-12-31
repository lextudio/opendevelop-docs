# Asetukset

Esittele asetus, niin OpenDevelop tallentaa sen arvon ja näyttää sen laajennuksesi sivulla kohdassa **Työkalut > Asetukset**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Argumentit ovat tunniste, käyttäjille näkyvä nimi ja oletusarvo. Aloita tunniste laajennuksesi nimellä äläkä muuta sitä myöhemmin: tallennettu arvo kuuluu tunnisteelle.

## Asetusten lajit {#kinds-of-settings}

| Metodi | Arvo |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Luku, jolla voi olla vähimmäis- ja enimmäisarvo |
| `Setting.Enum` | Yksi useasta nimetystä vaihtoehdosta |
| `Setting.FormattedString` | Tunnetussa muodossa oleva teksti, kuten polku, päivämäärä tai URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Luettelo |

`Setting.FormattedString` ja `SettingStringFormat.Secret()` peittävät tekstin asetussivulla. Arvo tallennetaan kuten muutkin asetukset eikä sitä **salata**, joten älä käytä sitä salasanoille tai tokeneille.

## Lue ja kirjoita {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` palauttaa oletusarvon, jos käyttäjä ei ole valinnut arvoa. Kirjoita useita asetuksia kerralla metodilla `WriteAsync`. Saat ilmoitukset muutoksista metodilla `SubscribeAsync`; vapauta tulos, kun olet valmis.

## Järjestä sivu {#arrange-the-page}

Selitä asetus ominaisuudella `Description` ja ryhmittele asetukset otsikon alle ominaisuudella `ParentCategory`. `EnabledWhen` ja `VisibleWhen` tekevät asetuksesta toisesta asetuksesta riippuvan.

## Palauta oletusarvot {#reset-to-defaults}

Sivu, jonka arvoja laajennuksesi säilyttää itse (`ExternalSettingsProvider`), voi tarjota toiminnon **Palauta oletusarvot**. Anna `DefaultValue` jokaiselle asetukselle, jolla on oletus:

```csharp
setting.DefaultValue = "Hello";
```

Painike asettaa oletukset sivulle, ja ne tallennetaan, kun käyttäjä valitsee **OK**. Asetus, jolla ei ole oletusta, pysyy ennallaan. Arvo luetaan kerran, kun laajennus koostetaan, joten se ei saa riippua tietokoneesta.

`DefaultValue` kuuluu laajennusrajapinnan versioon 1.3. Sitä käyttävä laajennus vaatii OpenDevelop 6.0.1:n tai uudemman.

Lisää jäseniä on [viitteessä](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
