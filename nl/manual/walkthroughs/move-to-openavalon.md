<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een WPF- of Windows Forms-programma op elk systeem uitvoeren

Zet een programma over van Microsofts WPF of Windows Forms naar OpenAvalon. Voor veel programma's is dat één regel.

Dit is de rondleiding **Een WPF- of Windows Forms-programma op elk systeem uitvoeren** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Het programma voorbereiden {#prepare}

Commit uw werk, zodat u terug kunt. Het moet een project in SDK-stijl zijn met .NET 10 of .NET 11 als doel. Werk een ouder programma eerst op Windows bij en controleer of het nog werkt. Markeer deze stap daarna als voltooid.

## 2. Eén regel wijzigen {#line}

Open de oplossing. Klik in het venster "Projecten" met de rechtermuisknop op het project en kies "Projectbestand bewerken". Vervang de eerste regel door deze, wijzig verder niets en sla het bestand op:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.247">
```

## 3. Het project bouwen {#build}

Druk op Ctrl+Shift+B. Bij de eerste build wordt OpenAvalon gedownload. Uw XAML en code blijven zoals ze zijn. Meldt de build een fout, zoek die dan op in de handleiding van de laatste stap. Markeer deze stap daarna als voltooid.

## 4. Het ontwerp bekijken {#design}

Open een venster of een formulier. De ontwerpweergave toont het, ook op macOS en Linux. Markeer deze stap daarna als voltooid.

## 5. Het programma uitvoeren {#run}

Druk op F5 en probeer elk venster. Probeer het programma zo mogelijk ook op een tweede systeem.

Knop in de IDE: **Foutopsporing starten**

## 6. Verder {#more}

De handleiding vermeldt wat meer werk vraagt, zoals aanroepen van Windows zelf en besturingselementen van andere bedrijven.

[Handleiding openen](../../ui-framework/migrating.md)

## Meer lezen {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
