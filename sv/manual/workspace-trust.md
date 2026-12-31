# Varför OpenDevelop frågar om du litar på en mapp

När du öppnar en lösning från en mapp som är ny för OpenDevelop frågar det om du litar på mappen. Den här sidan förklarar varför. Hur du svarar beskrivs i [Ditt första projekt](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Öppna ett projekt som du redan har](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Att öppna ett projekt kan köra dess kod {#opening-a-project-can-run-its-code}

En lösning är mer än text. Flera saker som en utvecklingsmiljö gör med den kör kod som följde med lösningen:

| Arbete | Kör kod från mappen eftersom |
|---|---|
| Återställning och bygge | MSBuild kör de mål och uppgifter som projektfilerna anger |
| Kodanalys | Roslyn-analysverktyg och källgeneratorer läses in i utvecklingsmiljön |
| Körning, felsökning och test | Programmet och dess tester startas |
| Designers | Designvyn läser in projektets sammansättningar och kör konstruktorerna för dess kontroller |
| Språktjänster | Komplettering och fel behöver referenserna, vilket startar språkvärdarna |
| Terminal | Ett skal startar i mappen |

En mapp från en okänd källa kan därför göra vad som helst på din dator så snart något av detta startar.

## Begränsat läge {#restricted-mode}

Om du inte litar på mappen öppnar OpenDevelop lösningen i Begränsat läge. Inget av arbetet ovan körs: du kan läsa och redigera filerna, med enbart grammatikens färger, och ingenting byggs eller startas. Terminalen säger det i statusraden. **Återställ paket** och **Kör utan felsökare** kontrollerar också förtroendet.

Ett förtroendebeslut omfattar mappen och allt under den. OpenDevelop låter dig inte lita på en hel enhet eller din användarmapp, eftersom det skulle omfatta alldeles för mycket.
