# C# Interactive și F# Interactive

O fereastră interactivă rulează codul pe măsură ce îl introduceți, fără proiect. Folosiți-o pentru a încerca o expresie sau câteva linii dintr-un fișier. OpenDevelop are **C# Interactive** și **F# Interactive**, ambele în panoul [**Terminal**](terminal.md).

Ambele fac parte din OpenDevelop începând cu 6.0.0. Versiunile mai vechi nu au C# Interactive, iar F# Interactive al lor are nevoie de `fsi.exe` din .NET Framework, așa că nu funcționează pe macOS și Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Încercați C# imediat](walkthroughs/csharp-interactive.md), [Învățați F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Deschideți una {#open}

Alegeți **Vizualizare > C# Interactive** sau **Vizualizare > F# Interactive**. Rulează cu SDK-ul .NET selectat în **Instrumente > Opțiuni > .NET SDK**, consultați [SDK-uri .NET](dotnet-sdks.md). Lucrează în folderul soluției deschise sau în folderul deschis.

Aceasta rulează cod, așa că nu pornește cât timp folderul este în Mod restricționat. Consultați [Încrederea în spațiul de lucru](workspace-trust.md).

## Introduceți cod {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- În C#, omiteți ultimul punct și virgulă pentru a vedea valoarea unei expresii. O linie cu punct și virgulă nu arată nimic.
- Ce definiți rămâne disponibil pentru intrările următoare.
- O intrare incompletă continuă pe linia următoare, care începe cu un punct. Rulează când este completă.
- C# Interactive cunoaște spațiile de nume ale unui proiect de consolă nou, așa că `List<int>` sau `File` nu au nevoie de `using`.
- În F#, încheiați o intrare cu `;;`.

## Trimiteți cod din editor {#send-code}

Selectați cod într-un fișier C# sau F# și apăsați **Alt+Enter** sau alegeți **Trimite către C# Interactive** ori **Trimite către F# Interactive** din meniul clic dreapta al editorului sau din meniul **Editare**. Pe un Mac, Alt este tasta Option.

Fără o selecție, OpenDevelop trimite linia cursorului și mută cursorul pe linia următoare, astfel încât puteți apăsa tasta în mod repetat pentru a parcurge un fișier. Fereastra se deschide dacă nu este încă deschisă, iar tastatura rămâne în editor. Pentru F#, OpenDevelop adaugă `;;`.

C# Interactive nu cunoaște proiectul dumneavoastră: nu are referințe la tipurile proprii ale proiectului sau la pachetele lui.

## Comenzile C# Interactive {#commands}

| Comandă sau tastă | Ce face |
|---|---|
| `#help` | Listează comenzile și arată folderul și versiunea .NET |
| `#reset` | Uită totul și începe din nou |
| `#clear` | Golește ecranul |
| `#r "path.dll"` | Adaugă o referință |
| `#load "file.csx"` | Rulează un fișier în fereastră |
| `#exit` | O încheie |
| Tab | Completează un nume |
| Alt+Sus, Alt+Jos | Intrările anterioare și ulterioare |
| Ctrl+C | Oprește codul care rulează |

Dacă un cod nu se oprește în două secunde după Ctrl+C, C# Interactive pornește din nou, iar variabilele sunt pierdute. O buclă infinită face acest lucru.

F# Interactive este `dotnet fsi` din SDK. `#help;;` listează comenzile lui, iar `#quit;;` îl încheie. Trimiteți din nou cod pentru a porni unul nou.

Pentru a vă opri la puncte de întrerupere, depanați în schimb fișierul: consultați [aplicații C# bazate pe fișier](projects.md#file-based-apps).

## Ce am încercat {#what-i-tried}

Pe macOS cu Apple silicon și SDK .NET 11, cu o versiune de test 6.0.0: ambele ferestre, Alt+Enter linie cu linie în ambele limbaje, o eroare C# și o excepție, `#help`, Ctrl+C într-o buclă infinită și pornirea din nou a F# Interactive după `#quit;;`. Nu am încercat `#r`, `#load`, `#reset`, completarea și nici Windows și Linux.
