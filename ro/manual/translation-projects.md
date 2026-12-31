# Traduceți multe fișiere împreună

Un proiect de traducere pune toate fișierele cu texte într-o singură zonă de lucru. Vedeți fiecare text dintr-o limbă într-o singură listă, cu fișierul în care se află, iar aceiași termeni sunt folosiți peste tot. OpenDevelop însuși este tradus cu unul. Pentru a edita un singur fișier, consultați [Traducerea fișierelor .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Traduceți un program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Traduceți OpenDevelop {#translate-opendevelop}

1. Obțineți codul sursă: clonați `https://github.com/lextudio/OpenDevelop`.
2. Alegeți **Fișier > Deschide > Proiect/soluție** și deschideți `translations/OpenDevelop.transproj` din el. Nu trebuie să compilați OpenDevelop.
3. O filă listează limbile și fișierele și cât de avansată este fiecare. Dacă nu se deschide singură, faceți clic dreapta pe proiect în panoul **Proiecte** și alegeți **Tradu**.
4. Alegeți **Deschide** lângă limba dumneavoastră.
5. Verificați numele de deasupra listei, în caseta cu imaginea unei persoane. Provine din contul GitHub când sunteți conectat sau, altfel, din setările Git, și puteți tasta altul. Este scris în fișierele de traducere împreună cu ce traduceți sau revizuiți, așa că oricine îl poate citi.
6. Selectați un text și citiți originalul și traducerea în cele două casete mari de sub listă. Corectați traducerea dacă este greșită. Apoi apăsați Ctrl+Enter sau alegeți **Revizuit, următorul**: aceasta marchează textul ca revizuit și merge la următorul. Pentru a lăsa un text altcuiva, apăsați Ctrl+Shift+Enter sau alegeți **Omite**.
7. Salvați cu **Fișier > Salvează tot**. Aceasta scrie fișierul de traducere al limbii dumneavoastră, cum ar fi `translations/xliff/fr.xlf`.
8. Faceți commit la acest fișier cu Git, și la `translations/OpenDevelop.tbx` dacă ați modificat termeni, și deschideți un pull request.

Fișierele pe care le citește OpenDevelop sunt create din fișierele de traducere la compilare, așa că nu trebuie schimbat nimic altceva. Textele în engleză sunt în `StringResources.resx` și în fișierele `string-resources.json` ale suplimentelor.

Nu trebuie să terminați o limbă. Ajută și un pull request cu câteva texte revizuite. Când deschideți din nou proiectul, Traducătorul arată limba, filtrele și textul unde v-ați oprit.

### Dacă nu folosiți Git {#if-you-do-not-use-git}

*Neîncercat încă: deschiderea în IDE a proiectului dintr-un fișier ZIP extras. Compilarea lui în acest mod a funcționat.*

Git și un pull request sunt calea pe care o recomandăm: vedem exact ce ați schimbat, iar numele dumneavoastră este în istoric. Dacă nu folosiți Git, puteți trimite în schimb fișierul:

1. În locul pasului 1, descărcați [codul sursă ca fișier ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) și extrageți-l.
2. Faceți pașii 2 până la 7.
3. Puneți fișierul de traducere al limbii dumneavoastră într-un fișier ZIP. GitHub nu acceptă fișierele `.xlf` așa cum sunt.
4. Atașați fișierul ZIP la un comentariu în [problema (issue) limbii dumneavoastră](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) și spuneți în ce zi ați descărcat codul sursă. Noi adăugăm modificările pentru dumneavoastră.

Trimiteți fișierul curând după ce ați descărcat codul sursă. Cu cât așteptați mai mult, cu atât mai multe texte s-au schimbat între timp.

## Găsiți la ce să lucrați {#find-what-to-work-on}

- **Începeți aici** arată numai textele pe care utilizatorii le văd cel mai mult, cum ar fi meniul principal și Pagina de start. Este o primă rundă bună.
- **Ascunde intrările revizuite** lasă deoparte ce este gata. Funcționează împreună cu celelalte filtre.
- Prima casetă arată numai unele texte, cum ar fi cele fără traducere sau cu o problemă.
- **Nerevizuit** în prima casetă arată traducerile pe care nimeni nu le-a verificat încă.
- A doua casetă arată numai textele unui singur fișier.
- **Limbă de referință** arată altă limbă lângă original.

## Vedeți dacă o traducere se potrivește {#see-whether-a-translation-fits}

Un text scurt poate fi adesea tradus în mai multe feluri. Sub listă vedeți ce ajută la decizie:

- **Unde apare** numește locurile textului în program, până la trei.
- Un text de meniu este arătat în meniul lui, cu traducerile elementelor din jur. O tastă de acces pe care meniul o are de mai multe ori este marcată. Faceți clic pe un element pentru a merge la textul lui.
- O diagramă arată texte înrudite: cele cu același original sau unul similar, cu același termen sau din aceeași zonă. Indicați un card pentru a vedea cum se leagă și faceți clic pe el pentru a merge acolo. Săgeata din bara de instrumente merge înapoi. Butonul **Afișează ca diagramă** comută între diagramă și o listă.

O parte care nu are nimic de arătat pentru un text este ascunsă. Butonul **Detaliile intrării selectate** din bara de instrumente ascunde totul și îl afișează din nou.

Unele texte au o tastă de acces, cum ar fi `&Open`, sau un substituent, cum ar fi `{0}`. Țineți mouse-ul pe caseta originalului sau a traducerii pentru a citi ce să faceți cu ele.

## Vedeți cine a tradus un text și cine l-a verificat {#see-who-translated-a-text-and-who-checked-it}

Coloana **Stare** arată cât de departe a ajuns fiecare text și, deci, ce este de făcut:

| Stare | Ce faceți |
|---|---|
| **Netradus** | Scrieți traducerea. |
| **De verificat** | Comparați traducerea cu originalul și corectați-o, de exemplu pentru că textul original s-a schimbat. |
| **De revizuit** | Citiți traducerea și corectați-o dacă este necesar. |
| **Revizuit parțial** | La fel. Textul a venit cu un pull request din care o persoană a verificat numai o parte. |
| **Revizuit** | Nimic. Dacă schimbați traducerea, trebuie revizuită din nou. |

După fiecare dintre primele patru, apăsați Ctrl+Enter. Faceți clic pe antetul **Stare** pentru a sorta lista, cu textele care cer muncă mai întâi.

Țineți mouse-ul pe o stare pentru a vedea acești pași ca o diagramă mică. Ea marchează pasul curent și numește cine a tradus și cine a revizuit textul, atât cât se știe, și ce urmează de făcut.

**Afișează toate coloanele** din bara de instrumente arată ce înregistrează fișierul de traducere, în coloane separate. Două dintre ele vă spun cât de mult puteți avea încredere într-o traducere:

| Coloană | Ce spune |
|---|---|
| **Proveniență** | Cine a făcut traducerea: numele unei persoane sau al unui instrument AI. **Necunoscută** înseamnă că nimic nu arată cine a făcut-o. Un instrument AI al cărui model nu este cunoscut este numit ca atare. |
| **Revizuire** | Dacă a verificat-o o persoană: **Nerevizuit**, **Revizuit parțial** sau **Revizuit**, cu numele recenzentului. |

O traducere făcută cu AI este întotdeauna numită ca atare. În mod normal rămâne **De revizuit** până când o persoană o citește și o marchează.

Excepția: unele texte sunt **Revizuit** fără numele unui recenzent. Sunt aceleași ca traducerea Microsoft a aceleiași opțiuni, comenzi sau proprietăți, iar nota textului selectat are linkul către ea.

Când textul original se schimbă, traducerea lui trebuie verificată din nou.

## Lucrați cu fișierele de traducere {#work-with-the-translation-files}

Traducătorii lucrează într-un singur fișier pentru fiecare limbă, cum ar fi `xliff/fr.xlf` în folderul proiectului. El are textele tuturor fișierelor programului și ceea ce acele fișiere nu pot conține: proveniența, revizuirea și notele. Programul nu îl citește. El citește propriile fișiere `.resx` și `string-resources.json`, scrise din fișierul de traducere.

În proiectul propriu al OpenDevelop, compilarea le scrie, iar în depozit sunt numai fișierele de traducere. Dacă adăugați un text în engleză la OpenDevelop, faceți clic dreapta pe proiect în panoul **Proiecte**, alegeți **Actualizează fișierele de traducere** și faceți commit fișierelor `.xlf` modificate împreună cu el.

Fișierele de traducere sunt XLIFF 2.1, un format standard, așa că și un instrument de traducere care citește XLIFF 2.1 le poate edita. Proveniența unui text modificat astfel este **Necunoscută** și este considerat **Nerevizuit** până când cineva îl marchează în Traducător.

## Folosiți aceiași termeni {#use-the-same-terms}

Termenii sunt în dreapta. Fiecare are o traducere preferată și poate avea altele permise, forme ale cuvântului și traduceri care nu trebuie folosite.

- Selectați un text pentru a vedea termenii din el.
- Selectați un termen și alegeți butonul de filtru pentru a vedea toate textele care îl folosesc. Lista spune și câte dintre ele nu respectă termenul.
- Schimbați traducerea preferată a unui termen, iar Traducătorul listează textele care o au pe cea veche, cu textul nou alături. Debifați caseta celor pe care să le lase neschimbate și alegeți **Înlocuiește selecția**.
- Pentru o limbă cu terminații, cum ar fi rusa sau finlandeza, introduceți ca formă a cuvântului partea cuvântului care nu se schimbă niciodată.

Termenii sunt într-un fișier TBX, un format standard pe care îl citesc și alte instrumente de traducere. Butonul de import preia termenii dintr-un alt fișier TBX pe care textele dumneavoastră îi folosesc.

## Creați un proiect pentru propria aplicație {#make-a-project-for-your-own-app}

Alegeți **Fișier > Nou > Soluție** și selectați **Translation Project**. Fișierul `.transproj` numește fișierele de tradus:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

El numește fișierele cu textele originale. Traducerile, cum ar fi `Text.fr.resx` pentru `Text.resx`, sunt găsite după nume, iar un fișier care lipsește este creat cu prima traducere. `<Languages>` listează limbile, cum ar fi `de;fr`. Când este gol, proiectul are limbile pe care le au fișierele lui.

`<XliffFolder>` numește folderul fișierelor de traducere. Un proiect nou îl are. Adăugați această linie într-un `<PropertyGroup>` al unuia mai vechi:

```xml
<XliffFolder>xliff</XliffFolder>
```

Fără ea, proiectul nu are fișiere de traducere, iar Traducătorul nu arată cine a tradus și cine a verificat un text.

### Păstrați ambele tipuri de fișiere la fel {#keep-both-kinds-of-files-the-same}

Într-un proiect din șablon, puneți în depozit fișierele de traducere și fișierele programului. Salvarea unei limbi în Traducător le scrie pe amândouă. Pentru a o face manual, faceți clic dreapta pe proiect în panoul **Proiecte**:

- **Actualizează fișierele de traducere** preia textele adăugate, modificate sau eliminate din fișierele programului, de exemplu după ce ați preluat commit-uri noi.
- **Scrie fișierele programului** scrie fișierele programului din fișierele de traducere, de exemplu după ce ați editat un fișier `.xlf` cu alt instrument.

Dacă o traducere a fost schimbată în ambele locuri, textul fișierului programului este păstrat și trebuie verificat din nou. Celălalt este în nota textului.

### Păstrați numai fișierele de traducere {#keep-only-the-translation-files}

Cu pachetul [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk), compilarea creează fișierele `.resx` ale celorlalte limbi, ca în proiectul propriu al OpenDevelop. Atunci în depozit sunt numai fișierele `.xlf`. Pachetul este o versiune preliminară. Șablonul **Translation Project** nu îl folosește, așa că modificați proiectul manual:

1. Dacă programul are deja traduceri, alegeți mai întâi **Actualizează fișierele de traducere**, astfel încât fișierele `.xlf` să le aibă pe toate. Faceți commit fișierelor `.xlf`, apoi ștergeți fișierele vechi ale celorlalte limbi, cum ar fi `Texts.fr.resx`. Dacă rămân, compilarea programului se oprește cu eroarea MSB3577, deoarece fiecare limbă există de două ori.
2. Numiți SDK-ul și versiunea lui în prima linie a fișierului `.transproj` și listați limbile. Acest exemplu este într-un folder `translations` lângă folderul `App` al programului:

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

   `<TranslationRoot>` este un folder care are sub el toate fișierele cu textele originale.
3. Adăugați această țintă în fișierul de proiect al programului. Folderul din `Link` este cel care are fișierul `.resx` original:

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

4. Compilați programul și verificați că arată traducerile. Compilarea scrie fișierele celorlalte limbi sub `obj/culture` în folderul proiectului de traducere.

OpenDevelop are SDK-ul în el. `dotnet build` îl ia de pe nuget.org și are nevoie de .NET 10 sau mai nou.

### Folosiți termenii altui proiect {#use-the-terms-of-another-project}

O extensie trebuie să folosească aceleași cuvinte ca programul pe care îl extinde. Cu SDK-ul, proiectul ei de traducere poate face referire la cel al programului:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Termenii celuilalt proiect contează și aici. Ei pot fi modificați numai acolo.
- Un termen aparține unui singur proiect. Dacă un cuvânt este în ambele liste, compilarea se oprește cu eroarea LXTR005, care îl numește. Eliminați-l din propria listă.
- Fără `<Languages>`, proiectul are limbile celuilalt.
- Textele celuilalt proiect rămân acolo. Aici nu sunt nici compilate, nici numărate.

Este nevoie de versiunea 0.1.0-preview.12.1 a SDK-ului sau de una ulterioară.
