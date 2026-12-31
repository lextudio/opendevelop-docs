# OpenAvalon

[OpenAvalon](/ro/openavalon/) este o distribuție open source a WPF și Windows Forms, întreținută de LeXtudio. Aduce un model de programare cunoscut pe ținte desktop, mobil și browser. OpenDevelop folosește OpenAvalon, iar alte aplicații îl pot folosi fără OpenDevelop. Pachetele sunt versiuni preliminare, iar compatibilitatea depinde de aplicație și platformă.

OpenAvalon reunește codul a trei proiecte open source de Wiesław Šoltés, LibreWPF, LibreWinForms și ProGPU, și adaugă propria noastră muncă de proiectare și patch-uri. Suntem recunoscători pentru aceste proiecte: preluăm munca lor nouă și le oferim înapoi modificările noastre. Pachetele se numesc `OpenAvalon.*` și se potrivesc între ele, așa că programul dumneavoastră se referă numai la ele.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Rulați un program WPF sau Windows Forms pe orice sistem](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Cum este desenat textul {#how-text-is-drawn}

Aranjarea și pozițiile glifelor provin din motorul grafic propriu al OpenAvalon, așa că liniile se rup în aceleași locuri în fiecare mod. Diferă numai pixelii glifelor. Pot proveni din rasterizatorul sistemului și atunci arată ca textul altor programe de acolo, sau din cel propriu al OpenAvalon (ProGPU) și atunci arată la fel pe orice sistem.

Pe Windows, este vorba despre ferestrele desenate de motorul de redare propriu al OpenAvalon, un mod care se activează opțional. Ferestrele WPF obișnuite folosesc acolo motorul de redare propriu al WPF.

| Sistem | Mod | Bun pentru | Limite | Cum îl obțineți |
|---|---|---|---|---|
| Windows | **ClearType**, prin DirectWrite: roșul, verdele și albastrul sunt acoperite separat | Cel mai clar text pe ecranele LCD obișnuite la 100 % și ceea ce arată de obicei programele WPF | Are nevoie de o fereastră opacă. Marginile colorate apar când textul este mărit, și în capturile de ecran | Implicit dacă ClearType este activat în Windows; `UseClearType` = `true` |
| Windows | **Tonuri de gri**, prin DirectWrite: o singură acoperire pentru fiecare pixel | Fără margini colorate. Corect și pe ferestre transparente și în straturi din cache. Aspectul WinUI | Puțin mai moale decât ClearType la 100 % | Implicit dacă ClearType este dezactivat în Windows; `UseClearType` = `false` |
| macOS | **Core Text**, cu netezirea fonturilor: o singură acoperire pentru fiecare pixel | Aproape de programele Mac native, cu trăsături ceva mai groase. Fără margini colorate. Gestionează fonturi variabile | Arată diferit față de același program pe alte sisteme | `UseNativeGlyphRasterization` = `true` |
| Linux, pe 64 de biți | **FreeType**, fără hinting, cu trăsături ușor îngroșate | Aproape de alte programe Linux | Are nevoie de `libfreetype.so.6`. Fonturile variabile sunt desenate de OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Toate | **Propriu OpenAvalon** | Același aspect pe orice sistem | Arată diferit față de celelalte programe ale sistemului | Implicit pe macOS și Linux; pe Windows `UseNativeGlyphRasterization` = `false`. Singurul mod deocamdată pe iPad, Android și în browser |

Pe care să îl alegeți:

- **Nu setați nimic pe Windows** pentru un program desktop obișnuit. **Alegeți tonuri de gri** acolo pentru ferestre transparente sau când faceți imagini ale programului.
- **Activați rasterizatorul sistemului** pentru macOS și Linux când programul trebuie să arate ca celelalte de acolo. OpenDevelop face așa pe ambele; pe macOS, **Desenează textul în stilul macOS** din opțiunile lui îl dezactivează.
- **Alegeți cel propriu OpenAvalon** când trebuie să arate la fel peste tot.

### Setați modul {#set-the-text-mode}

În fișierul de proiect:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Sau în cod, cu clasa `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` se setează în aceleași două moduri. O modificare apare când fereastra este desenată data următoare.

### Când preia alt mod {#when-another-mode-takes-over}

- Unde ClearType nu poate funcționa, textul este desenat în tonuri de gri. `UseClearType` nu schimbă nimic în afara Windows, iar textul care cere acolo ClearType este desenat de OpenAvalon însuși.
- OpenAvalon desenează glifele pe care rasterizatorul sistemului nu le desenează: textul rotit pe Windows, iar pe macOS și Linux glifele color și dimensiunile sub 6 sau peste 48 de pixeli fizici.
- `TextOptions.TextRenderingMode` pe un element are prioritate față de setări.
- Variabila de mediu `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` dezactivează rasterizatorul sistemului pe orice sistem. Folosiți-o pentru comparație.

Pe Windows, dezvoltatorii au comparat modurile cu DirectWrite, cu fontul Inter de la 12 la 24 de pixeli, pe o scară de la 0 la 255: ClearType diferă cu cel mult 4, tonurile de gri cu cel mult 2, iar desenarea proprie OpenAvalon cu 13 până la 36 în medie.

Această secțiune descrie OpenAvalon 12.0.0-preview.242. Am compilat un program cu ambele setări pe macOS, dar nu am comparat modurile pe fiecare sistem. Disponibilitatea fonturilor și metodele de introducere variază de la platformă la platformă. Consultați [Fonturi, culori și teme](/ro/manual/appearance#editor-font) pentru setările de text ale OpenDevelop.

## WPF și Windows Forms într-un singur program {#wpf-and-windows-forms-in-one-program}

Un program poate folosi ambele framework-uri, iar depozitul are un exemplu pentru aceasta (`WpfWinFormsHello`). Ele partajează o parte din stiva de dedesubt, dar nu încă totul:

| Strat | Stare |
|---|---|
| Text și redare | Partajate: ambele framework-uri desenează prin `OpenAvalon.Rendering` și `OpenAvalon.Text` (fonturi, shaping, rasterizarea glifelor, text îmbogățit) |
| Metoda de introducere și dialogurile de fișiere | Partajate: o singură copie a codului servește WPF și Windows Forms |
| WebView2 | Partajat: controalele WPF și Windows Forms stau pe același nucleu WebView2 |
| Accesibilitate pe macOS | Partajată: o singură punte către API-urile native de accesibilitate le servește pe ambele |
| Ansambluri runtime | Partajate: o singură copie a `System.Private.Windows.Core` și Accessibility |
| Clipboard și tragere și plasare cu alte programe | Partajate din 12.0.0-preview.225. Pe Windows, WPF își păstrează propriul cod de clipboard |
| Ferestre și pop-up-uri, monitoare, dialoguri de mesaje, culori și fonturi | Nu sunt încă partajate: fiecare framework le are pe ale sale |
| `WindowsFormsHost` (Windows Forms în WPF) | Funcționează pe macOS și Linux (arm64, Wayland și X11). Pe Windows, formularul găzduit apare în fereastra WPF; introducerea, focalizarea și redimensionarea în interiorul lui nu au fost verificate |

Am citit acestea din matricea de suport a depozitului și nu am rulat exemplele pentru această pagină. „Textul îmbogățit este partajat” este proiectarea stivei de text; nu am verificat-o separat.

## Folosit zilnic de un program mare {#used-every-day-by-a-large-program}

OpenDevelop este un program WPF mare: un IDE cu andocare, un editor de cod, designere, un terminal, un depanator și multe ferestre de instrumente. Rulează pe OpenAvalon pe Windows, macOS și Linux, iar propriile lui teste pornesc IDE-ul real și îl controlează: rulează pe Windows și Linux în integrarea continuă, iar pe macOS pe Mac-ul dezvoltatorului. O problemă de aranjare, introducere, text, ferestre pop-up sau ferestre apare deci mai întâi în OpenDevelop și este reparată în OpenAvalon. Este o utilizare mai intensă decât cea pe care o primesc exemplele proprii ale unui framework. Nu înlocuiește testarea propriului program pe fiecare țintă.

## Ce oferă OpenAvalon {#what-openavalon-provides}

Pe lângă rularea programelor WPF și Windows Forms pe desktop, OpenAvalon oferă:

| Funcție | Ce vă oferă | Stare |
|---|---|---|
| Generator de cod sursă XAML | Compilează XAML în cod, cu căi de legare tipizate acolo unde se furnizează un tip de date | Rulat pe Windows, macOS, Linux, iOS și Android |
| C#, Visual Basic și F# deopotrivă | SDK-ul le dă tuturor trei codul de pornire. Generatorul de cod sursă XAML acceptă Visual Basic cu același generator, care scrie Visual Basic, iar F# cu un instrument MSBuild. Calea F# nu are expresii C# și nici hot reload | Exemplele pentru F# și pentru Visual Basic cu generatorul și cu XAML compilat (BAML) își deschid fereastra pe macOS, Windows și Linux (x64 și ARM64). Că desenează corect s-a verificat numai pe macOS |
| NativeAOT | XAML compilat cu publicare nativă pentru căile de aplicație acceptate | Un prototip pe macOS cu Apple silicon; pe iOS, o aplicație a fost compilată în avans și rulată în simulator și pe un iPad; în rest, planificat. Nu fiecare funcție WPF funcționează cu trimming sau AOT |
| Mobil | Capete iOS și Android care rulează o aplicație partajată | Rulările au fost în simulatorul iOS și în emulatorul Android, așa că telefoanele sunt o previzualizare. Ritmul cadrelor pe un dispozitiv Android și o compilare semnată pentru magazin nu au fost încercate |
| Browser | Un cap de browser: aceeași vizualizare WPF pe un canvas WebGPU în WebAssembly, pe .NET 11, cu Mono AOT pentru publicare. Introducerea, clipboardul, atingerea, cursorul mouse-ului și metodele de introducere (prin TextCore) sunt transmise din pagină | O previzualizare. Capul nu are accesibilitate, web view, imprimare, dialoguri de fișiere sau Windows Forms. Încercat în Chromium și Safari pe macOS și în Safari pe un iPhone (primul cadru după aproximativ 12 secunde cu Mono AOT și Brotli). Necesită workload-ul `wasm-tools` și un browser cu WebGPU și WebAssembly exnref (Chrome 137 sau mai nou). Neîncercate: Firefox, un telefon Android real și un desktop Linux cu GPU. Un browser nu are fonturi de sistem, așa că o aplicație pentru chineză, japoneză sau coreeană își servește propriul font |
| Conținut web | Controlul `WebBrowser`, cu web view-ul sistemului | Funcționează pe macOS, iOS și Android; nu pe Linux. Nu are `Document`, iar pagina lui stă deasupra a tot ce desenează WPF în fereastră |
| WebView2 | API-ul WebView2 în spațiile de nume Microsoft, ca `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) peste web view-ul sistemului. Este un subset al API-ului Microsoft (37 din 127 de tipuri ale nucleului), așa că codul se compilează neschimbat numai când folosește acel subset. `WebBrowser` pentru WPF și Windows Forms rulează pe el | Din preview.199: macOS, simulatorul iOS, emulatorul Android și Windows (x64 și ARM64), cu cookie-uri, obiecte gazdă, permisiuni, descărcări și ferestre noi. Pe Windows, exemplul WPF a trecut 40 din 42 de verificări; cele două eșuate privesc descărcările, care sunt incluse, dar nu verificate complet. Controlul Windows Forms nu a fost încercat pe Windows. Nu există backend pentru Linux sau browser |
| Clipboard și tragere și plasare | Text, HTML, RTF, imagini, fișiere și formate proprii, schimbate cu alte programe, pentru WPF și Windows Forms | Din 12.0.0-preview.225, pe Windows, macOS și Linux. Tragerile către și din alte programe nu funcționează pe telefoane și în browser. [Notele OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) listează limitele. Încercat pe Windows, cu un program WPF și unul Windows Forms: lipirea unei imagini din Instrumentul de decupare și plasarea unui fișier din Explorer. Celelalte formate, tragerea în afara unui program, macOS și Linux nu au fost încercate |
| Imprimare în WPF | CUPS pe macOS și Linux, ecranul de imprimare al sistemului pe iOS și Android | Rulat pe aceste sisteme. Windows Forms imprimă numai pe Windows |
| Accesibilitate | Punți de platformă de la automation peers WPF la API-urile native de accesibilitate | Parțială pe Windows, macOS, iOS și Android și absentă pe Linux și în browser. Niciun cititor de ecran nu a calificat-o încă. Testați cu tehnologia de asistare pe care o susțineți |
| `WindowsFormsHost` | Găzduirea Windows Forms în WPF | Funcționează pe macOS și Linux (arm64). Pe Windows, formularul găzduit apare; introducerea, focalizarea și redimensionarea nu au fost verificate |

Pentru exemplele actuale și configurațiile lor testate, consultați [depozitul OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Obțineți pachetele {#get-the-packages}

[Folosiți pachetele OpenAvalon](use-openavalon.md) explică sursa de pachete, versiunea SDK și generatorul de cod sursă XAML.

## Raportați o problemă {#report-a-problem}

Deschideți o problemă (issue) în [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Includeți versiunea pachetului, sistemul de operare și arhitectura și un mic program care reproduce problema.
