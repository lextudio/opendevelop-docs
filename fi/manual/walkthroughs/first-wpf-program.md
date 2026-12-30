<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Ensimmäinen WPF-ohjelmasi

Suunnittele ikkuna, pane painike tekemään jotakin ja etsi virheet.

Tämä on IDE:n opastus **Ensimmäinen WPF-ohjelmasi**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Luo WPF-projekti {#create}

Valitse WPF-sovellus, anna nimi ja luo ratkaisu. "OpenAvalon WPF Application" toimii Windowsissa, macOS:ssä ja Linuxissa.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Suunnittele ikkuna {#design}

Avaa MainWindow.xaml. Vedä Button Työkalupakki-paneelista ikkunaan ja muuta sen Content-arvoa Ominaisuudet-paneelissa.

## 3. Pane painike tekemään jotakin {#code}

Kaksoisnapsauta painiketta suunnittelunäkymässä. Editori avaa sen Click-käsittelijän. Kirjoita siihen tämä rivi:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Suorita ohjelma {#run}

Paina F5 ja napsauta painikettasi avautuvassa ikkunassa.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 5. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia sen rivin vasemmalla puolella, jossa on MessageBox.Show. Paina F5 ja napsauta painiketta uudelleen: ohjelma pysähtyy tälle riville. F5 jatkaa, F10 siirtyy seuraavalle riville.

## Lue lisää {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
