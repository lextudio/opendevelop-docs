<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Ditt första Windows Forms-program

Designa ett fönster, låt en knapp göra något och felsök det.

Det här är genomgången **Ditt första Windows Forms-program** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Skapa ett Windows Forms-projekt {#create}

Välj ett Windows Forms-program, ange ett namn och skapa lösningen. "OpenAvalon Windows Forms App" fungerar på Windows, macOS och Linux.

Knapp i IDE:n: **Ny lösning**

## 2. Designa fönstret {#design}

Öppna Form1.cs. Dra en Button från panelen "Verktygslåda" till formuläret och ändra dess Text i panelen "Egenskaper".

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

Tryck på F5 och klicka på din knapp i fönstret som öppnas.

Knapp i IDE:n: **Starta felsökning**

## 4. Stanna vid en brytpunkt {#breakpoint}

Klicka i marginalen till vänster om raden med MessageBox.Show för att sätta en brytpunkt. Tryck på F5 och klicka på knappen igen: programmet stannar på den raden. F5 fortsätter, F10 går till nästa rad.

## Läs mer {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
