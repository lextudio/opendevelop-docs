<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# C# i én fil

Skriv, kjør og feilsøk et program uten prosjekt.

Dette er gjennomgangen **C# i én fil** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett filen {#create}

Velg "C# File-Based App" og lagre filen som hello.cs i en tom mappe.

Knapp i IDE-en: **Ny fil**

## 2. Skriv programmet {#write}

Erstatt teksten i filen med disse linjene og lagre den:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Kjør det {#run}

Høyreklikk i redigeringsprogrammet og velg "Kjør filbasert app", eller bruk denne knappen. Utdataene vises i panelet "Terminal".

Knapp i IDE-en: **Kjør filbasert app**

## 4. Stopp ved et stoppunkt {#breakpoint}

Klikk i margen til venstre for linjen med Console.WriteLine for å sette et stoppunkt, og start feilsøkeren med denne knappen. Når programmet stopper, kan du se på i og name i panelet "Lokale variabler" (Vis > Feilsøking > Lokale variabler). F10 går til neste linje, F5 fortsetter.

Knapp i IDE-en: **Feilsøk filbasert app**

## 5. Gi det et argument {#arguments}

Velg Feilsøking > Startinnstillinger for filbasert app. Angi argumentene i filen som åpnes, lagre den og kjør programmet på nytt:

```json
"commandLineArgs": "Ada"
```

## 6. Bruk en NuGet-pakke {#package}

Legg disse to linjene øverst i hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Legg til denne linjen på slutten og kjør programmet på nytt:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Gjør det om til et prosjekt {#convert}

Når programmet vokser ut av én fil, skriver denne knappen et prosjekt i en mappe ved siden av. Filen din forblir som den er.

Knapp i IDE-en: **Konverter filbasert app til prosjekt**

## Les mer {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Prosjekter og løsninger](../projects.md#file-based-apps)
