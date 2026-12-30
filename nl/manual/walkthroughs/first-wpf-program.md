<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Uw eerste WPF-programma

Ontwerp een venster, laat een knop iets doen en spoor fouten op.

Dit is de rondleiding **Uw eerste WPF-programma** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Een WPF-project maken {#create}

Kies een WPF-toepassing, voer een naam in en maak de oplossing. "OpenAvalon WPF Application" werkt op Windows, macOS en Linux.

Knop in de IDE: **Nieuwe oplossing**

## 2. Het venster ontwerpen {#design}

Open MainWindow.xaml. Sleep een Button uit het venster "Werkset" naar uw venster en wijzig de Content in het venster "Eigenschappen".

## 3. De knop iets laten doen {#code}

Dubbelklik in de ontwerper op de knop. De editor opent de Click-handler. Schrijf deze regel erin:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Het programma uitvoeren {#run}

Druk op F5 en klik op uw knop in het venster dat opent.

Knop in de IDE: **Foutopsporing starten**

## 5. Stoppen bij een onderbrekingspunt {#breakpoint}

Klik in de marge links van de regel met MessageBox.Show om een onderbrekingspunt in te stellen. Druk op F5 en klik opnieuw op de knop: het programma stopt op deze regel. F5 gaat door, F10 gaat naar de volgende regel.

## Meer lezen {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
