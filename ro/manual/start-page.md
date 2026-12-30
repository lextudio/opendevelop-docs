# Pagina de Start și meniul Asistență

**Pagina de Start** se deschide când OpenDevelop pornește fără o soluție sau un fișier de deschis. Ea listează soluțiile pe care le-ați deschis anterior. Meniul **Asistență** conține linkurile către paginile web ale proiectului, căutarea actualizărilor și fereastra Despre.

Aceste părți au fost încercate cu versiuni de test 6.0.0 pe Windows și pe macOS (Apple silicon).

## Pagina de Start {#the-start-page}

![Pagina de Start cu patru soluții recente](../../manual/images/start-page.png)

Pagina este o filă în zona documentelor, cu aceste părți:

- Un banner cu sigla, numele produsului, cuvintele **The .NET Workbench** și, în dreapta, versiunea.
- Caseta **Alege Proiect**. Ea listează soluțiile dumneavoastră recente. Fiecare intrare arată numele, data ultimei modificări și calea. Soluțiile care nu mai există pe disc nu apar.
- Butoanele **Deschide soluție**, **Soluție nouă** și **Deschide depozit GitHub...** de sub listă. Dacă v-ați conectat la [GitHub](../../manual/github.md), numele dumneavoastră este lângă ele.
- Secțiunea **Învățați**. Ea arată primele [ghiduri pas cu pas](walkthroughs.md) pe care nu le-ați terminat, atâtea câte încap în fereastră. Alegeți unul pentru a-i deschide pașii în panoul **Ghiduri pas cu pas** sau **Toate ghidurile** pentru întreaga listă. **Ascunde** elimină secțiunea. Pentru a o readuce, alegeți **Asistență > Ghiduri pas cu pas** și bifați **Afișează pe pagina de start** în partea de jos a panoului.
- În partea de jos, nota privind drepturile de autor și mențiunea că OpenDevelop este oferit sub licența MIT.

### Deschideți din nou pagina {#open-the-page-again}

Alegeți **Vizualizare > Arată pagina de start**. Pagina se deschide la pornire numai când nu este încărcat nimic altceva. Potrivit codului programului, o soluție sau un fișier transmis în linia de comandă se consideră încărcat, iar atunci Pagina de Start nu apare; nu am încercat acest lucru. Nu am găsit o setare care să dezactiveze pagina.

### Deschideți o soluție recentă {#open-a-recent-solution}

Faceți clic pe numele soluției sau selectați intrarea ei și apăsați Enter. Soluția se deschide, iar Pagina de Start se închide singură. Dacă nu ați acordat încă încredere folderului, OpenDevelop vă întreabă mai întâi dacă [aveți încredere în autorii lui](../../manual/workspace-trust.md).

Un clic dreapta pe o intrare deschide un meniu cu două comenzi:

- **Deschideți în Explorer folderul care conține fișierul** arată folderul soluției în managerul de fișiere al sistemului dumneavoastră.
- **Elimină din lista proiectelor recente** scoate intrarea din listă. Fișierele soluției rămân.

### Neîncercate {#not-tried}

**Deschideți în Explorer folderul care conține fișierul**, pagina după conectarea la GitHub și pagina pe Linux.

## Meniul Asistență {#the-help-menu}

Meniul are aceste intrări:

| Intrare | Ce face |
|---|---|
| Ajutor contextual (F1) | Estompată în test, când nu era nimic deschis. Neîncercată în alte situații. |
| Subiecte de asistență (Alt+F1) | Deschide `https://github.com/lextudio/OpenDevelop/blob/master/README.md` în browserul dumneavoastră, potrivit definiției meniului. Nu am făcut clic pe ea. |
| Ghiduri pas cu pas | Deschide panoul cu toate [ghidurile pas cu pas](walkthroughs.md). |
| Web | O listă de linkuri, descrisă mai jos. |
| Verifică actualizările… | Caută o versiune lansată mai nouă. Consultați [Instalarea](installation.md#updates). |
| Despre… | Deschide fereastra Despre. |

OpenDevelop nu are un vizualizator de ajutor propriu: intrarea **Subiecte de asistență** deschide o pagină web.

### Submeniul Web {#the-web-submenu}

Linkurile sunt OpenDevelop pe GitHub, Documentation, Descărcări, Raportează o problemă, Contribuții, Notificări ale terților și Sponsorizează OpenDevelop, apoi proiectele pe care se bazează OpenDevelop: AvalonEdit, AvalonDock, ILSpy, LibreWPF și SharpDbg. Intrările și adresele lor web provin din definiția meniului. Nu le-am deschis.

### Fereastra Despre {#the-about-window}

**Asistență > Despre…** deschide **Despre OpenDevelop**. Fila ei **Despre** arată ce este OpenDevelop și listează versiunea, versiunea .NET, sistemul de operare, cultura, dacă procesul este pe 32 sau pe 64 de biți și memoria folosită. Fila **Informații despre versiune** nu a fost deschisă. Sub file, fereastra arată versiunea și drepturile de autor. Citați această fereastră când raportați o problemă; consultați [Depanarea problemelor](troubleshooting.md).
