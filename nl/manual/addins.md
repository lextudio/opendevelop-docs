# Invoegtoepassingen

Invoegtoepassingen voegen functies aan OpenDevelop toe, zoals een designer of een taal. OpenDevelop wordt met veel ervan geleverd. **Beheer van invoegtoepassingen** installeert er meer en kan ze ook bijwerken en verwijderen.

Open het met **Extra > Beheer van invoegtoepassingen**.

![Beheer van invoegtoepassingen](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een invoegtoepassing publiceren](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## De lijsten {#the-lists}

Het beheerprogramma heeft drie lijsten:

- **Geïnstalleerd** toont de invoegtoepassingen die u hebt geïnstalleerd. Selecteer **Vooraf geïnstalleerde invoegtoepassingen weergeven** om ook de invoegtoepassingen te zien die met OpenDevelop worden meegeleverd.
- **Beschikbaar** toont invoegtoepassingen die u kunt installeren.
- **Updates** toont nieuwere versies van de invoegtoepassingen die u hebt.

Typ in het vak **Zoeken** om een lijst te beperken.

## Een invoegtoepassing installeren {#install-an-addin}

Selecteer een invoegtoepassing in **Beschikbaar** en kies **Installeren**. Kies **Installeren vanuit archief** en selecteer het `.odaddin`- of `.addin`-bestand om een invoegtoepassing uit een bestand te installeren. Wanneer u een `.odaddin`-bestand opent met **Bestand > Openen > Bestand**, vraagt OpenDevelop ook of u het wilt installeren; dat heb ik niet uitgeprobeerd. Een wijziging wordt van kracht nadat u OpenDevelop opnieuw hebt gestart. Een invoegtoepassing wordt uitgeschakeld met **Uitschakelen** en verwijderd met **Verwijderen**.

## Waar invoegtoepassingen vandaan komen {#where-addins-come-from}

Het beheerprogramma toont de invoegtoepassingen die op GitHub zijn uitgebracht door opslagplaatsen die u vertrouwt. OpenDevelop 6.0 vertrouwt bij het begin `lextudio/opendevelop-addins`. Voeg andere toe in **Extra > Opties > Invoegtoepassingen > Vertrouwde opslagplaatsen**, als `owner/repository`. **Extra > Opties > Invoegtoepassingen > Algemeen** bevat de optie om automatisch op updates te controleren.

Een invoegtoepassing draait binnen OpenDevelop met al uw rechten en kan dus alles wat u kunt. Vertrouw alleen opslagplaatsen waarvan u de auteurs kent.

Een invoegtoepassing die uw systeem niet ondersteunt, wordt bij het installeren geweigerd, met een bericht dat de ondersteunde systemen noemt.

## Invoegtoepassingen uit de opslagplaats opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

De opslagplaats `lextudio/opendevelop-addins` publiceert de invoegtoepassingen die niet in het OpenDevelop-pakket zitten, zoals een HTTP-client, een profiler, codedekking, C++-projecten en de Workflow Designer. Ze zijn minder stabiel en krijgen minder ondersteuning dan de invoegtoepassingen die met OpenDevelop worden geleverd. [Extra invoegtoepassingen (preview)](extra-addins.md) somt ze op en beschrijft wat bij het uitproberen is gezien.

## Zelf een invoegtoepassing schrijven {#write-your-own}

Zie de [handleiding voor uitbreidbaarheid](../extensibility/README.md).
