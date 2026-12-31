# Migrarea unui program WPF sau Windows Forms

Pentru multe programe, migrarea la [OpenAvalon](openavalon.md) înseamnă o singură linie în fișierul de proiect. Această pagină o face în OpenDevelop cu două exemple mici. Imaginile sunt de pe macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Rulați un program WPF sau Windows Forms pe orice sistem](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Înainte de a începe {#before-you-start}

- Folosiți OpenDevelop 6.0.0 sau mai nou.
- Faceți commit la lucrul dumneavoastră, ca să puteți reveni.
- Fișierul de proiect trebuie să fie în stilul SDK: prima lui linie numește un `Sdk`. [Convertiți un proiect vechi](../manual/projects.md#sdk-style) mai întâi pe Windows.
- Proiectul trebuie să vizeze .NET 10 sau .NET 11. Dacă vizează .NET Framework sau un .NET mai vechi, actualizați-l mai întâi pe Windows și verificați că funcționează în continuare.
- Căutați părțile din [Ce necesită mai multă muncă](#what-needs-more-work).

## WPF {#wpf}

Exemplul este [TipCalculator](../../ui-framework/samples/TipCalculator), o fereastră cu o casetă de text, un glisor și legare de date.

### 1. Deschideți proiectul {#1-open-the-project}

Alegeți **Fișier > Deschide > Proiect/soluție** și selectați `TipCalculator.csproj`. Pe macOS și Linux, vizualizarea de design a `MainWindow.xaml` spune că nu poate arăta un proiect pentru WPF de la Microsoft:

![Vizualizarea de design spune că proiectul folosește Microsoft WPF, care rulează numai pe Windows](../../ui-framework/images/wpf-before.png)

**Compilare > Compilează soluția** eșuează și ea acolo. Panoul **Lista erorilor** spune că un proiect care vizează Windows nu poate fi compilat pe acest sistem de operare. Pe Windows, ambele funcționează.

### 2. Schimbați SDK-ul {#2-change-the-sdk}

Faceți clic dreapta pe proiect în panoul **Proiecte** și alegeți **Editează fișierul de proiect**. Schimbați prima linie și nimic altceva:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Salvați fișierul. OpenDevelop încarcă din nou proiectul.

![Fișierul de proiect cu noua primă linie și erorile ultimei compilări dedesubt](../../ui-framework/images/wpf-project-file.png)

Framework-ul țintă rămâne `net10.0-windows` și rămâne și `UseWPF`. Programul rulează în continuare pe orice sistem.

### 3. Compilați și priviți fereastra {#3-build-and-look-at-the-window}

Alegeți **Compilare > Compilează soluția**. Prima compilare descarcă OpenAvalon. Vizualizarea de design a `MainWindow.xaml` arată atunci fereastra, iar linia de sub ea numește OpenAvalon:

![Vizualizarea de design arată fereastra calculatorului de bacșiș](../../ui-framework/images/wpf-after.png)

### 4. Rulați-l {#4-run-it}

Alegeți **Depanare > Rulează fără depanator**. Fișierele XAML și C# sunt aceleași ca înainte.

## Windows Forms {#windows-forms}

Exemplul este [Notes](../../ui-framework/samples/Notes), un formular cu o casetă de text, un buton și o listă. Pașii sunt aceiași și este aceeași linie:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` și framework-ul țintă rămân așa cum sunt.

După compilare, vizualizarea de design arată formularul:

![Vizualizarea de design arată formularul programului de note](../../ui-framework/images/winforms-after.png)

## Soluții cu mai multe proiecte {#solutions-with-several-projects}

Scrieți versiunea o singură dată, într-un fișier `global.json` în folderul soluției:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Proiectele folosesc apoi `Sdk="OpenAvalon.Sdk"` fără versiune. Dacă aveți deja un `global.json`, adăugați în el partea `msbuild-sdks`. Schimbați fiecare proiect care folosește WPF sau Windows Forms. Proiectele care nu folosesc niciuna rămân cum sunt.

## Dacă editorul arată în continuare erori {#if-the-editor-still-shows-errors}

Compilați soluția. Editorul poate marca tipurile noului SDK și alte nume ca erori până când o compilare descarcă pachetele și creează codul lipsă.

## Ce necesită mai multă muncă {#what-needs-more-work}

Un program care se compilează nu este terminat. Aceste părți depind de Windows, așa că analizați-le una câte una:

| Programul folosește | La ce să vă așteptați |
|---|---|
| Funcții Windows prin `DllImport`, handle-uri de fereastră (`HWND`) sau COM | Nu există pe macOS și Linux. Înlocuiți-le sau apelați-le numai pe Windows. |
| `D3DImage`, Direct3D sau controale native într-o fereastră | Nu este portabil. Planificați un înlocuitor. |
| Imprimare într-un program WPF | Folosește CUPS pe macOS și Linux. Testați-o cu propriile documente. |
| Imprimare într-un program Windows Forms | Funcționează numai pe Windows. Din 12.0.0-preview.225, previzualizarea imprimării se deschide și pe macOS și Linux, dar butonul ei **Print** eșuează acolo. |
| `NotifyIcon`, o pictogramă în zona de notificări | Programul rulează pe macOS și Linux, dar acolo nu apare nicio pictogramă. Nu o faceți singura cale de a deschide sau închide o fereastră. |
| `RenderTargetBitmap`, de exemplu pentru a salva o fereastră ca imagine | A funcționat într-un mic program pe macOS. Testați-l pe celelalte sisteme. |
| Cititoare de ecran și alte instrumente de accesibilitate | Parțial pe Windows și macOS și nimic pe Linux deocamdată. |
| Biblioteci de la alte companii | Multe funcționează fără modificări. Testați-le pe fiecare, mai ales dacă apelează ea însăși Windows. |
| Căi de fișiere | Folosiți `Path.Combine`. Numele de fișiere fac diferența între majuscule și minuscule pe majoritatea sistemelor Linux. |

[Ce oferă OpenAvalon](openavalon.md#what-openavalon-provides) are starea fiecărei părți.

Apoi testați programul pe fiecare sistem pe care doriți să îl susțineți.

Dacă ceva funcționează cu versiunea Microsoft și nu aici, vă rugăm [să deschideți o problemă (issue)](README.md#getting-help) cu un mic program care o arată.

Am încercat ambele exemple într-o versiune de test 6.0.0 pe macOS cu Apple silicon, prin automatizarea IDE-ului: cu .NET 11 s-au compilat, s-au deschis în designer și au pornit. Cu .NET 10 s-au compilat și au pornit. Aceasta a fost cu 12.0.0-preview.220. Cu 12.0.0-preview.242 doar le-am compilat. Nu am încercat Windows și Linux.
