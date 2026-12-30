<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Een OpenAvalon-app publiceren

Maak een pakket van uw programma dat anderen kunnen installeren.

Dit is de rondleiding **Een OpenAvalon-app publiceren** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Open of maak het programma {#create}

Open uw OpenAvalon-project, of kies Bestand > Nieuw > Oplossing en dan "OpenAvalon WPF Application".

## 2. Controleer of het werkt {#run}

Druk op F5 en probeer het programma. Sluit het daarna.

## 3. Start de wizard {#wizard}

Selecteer het project in het venster "Projecten" en druk op deze knop, of klik met de rechtermuisknop op het project en kies "Publiceren". Kies wat anderen krijgen: een .msix-pakket wordt op Windows gemaakt, een .app of .dmg op macOS, een .deb-pakket op Linux en macOS.

Knop in de IDE: **Publiceren**

## 4. Beschrijf de toepassing {#about}

Voer de naam, de toepassings-ID en de versie in. De ID blijft voor alle versies gelijk, bijvoorbeeld com.example.myapp. Deze waarden worden in het projectbestand opgeslagen. Voer voor een Linux-pakket ook de beheerder in.

## 5. Beslis over de ondertekening {#sign}

Een ondertekend pakket wordt zonder waarschuwing geïnstalleerd. Daarvoor hebt u een certificaat voor Windows nodig, of een Developer ID van Apple voor macOS. U kunt de ondertekening weglaten terwijl u de wizard uitprobeert.

## 6. Haal het pakket op {#result}

De laatste pagina bouwt het pakket. "In map tonen" brengt u naar het bestand. De pagina toont ook de opdracht, die u in eigen scripts kunt gebruiken.

## 7. Probeer het op een andere computer {#try}

Installeer het pakket op een computer zonder .NET SDK. Verhoog de versie voordat u opnieuw publiceert.

## Meer lezen {#read-more}

- [Publish a program](../../../manual/publishing.md)
