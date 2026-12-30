<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Ditt første WPF-program

Utform et vindu, la en knapp gjøre noe, og feilsøk det.

Dette er gjennomgangen **Ditt første WPF-program** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Opprett et WPF-prosjekt {#create}

Velg et WPF-program, skriv inn et navn og opprett løsningen. "OpenAvalon WPF Application" virker på Windows, macOS og Linux.

Knapp i IDE-en: **Ny løsning**

## 2. Utform vinduet {#design}

Åpne MainWindow.xaml. Dra en Button fra panelet "Verktøykasse" til vinduet, og endre dens Content i panelet "Egenskaper".

## 3. La knappen gjøre noe {#code}

Dobbeltklikk på knappen i designeren. Redigeringsprogrammet åpner Click-behandleren. Skriv denne linjen i den:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Kjør programmet {#run}

Trykk på F5, og klikk på knappen din i vinduet som åpnes.

Knapp i IDE-en: **Start feilsøking**

## 5. Stopp ved et bruddpunkt {#breakpoint}

Klikk i margen til venstre for linjen med MessageBox.Show for å sette et bruddpunkt. Trykk på F5 og klikk på knappen igjen: programmet stopper på denne linjen. F5 fortsetter, F10 går til neste linje.

## Les mer {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
