# Oversette mange filer sammen

Et oversettelsesprosjekt samler alle filene med tekster i ett arbeidsområde. Du ser hver tekst for et språk i én liste, med filen den står i, og de samme termene brukes overalt. OpenDevelop selv oversettes med et slikt. For å redigere en enkelt fil, se [Oversette .resx-filer](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Translate a program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Oversette OpenDevelop {#translate-opendevelop}

1. Hent kildekoden: klon `https://github.com/lextudio/OpenDevelop`.
2. Velg **Fil > Åpne > Prosjekt/løsning** og åpne `translations/OpenDevelop.transproj` i den. Du trenger ikke å bygge OpenDevelop.
3. En fane lister opp språkene og filene og hvor langt hvert av dem er kommet. Hvis den ikke åpnes av seg selv, høyreklikker du på prosjektet i panelet **Prosjekter** og velger **Oversett**.
4. Velg **Åpne** ved siden av språket ditt.
5. Kontroller navnet ditt over listen, i boksen med bildet av en person. Det kommer fra GitHub-kontoen din når du er logget på, eller ellers fra Git-innstillingene dine, og du kan skrive et annet. Det skrives inn i oversettelsesfilene sammen med det du oversetter eller gjennomgår, så alle kan lese det.
6. Merk en tekst og les originalen og oversettelsen i de to store boksene under listen. Rett oversettelsen hvis den er gal. Trykk deretter på Ctrl+Enter, eller velg **Gjennomgått, neste**: Det merker teksten som gjennomgått og går til den neste. For å la en tekst ligge til noen andre trykker du på Ctrl+Shift+Enter eller velger **Hopp over**.
7. Lagre med **Fil > Lagre alle**. Det skriver oversettelsesfilen for språket ditt, for eksempel `translations/xliff/fr.xlf`.
8. Commit denne filen med Git, og `translations/OpenDevelop.tbx` hvis du endret termer, og åpne en pull request.

Filene OpenDevelop leser, lages fra oversettelsesfilene når det bygges, så det er ingenting annet å endre. De engelske tekstene står i `StringResources.resx` og i `string-resources.json`-filene til tilleggene.

Du trenger ikke å fullføre et språk. En pull request med noen få gjennomgåtte tekster hjelper også. Når du åpner prosjektet igjen, viser oversetteren språket, filtrene og teksten der du stoppet.

### Hvis du ikke bruker Git {#if-you-do-not-use-git}

*Ikke prøvd ennå: å åpne prosjektet fra en utpakket ZIP-fil i IDE-en. Å bygge det på den måten virket.*

Git og en pull request er måten vi anbefaler: Vi ser nøyaktig hva du har endret, og navnet ditt står i historikken. Hvis du ikke bruker Git, kan du sende filen i stedet:

1. I stedet for trinn 1 laster du ned [kildekoden som en ZIP-fil](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) og pakker den ut.
2. Gjør trinn 2 til 7.
3. Legg oversettelsesfilen for språket ditt i en ZIP-fil. GitHub godtar ikke `.xlf`-filer slik de er.
4. Legg ved ZIP-filen i en kommentar i [saken for språket ditt](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22), og si hvilken dag du lastet ned kildekoden. Vi legger inn endringene dine for deg.

Send filen snart etter at du har lastet ned kildekoden. Jo lenger du venter, desto flere tekster har endret seg i mellomtiden.

## Finne hva du skal arbeide med {#find-what-to-work-on}

- **Start her** viser bare tekstene brukerne ser mest, for eksempel hovedmenyen og startsiden. Det er en god første runde.
- **Skjul gjennomgåtte** utelater det som er ferdig. Det virker sammen med de andre filtrene.
- Den første boksen viser bare noen av tekstene, for eksempel de uten oversettelse eller med et problem.
- **Ikke gjennomgått** i den første boksen viser oversettelsene ingen har kontrollert ennå.
- Den andre boksen viser bare tekstene i én fil.
- **Referansespråk** viser et annet språk ved siden av originalen.

## Se om en oversettelse passer {#see-whether-a-translation-fits}

En kort tekst kan ofte oversettes på flere måter. Under listen ser du det som hjelper deg å bestemme:

- **Hvor den vises** navngir stedene for teksten i programmet, opptil tre.
- En tekst i en meny vises i menyen sin, med oversettelsene av elementene rundt. En tilgangstast menyen har mer enn én gang, er merket. Klikk på et element for å gå til teksten.
- Et diagram viser beslektede tekster: de med samme eller en lignende original, med samme term eller fra samme område. Pek på et kort for å se hvordan det er beslektet, og klikk på det for å gå dit. Pilen på verktøylinjen går tilbake. Knappen **Vis som diagram** bytter mellom diagrammet og en liste.

En del som ikke har noe å vise for en tekst, er skjult. Knappen **Detaljer om den valgte oppføringen** på verktøylinjen skjuler alt og viser det igjen.

Noen tekster har en tilgangstast, for eksempel `&Open`, eller en plassholder, for eksempel `{0}`. La musen hvile på boksen for originalen eller oversettelsen for å lese hva du skal gjøre med den.

## Se hvem som oversatte en tekst, og hvem som kontrollerte den {#see-who-translated-a-text-and-who-checked-it}

Kolonnen **Tilstand** viser hvor langt hver tekst er kommet, og dermed hva som gjenstår:

| Tilstand | Hva du skal gjøre |
|---|---|
| **Ikke oversatt** | Skriv oversettelsen. |
| **Må kontrolleres** | Sammenlign oversettelsen med originalen og rett den, for eksempel fordi den opprinnelige teksten er endret. |
| **Til gjennomgang** | Les oversettelsen, og rett den om nødvendig. |
| **Delvis gjennomgått** | Det samme. Teksten kom med en pull request der en person bare kontrollerte en del. |
| **Gjennomgått** | Ingenting. Hvis du endrer oversettelsen, må den gjennomgås på nytt. |

Etter hver av de fire første trykker du på Ctrl+Enter. Klikk på overskriften **Tilstand** for å sortere listen, med tekstene som trenger arbeid først.

La musen hvile på en tilstand for å se disse trinnene som et lite diagram. Det markerer det nåværende trinnet og navngir hvem som oversatte og hvem som gjennomgikk teksten, så langt det er kjent, og hva som skal gjøres videre.

**Vis alle kolonner** på verktøylinjen viser hva oversettelsesfilen registrerer, i egne kolonner. To av dem forteller hvor mye du kan stole på en oversettelse:

| Kolonne | Hva den sier |
|---|---|
| **Opphav** | Hvem som laget oversettelsen: navnet på en person eller navnet på et AI-verktøy. **Ukjent** betyr at ingenting viser hvem som laget den. Et AI-verktøy med ukjent modell navngis som det. |
| **Gjennomgang** | Om en person har kontrollert den: **Ikke gjennomgått**, **Delvis gjennomgått** eller **Gjennomgått**, med navnet på den som gjennomgikk den. |

En oversettelse laget av AI er alltid navngitt som det. Den forblir vanligvis **Til gjennomgang** til en person har lest den og merket den.

Unntaket: Noen tekster er **Gjennomgått** uten navnet på en som har gjennomgått dem. De er de samme som Microsofts oversettelse av samme alternativ, kommando eller egenskap, og merknaden til den merkede teksten har lenken til den.

Når den opprinnelige teksten endres, må oversettelsen kontrolleres på nytt.

## Arbeide med oversettelsesfilene {#work-with-the-translation-files}

Oversettere arbeider med én fil for hvert språk, for eksempel `xliff/fr.xlf` i mappen til prosjektet. Den har tekstene fra alle filene i programmet, og også det de filene ikke kan inneholde: opphavet, gjennomgangen og merknader. Programmet leser den ikke. Det leser sine egne `.resx`- og `string-resources.json`-filer, som skrives fra oversettelsesfilen.

I OpenDevelops eget prosjekt skriver byggingen dem, og bare oversettelsesfilene ligger i repositoriet. Hvis du legger til en engelsk tekst i OpenDevelop, høyreklikker du på prosjektet i panelet **Prosjekter**, velger **Oppdater oversettelsesfiler** og committer de endrede `.xlf`-filene sammen med den.

Oversettelsesfilene er XLIFF 2.1, et standardformat, så et oversettelsesverktøy som leser XLIFF 2.1, kan redigere dem også. Opphavet til en tekst endret på den måten er **Ukjent**, og den regnes som **Ikke gjennomgått** til noen merker den i oversetteren.

## Bruke de samme termene {#use-the-same-terms}

Termene står til høyre. Hver har en foretrukket oversettelse, og kan ha andre som er tillatt, former av ordet og oversettelser som ikke må brukes.

- Merk en tekst for å se termene i den.
- Merk en term og velg filterknappen for å se alle tekster som bruker den. Listen sier også hvor mange av dem som ikke følger termen.
- Endre den foretrukne oversettelsen av en term, så lister oversetteren opp tekstene som har den gamle, med den nye teksten ved siden av. Fjern merket i boksen for dem du vil la være, og velg **Erstatt valgte**.
- For et språk med endelser, som russisk eller finsk, skriver du inn den delen av ordet som aldri endres, som en ordform.

Termene ligger i en TBX-fil, et standardformat som andre oversettelsesverktøy også leser. Importknappen tar over termene fra en annen TBX-fil som tekstene dine bruker.

## Lage et prosjekt for din egen app {#make-a-project-for-your-own-app}

Velg **Fil > Ny > Løsning** og velg **Translation Project**. `.transproj`-filen navngir filene som skal oversettes:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Den navngir filene med de opprinnelige tekstene. Oversettelsene, for eksempel `Text.fr.resx` for `Text.resx`, finnes etter navnet, og en fil som mangler, lages med den første oversettelsen. `<Languages>` lister opp språkene, for eksempel `de;fr`. Når den er tom, har prosjektet språkene filene har.

`<XliffFolder>` navngir mappen for oversettelsesfilene. Et nytt prosjekt har den. Legg til denne linjen i en `<PropertyGroup>` i et eldre:

```xml
<XliffFolder>xliff</XliffFolder>
```

Uten den har prosjektet ingen oversettelsesfiler, og oversetteren viser ikke hvem som oversatte og hvem som kontrollerte en tekst.

### Holde begge slags filer like {#keep-both-kinds-of-files-the-same}

I et prosjekt fra malen legger du oversettelsesfilene og filene til programmet i repositoriet. Lagring av et språk i oversetteren skriver begge. For å gjøre det for hånd høyreklikker du på prosjektet i panelet **Prosjekter**:

- **Oppdater oversettelsesfiler** tar over tekster som er lagt til, endret eller fjernet i filene til programmet, for eksempel etter at du har hentet nye commits.
- **Skriv programfiler** skriver filene til programmet fra oversettelsesfilene, for eksempel etter at du har redigert en `.xlf`-fil med et annet verktøy.

Hvis en oversettelse ble endret begge steder, beholdes teksten i programmets fil, og den må kontrolleres på nytt. Den andre står i merknaden til teksten.

### Beholde bare oversettelsesfilene {#keep-only-the-translation-files}

Med pakken [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) lager byggingen `.resx`-filene for de andre språkene, som i OpenDevelops eget prosjekt. Da ligger bare `.xlf`-filene i repositoriet. Pakken er en forhåndsversjon. Malen **Translation Project** bruker den ikke, så endre prosjektet for hånd:

1. Hvis programmet ditt allerede har oversettelser, velger du **Oppdater oversettelsesfiler** først, slik at `.xlf`-filene har alle sammen. Commit `.xlf`-filene, og slett deretter de gamle filene for de andre språkene, for eksempel `Texts.fr.resx`. Hvis de blir liggende, stopper byggingen av programmet med feilen MSB3577, fordi hvert språk finnes to ganger.
2. Navngi SDK-en og versjonen på den første linjen i `.transproj`-filen, og list opp språkene. Dette eksemplet ligger i en mappe `translations` ved siden av mappen `App` til programmet:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` er en mappe som har alle filene med originaltekster under seg.
3. Legg til dette målet i prosjektfilen til programmet. Mappen i `Link` er den som har den opprinnelige `.resx`-filen:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Bygg programmet, og kontroller at det viser oversettelsene. Byggingen skriver filene for de andre språkene under `obj/culture` i mappen til oversettelsesprosjektet.

OpenDevelop har SDK-en i seg. `dotnet build` henter den fra nuget.org og krever .NET 10 eller nyere.

### Bruke termene fra et annet prosjekt {#use-the-terms-of-another-project}

En utvidelse bør bruke de samme ordene som programmet den utvider. Med SDK-en kan oversettelsesprosjektet for den referere til programmets:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Termene i det andre prosjektet teller her også. De kan bare endres der.
- En term hører til bare ett prosjekt. Hvis et ord står i begge listene, stopper byggingen med feilen LXTR005, som navngir det. Fjern det fra din egen liste.
- Uten `<Languages>` har prosjektet språkene til det andre.
- Tekstene i det andre prosjektet blir der. De verken bygges eller telles her.

Dette krever versjon 0.1.0-preview.12.1 av SDK-en eller en senere.
