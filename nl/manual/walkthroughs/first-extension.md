<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Schrijf een eenvoudige invoegtoepassing

Voeg een eigen opdracht toe aan het menu "Extra" van OpenDevelop.

Dit is de rondleiding **Schrijf een eenvoudige invoegtoepassing** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Maak het project voor de invoegtoepassing {#create}

Kies "OpenDevelop Extension", voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. Bekijk de opdracht {#look}

Open HelloCommand.cs vanuit het venster "Projecten". \[Contribution\] vertelt de build dat de klasse iets aan de IDE toevoegt. CommandConfiguration bevat de naam van de opdracht en het menu. ExecuteCommandAsync wordt uitgevoerd als de gebruiker de opdracht kiest.

## 3. Wijzig het bericht {#change}

Vervang in ExecuteCommandAsync "Hello from" door een eigen tekst.

## 4. Probeer de invoegtoepassing {#run}

Druk op F5. Er start een tweede OpenDevelop met uw invoegtoepassing en met eigen instellingen. Kies uw opdracht in het menu "Extra" daarvan.

Knop in de IDE: **Foutopsporing starten**

## 5. Debug de invoegtoepassing {#breakpoint}

Klik in de marge links van de regel die begint met "string document" om een onderbrekingspunt in te stellen en kies uw opdracht opnieuw in de tweede OpenDevelop. De eerste laat zien waar het is gestopt.

## 6. Verder {#more}

De handleiding laat zien hoe u hulpvensters, opties, editorfuncties en teksten in meerdere talen toevoegt en hoe u uw invoegtoepassing publiceert.

[Handleiding openen](../../../extensibility/getting-started.md)
