<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Lær Visual Basic

Skriv et lite program, se det i arbeid og gi det neste et vindu.

Dette er gjennomgangen **Lær Visual Basic** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Opprett et konsollprogram {#create}

Velg "Console App", sett språket til VB, skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Skriv de første linjene {#write}

Åpne Program.vb fra panelet "Prosjekter" og erstatt teksten med disse linjene:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Kjør programmet {#run}

Trykk på F5. Programmet spør etter navnet ditt i panelet "Terminal". Klikk der, skriv navnet ditt og trykk på Enter.

Knapp i IDE-en: **Start feilsøking**

## 4. Gjenta noe {#loop}

Legg til en løkke over End Sub og trykk på F5 igjen:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Endre 3 til et annet tall og se hva som skjer. Merk deretter trinnet som fullført.

## 5. Se programmet i arbeid {#breakpoint}

Klikk i margen til venstre for linjen i løkken for å sette et bruddpunkt, og trykk på F5. Programmet stopper der. Pek på i eller name for å se verdien, og trykk på F5 for å fortsette.

## 6. Opprett et program med et vindu {#window}

Stopp programmet med Shift+F5. Opprett deretter en ny løsning: velg "OpenAvalon Windows Forms App" og språket VB. Programmet virker på Windows, macOS og Linux.

Knapp i IDE-en: **Ny løsning**

## 7. La en knapp gjøre noe {#button}

Åpne Form1.vb og dra en Button fra panelet "Verktøykasse" til skjemaet. Dobbeltklikk på den: redigeringsprogrammet åpner metoden for klikket. Skriv denne linjen over End Sub, trykk på F5 og klikk på knappen din:

```vb
        MessageBox.Show("Hello!")
```

## 8. Lær mer {#more}

Håndboken forteller mer om Visual Basic med WPF og Windows Forms.

[Åpne håndboken](../../../manual/vb-fsharp-desktop.md)

## Les mer {#read-more}

- [Ditt første prosjekt](../first-project.md)
