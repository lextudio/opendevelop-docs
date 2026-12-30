<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Ensimmäinen Windows Forms -ohjelmasi

Suunnittele ikkuna, pane painike tekemään jotakin ja etsi virheet.

Tämä on IDE:n opastus **Ensimmäinen Windows Forms -ohjelmasi**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Luo Windows Forms -projekti {#create}

Valitse Windows Forms -sovellus, anna nimi ja luo ratkaisu. "OpenAvalon Windows Forms App" toimii Windowsissa, macOS:ssä ja Linuxissa.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Suunnittele ikkuna {#design}

Avaa Form1.cs. Vedä Button Työkalupakki-paneelista lomakkeelle ja muuta sen Text-arvoa Ominaisuudet-paneelissa.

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

Paina F5 ja napsauta painikettasi avautuvassa ikkunassa.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 4. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia sen rivin vasemmalla puolella, jossa on MessageBox.Show. Paina F5 ja napsauta painiketta uudelleen: ohjelma pysähtyy tälle riville. F5 jatkaa, F10 siirtyy seuraavalle riville.

## Lue lisää {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
