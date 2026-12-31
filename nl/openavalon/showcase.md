---
title: OpenAvalon-voorbeeldtoepassingen
description: Echte toepassingen die zijn gebouwd met OpenAvalon, de open-source distributie van WPF en Windows Forms, zoals een IDE en een workflowdesigner.
---

# OpenAvalon-voorbeeldtoepassingen

Deze toepassingen gebruiken OpenAvalon. Beide begonnen als WPF-programma’s voor Windows, en beide zijn open source, dus u kunt lezen hoe ze het hebben gedaan.

| Toepassing | Wat het is | Voorheen | Met OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Een IDE voor C# en .NET | SharpDevelop, voor Windows | Windows, macOS en Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Een designer voor workflows | .NET Framework 4.5.2, voor Windows | .NET 10, voor Linux, macOS en Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/nl/) is de IDE die SharpDevelop voortzet, ontwikkeld door LeXtudio. SharpDevelop draaide alleen op Windows. Met OpenAvalon draait hetzelfde soort WPF-interface op Windows, macOS en Linux: docking, code-editor, designers, debugger, terminal en veel hulpvensters.

![OpenDevelop met de WPF-designer](../../manual/images/designer.png)

Het is ook de grootste test van OpenAvalon: [de eigen tests ervan starten de echte IDE en besturen die](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Functies](../features/README.md) · [Broncode](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) van Andrei Oros laat zien hoe u een designer voor Windows Workflow Foundation in uw eigen toepassing kunt opnemen. Het origineel uit 2014 heeft het .NET Framework en Windows nodig. In december 2026 heeft de auteur het naar .NET 10 en OpenAvalon overgezet, met [CoreWF](https://github.com/UiPath/CoreWF) als workflowruntime.

![Rehosted Workflow Designer, gestopt bij een onderbrekingspunt in een stroomschema](/openavalon/showcase/rehosted-workflow-designer.png)

*Afbeelding: Andrei Oros, uit de opslagplaats van het project, [MIT-licentie](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Meer dan voorheen:** de nieuwe versie kan een workflow debuggen, met onderbrekingspunten, losse stappen en een aanroepstack. Het origineel kon dat niet.
- **Open source helpt:** de eigen workflowdesigner van Microsoft is nooit overgezet. Deze is gebaseerd op de designer in de [OpenDevelop-invoegtoepassingen](https://github.com/lextudio/opendevelop-addins).
- **Waar het draait:** Linux, macOS en Windows, zoals de auteur in de beschrijving van het project zegt.

[Broncode](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Wat er is veranderd ten opzichte van de Windows-versie](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Laat uw toepassing zien {#show-your-application}

Gebruikt u OpenAvalon, of zet u er een programma naar over? Pull requests die meer toepassingen aan deze pagina toevoegen zijn welkom, ook voor werk dat nog niet af is.

Bewerk [deze pagina](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) in de [documentatieopslagplaats](https://github.com/lextudio/opendevelop-docs) en vermeld:

- wat de toepassing is, met een koppeling ernaar
- waarop ze voorheen draaide, en op welke systemen u haar met OpenAvalon hebt uitgeprobeerd
- wat nog niet werkt, als u iets weet

U kunt in `public/openavalon/showcase/` een afbeelding toevoegen die we mogen tonen. Engels is genoeg; wij vertalen de tekst in het Chinees.

Als u liever geen pull request maakt, [open dan een issue](https://github.com/lextudio/openavalon/issues) met dezelfde informatie.

Begin met [Een WPF- of Windows Forms-programma migreren](../ui-framework/migrating.md) om een eigen WPF-programma over te zetten.
