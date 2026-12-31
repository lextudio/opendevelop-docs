---
title: 'Egenskapsredigering for WPF og Windows Forms på Windows, macOS og Linux'
description: Angi skrifter, farger, fargeoverganger, størrelser og marger i det gratis utviklingsmiljøet OpenDevelop uten å skrive inn verdier for hånd, for WPF-vinduer og Windows Forms-skjemaer.
---

# Egenskapsredigering for WPF og Windows Forms

Panelet **Egenskaper** i OpenDevelop viser hva du kan endre ved elementet du har merket i en design. Fra 6.0.0 har skrifter, farger og layout egne redigeringsfelt der. De ser like ut for et WPF-vindu og for et Windows Forms-skjema.

## Hva du kan gjøre {#what-you-can-do}

- **Skrift:** velg familie, størrelse og stiler [på ett sted](../manual/designers.md#font-area).
- **Farge:** velg en farge, eller skriv inn tallverdiene, [under egenskapen](../manual/designers.md#brush-area). Designen viser den med en gang.
- **Fargeovergang:** gi et WPF-element en pensel med flere farger, og flytt dem i en stolpe.
- **Størrelse og plassering:** skriv begge tallene [på én linje](../manual/designers.md#layout-area). WPF har knapper for justering i stedet for plassering.
- **Marg og utfylling:** bruk en boks for hver side, eller skriv `8,4` i én boks for å angi alle fire.
- **Hendelser:** skriv navnet på en behandler ved siden av en hendelse, så [skriver designeren metoden](../manual/designers.md#event-names).

Ett **Angre** tar tilbake én endring.

## Hva som skjer med koden din {#what-becomes-of-your-code}

Panelet har ikke noe eget format. En endring i et WPF-vindu er et attributt eller et element i XAML-koden. En endring i et skjema er en linje i `InitializeComponent`, for eksempel denne for en farge med et navn:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Greit å vite {#good-to-know}

- Windows Forms har ingen fargeoverganger eller bilder i dette redigeringsfeltet, fordi fargene der er vanlige farger.
- For Microsofts WPF og Windows Forms virker designvisningen bare på Windows. På macOS og Linux trenger prosjektet [OpenAvalon](../ui-framework/migrating.md).
- Jeg prøvde disse redigeringsfeltene på macOS med Apple silicon, med en testversjon av 6.0.0. Brukerhåndboken sier [hva som ble prøvd og hva som ikke ble det](../manual/designers.md#brush-area).

Se også [WPF-designeren](wpf-designer.md) og [Windows Forms-designeren](windows-forms-designer.md). Neste: [installer OpenDevelop](../manual/installation.md).
