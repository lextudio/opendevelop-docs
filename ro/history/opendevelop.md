# OpenDevelop, din 2026

## Repornirea {#the-restart}

LeXtudio a creat un fork al SharpDevelop la 3 iulie 2026. Primul commit, făcut de Lex Li în aceeași zi, a mutat primele proiecte la .NET 11 și a început să elimine Windows Forms. Fork-ul păstrează întregul istoric git, așa că munca echipei SharpDevelop se vede încă în el.

Și numerele de versiune continuă: prima lansare a OpenDevelop a fost 5.2, după SharpDevelop 5.1.

OpenDevelop continuă SharpDevelop, nu MonoDevelop. Linia MonoDevelop merge separat mai departe, în dotdevelop; consultați [MonoDevelop, o linie separată](sharpdevelop.md#monodevelop-a-separate-line).

Dificultățile de a menține în viață acea linie au început înainte de repornirea din 2026. Microsoft a încheiat dezvoltarea depozitului său public MonoDevelop în ianuarie 2020, iar comunitatea l-a continuat ca dotdevelop. Ulterior, în 2023, Microsoft a anunțat retragerea Visual Studio for Mac; suportul s-a încheiat în 2024 ([anunțul Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Acestea au fost evenimente separate, dar i-au lăsat pe dezvoltatorii care se bazau pe acea familie de instrumente în fața unui drum tot mai îngust. Lex Li a lucrat la dotdevelop înainte de a reveni la codul SharpDevelop. [Modernizarea GTK][gtk3] a rămas neterminată, iar dependența de Mono îngreuna și actualizarea MSBuild. Depanatorul era o altă constrângere: Microsoft a limitat licența vsdbg la produse specificate, așa că în 2019 a conectat depanatorul open source netcoredbg de la Samsung la MonoDevelop ([relatarea sa](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [explicația licenței](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop și Project Roma {#unodevelop-and-project-roma}

Două experimente anterioare ale LeXtudio au folosit [Uno Platform](https://platform.uno) în loc de WPF. Când au început, nu exista un WPF open source pentru macOS și Linux:

- [Project Roma][roma] a fost un browser de ansambluri și decompilator construit pe ILSpy și Uno Platform, pentru Windows și macOS. A fost arhivat la 13 august 2026 și este marcat ca înlocuit de OpenDevelop. Pictograma lui este acum pictograma [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] a fost un port al SharpDevelop pe Uno Platform, început în iulie 2026. A folosit și cod sub licență MIT din MonoDevelop (T4 și extensiile NuGet) și din XAML Studio. A fost arhivat la 30 august 2026.

Wiesław Šoltés a anunțat LibreWPF la 4 iulie 2026 ([anunțul][librewpf-announce]). Datorită lui, interfața WPF a SharpDevelop a putut rămâne, așa că OpenDevelop a mutat SharpDevelop pe LibreWPF, iar timp de câteva săptămâni cele două proiecte au mers în paralel. [Registrul de sincronizare][unosync] al UnoDevelop are regula „Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop” (mutați mai întâi în OpenDevelop serviciile și contractele fără interfață, apoi legați-le înapoi în UnoDevelop). Astfel au ajuns în OpenDevelop serviciile care găsesc și rulează testele unitare cu Microsoft.Testing.Platform, iar alte servicii fără interfață au fost partajate la fel. Acea muncă a rămas în OpenDevelop când UnoDevelop s-a încheiat.

## Devenirea multiplatformă {#becoming-cross-platform}

SharpDevelop a fost un program Windows, deoarece WPF rulează numai acolo. OpenDevelop rulează pe macOS și Linux cu [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) și [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), care aduc WPF și Windows Forms pe aceste sisteme; consultați [Framework-ul de UI](../ui-framework/README.md).

LibreWPF și LibreWinForms sunt proiecte ale lui Wiesław Šoltés. LibreWPF păstrează partea gestionată a WPF, cum ar fi aranjarea, controalele, legarea datelor și XAML, și înlocuiește redarea disponibilă numai pe Windows cu [ProGPU][progpu], care desenează cu WebGPU ([README LibreWPF][librewpf-arch]). Primele versiuni aveau multe defecte pe care un IDE le întâlnește deodată. În iulie 2026, Lex Li a raportat, printre altele, submeniuri care nu se deschideau pe macOS ([#1][lw1]), pictograme lipsă ([#12][lw12]), ferestre de andocare ([#26][lw26]) și focalizarea ferestrelor ([#43][lw43]). LeXtudio a remediat astfel de defecte în propria ramură și a oferit remedierile proiectului original; Wiesław Šoltés a integrat, de exemplu, o remediere a scalării liniilor în ProGPU la 12 august 2026 ([#86][pg86]) și fontul de rezervă pentru chineză, japoneză și coreeană pe macOS în LibreWPF la 11 octombrie 2026 ([#262][lw262]). În august 2026, Lex Li a pornit [OpenAvalon][openavalon] la LeXtudio. Acesta coordonează sursele LibreWPF, LibreWinForms și ProGPU și publică un set de pachete OpenAvalon cu versiuni aliniate, folosit de OpenDevelop. Modificările din ramura OpenAvalon nu fac parte din LibreWPF original.

Alte părți au fost înlocuite cu instrumentele pe care lumea .NET le folosește astăzi:

- Roslyn în loc de NRefactory, pentru a înțelege C# și Visual Basic;
- Microsoft.Testing.Platform în loc de vechii rulatori de teste;
- SharpDbg, prin Debug Adapter Protocol, în locul vechiului depanator;
- designere care rulează în propriile procese, astfel încât o defecțiune a unuia să nu oprească IDE-ul.

Și MonoDevelop trecuse de la NRefactory la Roslyn după ce Microsoft a făcut Roslyn open source (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, capitolul 16; în chineză).

[SharpDbg][sharpdbg] este un depanator .NET open source pentru Windows, macOS și Linux, creat de Matt Parker și scris în întregime în C#. A fost început în decembrie 2025 pentru propriul IDE al autorului, SharpIDE, și arată variabilele cu `DebuggerDisplay` și `DebuggerTypeProxy`. OpenDevelop folosește [fork-ul](https://github.com/lextudio/sharpdbg) LeXtudio, cu propriile modificări. Prima modificare de la LeXtudio, care pornește programul de depanat, a fost integrată în SharpDbg la 25 ianuarie 2026 ([#6][sd6]); Matt Parker a implementat el însuși mai multe modificări ulterioare în ramura principală ([un exemplu][sd65]).

SharpIDE și SharpDbg original rămân proiecte separate. Fork-ul SharpDbg al LeXtudio a adăugat funcții pentru OpenDevelop, inclusiv depanarea pe mobil și depanarea mixtă gestionată/nativă. Întreținătorii lor își aleg propriile priorități; [depozitul original](https://github.com/MattParkerDev/sharpdbg) și [fork-ul](https://github.com/lextudio/sharpdbg) au istorice separate.

Decompilatorul este motorul ILSpy, opera echipei ILSpy, care a început ca parte a echipei SharpDevelop.

Unele părți au venit din MonoDevelop, proiectul care pornise odinioară din SharpDevelop. README-ul numește MonoDevelop și Visual Studio for Mac printre proiectele pe care se bazează OpenDevelop ([README][readme]), iar [notificările privind terții][notices] numesc fiecare pachet, cu licența lui. API-ul editorului Visual Studio, pe care Xamarin îl adusese și în Visual Studio for Mac (*.NET 传奇*, volumul 1, capitolul 16), este construit din sursele Microsoft sub licență MIT; o [notă tehnică][editor-gap] listează ce încă lipsește. Ferestrele de andocare folosesc [AvalonDock][avalondock], creat de Adolfo Marinucci, într-un fork întreținut separat.

## O platformă deschisă mai largă {#a-broader-open-platform}

Păstrarea spațiului de lucru WPF a fost doar începutul. OpenAvalon publică acum un `OpenAvalon.Sdk` și pachete preview corespunzătoare și adaugă un generator de surse XAML opțional. Printre exemplele sale se numără o aplicație Native AOT pentru macOS ARM64. Proiectul consemnează atât rezultatele, cât și funcțiile din afara acelui subset AOT ([README OpenAvalon][openavalon]).

OpenDevelop reutilizează munca din MonoDevelop, cum ar fi componentele T4, și se bazează pe proiecte Microsoft deschise: Roslyn, API-ul editorului Visual Studio și [sistemul de proiecte .NET cu shim-uri CPS](https://github.com/lextudio/cps-shims). Conectează depanatoare folosind Debug Adapter Protocol. [Serverul de limbaj HTML](../manual/html-intellisense.md), opțional, provine din familia VS Code și se instalează separat. Acestea sunt proiecte distincte, cu autori, versiuni și licențe proprii, nu o afirmație că întregul Visual Studio este open source. Împreună cu spațiul de lucru SharpDevelop, au dat proiectului o bază mult mai largă decât un simplu port al vechiului IDE ([notificările privind terții][notices]; [lucrul la API-ul editorului][editor-gap]).

Lucrul a trecut dincolo de desktop. După cum era documentat în decembrie 2026, OpenDevelop are o [previzualizare în browserul Chromium](../features/mobile-and-web.md), în timp ce versiunile IDE-ului pentru iPad și tabletele Android sunt în dezvoltare. Aceasta este altceva decât folosirea IDE-ului desktop pentru a compila și depana aplicații *pentru* iOS și Android ([dezvoltare mobilă](../features/mobile.md)). Dezvoltarea a adus și Hot Reload pentru C# și XAML, precum și [depanarea mixtă gestionată/nativă](../manual/debugging.md#native-code); aceasta din urmă este documentată pentru Windows x64 și dezactivează Hot Reload în acel mod. Hot Reload depinde de țintă și configurație; previzualizarea din browser nu îl acceptă. Variantele pentru tabletă și browser au propriile limite de lansare și testare, consemnate în paginile indicate.

Lex Li conduce și evoluția OpenAvalon, întreținând fork-ul LibreWPF și coordonând lansările alături de OpenDevelop. Aceasta face posibilă modificarea împreună a IDE-ului și a fundației sale de UI. Pentru Lex Li, este o alegere legată de deschidere: dezvoltatorii ar trebui să poată inspecta, adapta și întreține straturile de care depind instrumentele lor. În opinia sa, aceasta oferă ecosistemului OpenDevelop mai multă libertate și flexibilitate decât bazarea pe ecosistemul comercial al Avalonia. Avalonia însăși este sub licență MIT, dar ecosistemul ei include instrumente comerciale; fiecare produs are propriile licențe. Răspunsul OpenDevelop este să aducă împreună un IDE deschis, un depanator și o fundație de UI, asumându-și răspunderea pentru întreținerea lor continuă.

Combinația răspunde unei lacune vechi din ecosistemul .NET. Componente open source au existat înainte de OpenDevelop: [netcoredbg](https://github.com/Samsung/netcoredbg) de la Samsung oferea un depanator .NET, iar proiecte precum MonoDevelop și dotdevelop au dus mai departe linia de IDE-uri. Dar construirea și întreținerea unui IDE .NET complet, modern și multiplatformă, cu un depanator și o fundație de UI care pot fi inspectate, au rămas dificile, iar depanatorul Microsoft este, după cum s-a spus mai sus, numai pentru produse specificate. SharpDbg și OpenDevelop se sprijină pe acea muncă anterioară și ajută împreună la umplerea lacunei: unul furnizează un depanator care poate evolua independent, celălalt îl aduce într-un IDE alături de editor, sistemul de proiecte și designere.

Și ritmul netcoredbg a devenit o preocupare. După evaluarea lui Lex Li, dezvoltarea sa încetinise; când au fost verificate istoricele ramurilor implicite la sfârșitul lui 2026, cel mai recent commit netcoredbg listat era datat 19 iunie, iar cel al SharpDbg 15 decembrie ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Aceste date descriu commit-urile publice din acel moment, nu motivele diferenței și nici o declarație că vreunul dintre proiecte s-a încheiat. Fork-ul SharpDbg al LeXtudio a continuat separat pentru a susține OpenDevelop.

Această deschidere răspunde unei nevoi practice. O echipă care depinde de un IDE are nevoie de mai mult decât un mod de a-l rula: când se schimbă o platformă sau un defect îi blochează munca, are nevoie de o cale de a înțelege problema și de a menține instrumentul utilizabil. Cu OpenDevelop și fundațiile sale deschise, dezvoltatorii pot inspecta codul, pot propune o remediere sau pot întreține propriile modificări, în condițiile licențelor aplicabile. Munca are în continuare nevoie de oameni și de testare, iar un întreținător al proiectului original nu este obligat să accepte orice contribuție. Dar posibilitatea de a acționa face parte din valoarea instrumentului, nu este o funcție în plus.

Visual Studio, Rider și C# Dev Kit au propriile condiții de produs; C# Dev Kit este separat de sursa open source a VS Code și de extensia C# de la Microsoft ([întrebări frecvente despre C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop există deoarece un IDE .NET care poate fi întreținut deschis, susținut de un depanator și o fundație de UI deschise, rămâne o necesitate pentru dezvoltarea desktop, mobilă și în browser.

## Lansări {#releases}

| Versiune | Dată | Modificări principale |
|---|---|---|
| 5.2 | 13 august 2026 | macOS și Linux, Roslyn, noua platformă de testare, integrarea ILSpy |
| 5.3 | 21 august 2026 | HTML, CSS, JavaScript și TypeScript; designere în propriile procese; API-ul editorului Visual Studio |
| 5.4 | 28 august 2026 | Un SDK pentru suplimente; designere pentru MewUI și GTK 4 |
| 5.5 | 2 septembrie 2026 | Compilări experimentale pentru Windows |
| 5.6 | 17 octombrie 2026 | Îmbunătățiri ale designerului, un parser XAML mai bun pentru WPF |
| 5.7 | 30 octombrie 2026 | Un terminal integrat; pachete Linux pentru x64 și ARM64 |
| 5.8 | 12 noiembrie 2026 | Profiluri de lansare, depanarea aplicațiilor Android și iOS, Manager dispozitive, o nouă fereastră NuGet |
| 5.9 | 15 noiembrie 2026 | Rulează pe .NET 11; actualizările ulterioare au adăugat Razor, `.editorconfig` și fonturile OpenMono |
| 6.0 | Decembrie 2026 | Un nou [API de extensii](../extensibility/README.md); API-ul de suplimente moștenit de la SharpDevelop este depreciat |

[Pagina lansărilor](https://github.com/lextudio/OpenDevelop/releases) conține notele fiecărei lansări.

6.0 a schimbat modul în care OpenDevelop folosește ILSpy: un ansamblu se deschide ca proiect doar în citire în panoul **Proiecte** și puteți pune puncte de întrerupere în codul decompilat ([notele de lansare][rc10] ale unui candidat de lansare). Aceste note listează și limitele. Are nevoie de runtime-ul .NET 11, iar un proiect .NET 10 are nevoie de un SDK .NET 10 ales în opțiuni. Pe Linux „there can be many issues” (pot exista multe probleme). Un proiect salvat dintr-un ansamblu .NET Standard decompilat poate avea nevoie de modificări manuale înainte de a se compila. Panoul **Proiecte** listează spațiile de nume, tipurile și membrii ansamblului ([Citirea unui ansamblu fără codul sursă](../manual/assemblies.md)). README-ul spune că OpenDevelop „is not yet a complete replacement for Visual Studio or Rider” (nu este încă un înlocuitor complet pentru Visual Studio sau Rider) ([README][readme]).

## Oameni și instrumente {#people-and-tools}

Lex Li a pornit OpenDevelop la LeXtudio, dar cea mai mare parte a ceea ce îl face să ruleze este munca altora: echipa SharpDevelop, dezvoltatorii MonoDevelop și Visual Studio for Mac, echipa ILSpy, Wiesław Šoltés pentru LibreWPF, LibreWinForms și ProGPU, Matt Parker pentru SharpDbg și echipa Roslyn. Fiecare proiect își păstrează licența și întreținătorii.

La lucru se folosesc instrumente de programare cu AI. Dezvoltarea este susținută de Anthropic prin programul Claude for Open Source ([README][readme]), iar unele commit-uri numesc Claude drept coautor, cum ar fi o remediere în ProGPU care a făcut ca filele rotite cu ascundere automată din AvalonDock să răspundă la clicuri ([commit][pg-claude]). O asemenea linie arată că un instrument a ajutat; nu arată cine a scris fiecare linie. Instrumentele fac mai rapidă citirea codului nefamiliar și încercarea modificărilor; oamenii decid direcția, verifică și testează rezultatul.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
