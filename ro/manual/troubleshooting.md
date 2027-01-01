# Depanarea problemelor

Găsiți simptomul, apoi urmați linkul. Fiecare intrare descrie ceva ce se întâmplă în OpenDevelop așa cum este el astăzi.

## Compilarea nu pornește sau eșuează imediat {#the-build-does-not-start-or-it-fails-at-once}

- **Soluția este în Mod restricționat.** O soluție în care OpenDevelop nu are încredere poate fi citită și editată, dar nu poate fi compilată, rulată, depanată sau testată. Alegeți **Instrumente > Încredere în spațiul de lucru** pentru a acorda încredere folderului ei. Consultați [Primul dumneavoastră proiect](first-project.md#open-a-project-you-already-have).
- **Proiectul are nevoie de un .NET mai nou.** Compilarea folosește SDK-ul selectat în **Instrumente > Opțiuni > General > .NET SDK**. Dacă proiectul vizează o versiune .NET pe care acest SDK nu o acceptă, selectați alt SDK sau alegeți **Adaugă cale personalizată** pentru unul dintr-un folder. Consultați [Instalarea OpenDevelop](installation.md#choose-the-net-sdk) și [Compilarea](building.md).
- **Fișierul de proiect este unul vechi.** OpenDevelop acceptă numai proiecte în stil SDK. Consultați [cum recunoașteți și convertiți un proiect vechi](projects.md#sdk-style).

## Compilarea se oprește cu MSB3086 și al.exe {#al-exe}

În Windows, cu [MSBuild din Visual Studio](installation.md#build-tools), un proiect cu resurse într-o a doua limbă, precum `Strings.de.resx`, se poate opri cu `MSB3086: Task could not find al.exe`. Instrumentul `al.exe` face parte din instrumentele .NET Framework SDK. La fel se întâmplă cu MSBuild în afara OpenDevelop. Faceți unul dintre următoarele lucruri:

- Instalați instrumentele .NET Framework SDK cu Visual Studio Installer.
- Adăugați aceasta în fișierul de proiect. .NET SDK scrie atunci singur aceste fișiere, fără `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## Prima compilare durează mult {#the-first-build-takes-a-long-time}

Prima compilare a unui proiect descarcă pachetele lui NuGet, ceea ce poate dura câteva minute. Un proiect care folosește OpenAvalon îl descarcă și pe acesta. Compilările următoare sunt rapide. Consultați [Compilarea](building.md#packages).

## Editorul marchează erori pe care compilarea nu le are {#the-editor-marks-errors-that-the-build-does-not-have}

Înainte de prima compilare, editorul poate marca tipuri și alte nume pe care nu le găsește încă. Compilarea descarcă pachetele și creează codul care lipsește, iar apoi marcajele dispar. Compilați soluția. Consultați [Primul dumneavoastră program OpenAvalon](../ui-framework/first-program.md).

## Vizualizarea de design este goală sau anunță că nu poate desena {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Un program care nu a fost compilat niciodată nu are ce arăta.** Compilați mai întâi soluția. Consultați [Designere vizuale](designers.md).
- **Pe macOS și Linux, un program care folosește Microsoft WPF nu poate fi desenat.** Vizualizarea de design anunță acest lucru. Treceți proiectul la OpenAvalon. Consultați [Migrarea unui program WPF sau Windows Forms](../ui-framework/migrating.md).
- **Proiectul folosește un OpenAvalon mai nou decât IDE-ul.** Vizualizarea de design vă cere atunci să actualizați OpenDevelop. Compilarea și rularea programului funcționează în continuare. Consultați [Actualizări](installation.md#updates).
- **Un formular Windows arată dreptunghiuri în locul controalelor sale.** Pe un computer lent, primul formular pe care îl deschideți după pornirea IDE-ului poate rămâne o schiță din contururi, într-un proiect care folosește OpenAvalon. Designul desenează singur formularul când imaginea lui este gata. Codul dumneavoastră nu este afectat.

## O casetă de mesaj rămâne pe ecran în Linux {#message-box-stays}

Cu X11, o casetă de mesaj aflată peste o casetă de dialog poate rămâne vizibilă după ce alegeți **OK**, până când se deschide următoarea fereastră. Nu mai are nicio funcție și nu se pierde nimic. Aceasta este o limitare cunoscută a OpenDevelop 6.0.1.

## Ferestrele pâlpâie sau rămân negre pe Linux cu Wayland {#wayland}

Începând cu 6.0.1, ferestrele sunt afișate într-un mod nou pe Wayland, testat numai pe GNOME cu driverele Mesa. Dacă ferestrele pâlpâie, rămân negre sau nu se mai actualizează, porniți OpenDevelop astfel și [spuneți-ne](https://github.com/lextudio/OpenDevelop/issues) ce driver și ce mediu desktop aveți:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Cu Wayland, butonul **Arbore vizual live** din insigna Hot Reload nu aduce OpenDevelop în prim-plan. Treceți singur la fereastra lui.

## Un meniu sau o tastă se comportă ciudat pe GNOME {#gnome}

- Un meniu deschis rămâne deschis după un clic pe desktop. Apăsați Escape pentru a-l închide.
- GNOME folosește el însuși Ctrl+Alt+F10. Pentru **Forțează rularea până la cursor**, alegeți altă tastă în **Instrumente > Opțiuni > General > Tastatură**.

## Panoul Teste unitare nu arată niciun test sau nu le poate rula {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Panoul rulează teste numai prin Microsoft.Testing.Platform. Un proiect creat din șablonul .NET 10 pentru xUnit, MSTest sau NUnit folosește executorul de teste mai vechi, VSTest. Consultați [Folosiți Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Un punct de întrerupere nu este atins niciodată {#a-breakpoint-is-never-hit}

Compilați configurația Debug și compilați din nou dacă s-a schimbat codul de la ultima compilare. Consultați [Depanarea](debugging.md#if-a-breakpoint-is-not-hit).

## Nicio sugestie sau nicio culoare într-un fișier {#no-suggestions-or-no-colors-in-a-file}

Limbajul unui fișier este recunoscut după extensie. Verificați-o mai întâi pe aceasta. O soluție în Mod restricționat are numai colorare de bază. Consultați [Fonturi, culori și teme](appearance.md) și [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Tot nu ați găsit soluția {#still-stuck}

Deschideți o problemă (issue) pe [GitHub](https://github.com/lextudio/OpenDevelop/issues). Spuneți ce versiune folosiți, din **Ajutor > Despre**, ce sistem de operare și ce ați făcut. Întrebările și ideile sunt și ele binevenite acolo.
