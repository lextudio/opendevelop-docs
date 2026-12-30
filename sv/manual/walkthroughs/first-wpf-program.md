<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Ditt första WPF-program

Designa ett fönster, låt en knapp göra något och felsök det.

Det här är genomgången **Ditt första WPF-program** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Skapa ett WPF-projekt {#create}

Välj ett WPF-program, ange ett namn och skapa lösningen. "OpenAvalon WPF Application" fungerar på Windows, macOS och Linux.

Knapp i IDE:n: **Ny lösning**

## 2. Designa fönstret {#design}

Öppna MainWindow.xaml. Dra en Button från panelen "Verktygslåda" till fönstret och ändra dess Content i panelen "Egenskaper".

## 3. Låt knappen göra något {#code}

Dubbelklicka på knappen i designern. Redigeraren öppnar dess Click-hanterare. Skriv den här raden i den:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Kör programmet {#run}

Tryck på F5 och klicka på din knapp i fönstret som öppnas.

Knapp i IDE:n: **Starta felsökning**

## 5. Stanna vid en brytpunkt {#breakpoint}

Klicka i marginalen till vänster om raden med MessageBox.Show för att sätta en brytpunkt. Tryck på F5 och klicka på knappen igen: programmet stannar på den raden. F5 fortsätter, F10 går till nästa rad.

## Läs mer {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
