<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Opi F#:ää

Kokeile riviä heti ja kirjoita sitten pieni ohjelma, jossa on yhdiste, kaksi tiedostoa ja keskeytyskohta.

Tämä on IDE:n opastus **Opi F#:ää**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Avaa F# Interactive {#interactive}

F# Interactive suorittaa koodin sitä mukaa kuin annat sen, ilman projektia. Se avautuu Terminaali-paneeliin.

Painike IDE:ssä: **F# Interactive**

## 2. Kokeile muutamaa riviä {#try}

Kirjoita nämä rivit F# Interactiveen ja paina jokaisen jälkeen Enter:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Vastaukset ovat 3 ja 55. Kaksi puolipistettä päättää syötteen, ja \|> välittää arvon seuraavalle funktiolle. Merkitse sitten tämä vaihe tehdyksi.

## 3. Luo F#-ohjelma {#create}

Valitse Tiedosto > Uusi > Ratkaisu. Valitse ikkunassa "Console App", aseta kieleksi F#, anna nimi ja luo ratkaisu.

## 4. Kirjoita ohjelma {#write}

Avaa Program.fs Projektit-paneelista ja korvaa sen teksti näillä riveillä:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape on yhdiste: sen arvo on joko ympyrä tai suorakulmio. match-lausekkeessa on rivi kullekin tapaukselle.

## 5. Suorita ohjelma {#run}

Paina F5. Terminaali-paneeli näyttää molemmat muodot ja niiden pinta-alat, 3.1 ja 6.0.

## 6. Anna kääntäjän löytää, mitä puuttuu {#case}

Lisää tämä rivi sen rivin alapuolelle, jolla on Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop varoittaa nyt match-kohdassa: tapaus Square puuttuu. Lisää tämä rivi sen rivin alapuolelle, jolla on \| Circle radius, niin varoitus katoaa:

```fsharp
    | Square side -> side * side
```

Merkitse sitten tämä vaihe tehdyksi.

## 7. Käytä kahta tiedostoa {#files}

Napsauta projektia hiiren kakkospainikkeella, valitse Lisää > Uusi kohde ja luo tyhjä tiedosto nimeltä Shapes.fs. Siirrä siihen kaikki for-rivin yläpuolella oleva ja lisää sen alkuun tämä:

```fsharp
module Shapes
```

Program.fs-tiedoston ensimmäiseksi riviksi tulee:

```fsharp
open Shapes
```

F# kääntää tiedostot Projektit-paneelin järjestyksessä, joten Shapes.fs-tiedoston on oltava Program.fs-tiedoston yläpuolella. Tiedoston pikavalikon "Siirrä ylös" ja "Siirrä alas" muuttavat järjestystä. Merkitse sitten tämä vaihe tehdyksi.

## 8. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia sen rivin vasemmalla puolella, jolla on \| Circle radius, ja paina F5. Kun ohjelma pysähtyy, vie osoitin kohtaan radius tai katso Paikalliset muuttujat -paneelista (Näytä > Virheenkorjaus > Paikalliset muuttujat). F10 siirtyy seuraavalle riville, F5 jatkaa.

## 9. Jatka oppimista {#more}

Käyttöohje kertoo, mikä toimii F#-projekteissa ja miten koodia testataan ja muotoillaan.

[Avaa käyttöohje](../../../manual/fsharp.md)

## Lue lisää {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
