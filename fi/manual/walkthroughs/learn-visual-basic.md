<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Opi Visual Basicia

Kirjoita pieni ohjelma, seuraa sen toimintaa ja anna seuraavalle ikkuna.

Tämä on IDE:n opastus **Opi Visual Basicia**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Luo konsoliohjelma {#create}

Valitse "Console App", aseta kieleksi VB, anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Kirjoita ensimmäiset rivit {#write}

Avaa Program.vb Projektit-paneelista ja korvaa sen teksti näillä riveillä:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Suorita ohjelma {#run}

Paina F5. Ohjelma kysyy nimeäsi Terminaali-paneelissa. Napsauta sitä, kirjoita nimesi ja paina Enter.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 4. Toista jotakin {#loop}

Lisää silmukka End Sub -rivin yläpuolelle ja paina uudelleen F5:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Vaihda 3 toiseksi luvuksi ja katso, mitä tapahtuu. Merkitse sitten tämä vaihe tehdyksi.

## 5. Seuraa ohjelman toimintaa {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia silmukan rivin vasemmalla puolella ja paina F5. Ohjelma pysähtyy siihen. Vie osoitin kohtaan i tai name nähdäksesi sen arvon ja jatka painamalla F5.

## 6. Luo ohjelma, jossa on ikkuna {#window}

Pysäytä ohjelma painamalla Vaihto+F5. Luo sitten toinen ratkaisu: valitse "OpenAvalon Windows Forms App" ja kieleksi VB. Se toimii Windowsissa, macOS:ssä ja Linuxissa.

Painike IDE:ssä: **Uusi ratkaisu**

## 7. Pane painike tekemään jotakin {#button}

Avaa Form1.vb ja vedä Button Työkalupakki-paneelista lomakkeelle. Kaksoisnapsauta sitä: editori avaa metodin sen napsautukselle. Kirjoita tämä rivi End Sub -rivin yläpuolelle, paina F5 ja napsauta painikettasi:

```vb
        MessageBox.Show("Hello!")
```

## 8. Jatka oppimista {#more}

Käyttöohje kertoo lisää Visual Basicista WPF:n ja Windows Formsin kanssa.

[Avaa käyttöohje](../../../manual/vb-fsharp-desktop.md)

## Lue lisää {#read-more}

- [Ensimmäinen projektisi](../first-project.md)
