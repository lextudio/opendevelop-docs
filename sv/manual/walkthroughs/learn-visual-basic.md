<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Lär dig Visual Basic

Skriv ett litet program, se det arbeta och ge nästa program ett fönster.

Det här är genomgången **Lär dig Visual Basic** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Skapa ett konsolprogram {#create}

Välj "Console App", ställ in språket på VB, ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Skriv dina första rader {#write}

Öppna Program.vb från panelen "Projekt" och ersätt texten med de här raderna:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Kör programmet {#run}

Tryck på F5. Programmet frågar efter ditt namn i panelen "Terminal". Klicka där, skriv ditt namn och tryck på Retur.

Knapp i IDE:n: **Starta felsökning**

## 4. Upprepa något {#loop}

Lägg till en loop ovanför End Sub och tryck på F5 igen:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Ändra 3 till ett annat tal och se vad som händer. Markera sedan steget som klart.

## 5. Se programmet arbeta {#breakpoint}

Klicka i marginalen till vänster om raden i loopen för att sätta en brytpunkt och tryck på F5. Programmet stannar där. Peka på i eller name för att se värdet och tryck på F5 för att fortsätta.

## 6. Skapa ett program med ett fönster {#window}

Stoppa programmet med Shift+F5. Skapa sedan en lösning till: välj "OpenAvalon Windows Forms App" och språket VB. Programmet fungerar på Windows, macOS och Linux.

Knapp i IDE:n: **Ny lösning**

## 7. Låt en knapp göra något {#button}

Öppna Form1.vb och dra en Button från panelen "Verktygslåda" till formuläret. Dubbelklicka på den: redigeraren öppnar metoden för klicket. Skriv den här raden ovanför End Sub, tryck på F5 och klicka på din knapp:

```vb
        MessageBox.Show("Hello!")
```

## 8. Lär dig mer {#more}

Handboken berättar mer om Visual Basic med WPF och Windows Forms.

[Öppna handboken](../../../manual/vb-fsharp-desktop.md)

## Läs mer {#read-more}

- [Ditt första projekt](../first-project.md)
