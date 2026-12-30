<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# C# i en enda fil

Skriv, kör och felsök ett program utan projekt.

Det här är genomgången **C# i en enda fil** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa filen {#create}

Välj "C# File-Based App" och spara filen som hello.cs i en tom mapp.

Knapp i IDE:n: **Ny fil**

## 2. Skriv programmet {#write}

Ersätt texten i filen med dessa rader och spara den:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Kör det {#run}

Högerklicka i redigeraren och välj "Kör filbaserad app", eller använd den här knappen. Utdata visas i panelen "Terminal".

Knapp i IDE:n: **Kör filbaserad app**

## 4. Stanna vid en brytpunkt {#breakpoint}

Klicka i marginalen till vänster om raden med Console.WriteLine för att sätta en brytpunkt och starta sedan felsökaren med den här knappen. När programmet stannar tittar du på i och name i panelen "Lokala variabler" (Visa > Felsök > Lokala variabler). F10 går till nästa rad, F5 fortsätter.

Knapp i IDE:n: **Felsök filbaserad app**

## 5. Ge det ett argument {#arguments}

Välj "Felsök > Startinställningar för filbaserad app". Ange argumenten i filen som öppnas, spara den och kör programmet igen:

```json
"commandLineArgs": "Ada"
```

## 6. Använd ett NuGet-paket {#package}

Lägg dessa två rader överst i hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Lägg till den här raden sist och kör programmet igen:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Gör om det till ett projekt {#convert}

När programmet växer ur en fil skriver den här knappen ett projekt i en mapp bredvid. Din fil lämnas som den är.

Knapp i IDE:n: **Konvertera filbaserad app till projekt**

## Läs mer {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projekt och lösningar](../projects.md#file-based-apps)
