# DevFlow

DevFlow permite unui program sau unui script să examineze o aplicație desktop care rulează și să o opereze: să citească arborele controalelor, să facă o captură de ecran, să facă clic, să tasteze și să apeleze funcții pe care aplicația le oferă în acest scop. OpenDevelop îl folosește pentru a se testa pe sine și poate face același lucru pentru propria aplicație.

## Cum funcționează {#how-it-works}

O aplicație care include un **agent** DevFlow pornește un mic server web pe mașina locală. Serverul răspunde la cereri HTTP cu JSON. Orice poate trimite cereri HTTP îl poate folosi apoi: un script shell, un test sau un asistent de programare cu AI. Serverul ascultă pe `localhost`; nu este menit să fie accesibil de pe alte calculatoare.

Părțile sunt:

| Parte | Ce face |
|---|---|
| Agent | Un pachet NuGet pe care îl adăugați la aplicația dumneavoastră. Găzduiește serverul web și cunoaște framework-ul dumneavoastră de UI. |
| API HTTP | Cererile la care răspunde un agent. Consultați [API-ul HTTP](http-api.md). |
| Acțiuni personalizate | Funcții din propriul cod pe care le marcați pentru ca un apelant să le poată invoca după nume. |
| Driver | O bibliotecă client .NET pentru API-ul HTTP. |
| Instrumente din linia de comandă | O comandă `devflow` care încapsulează API-ul. Fiecare framework de UI are propriul instrument. |
| Inspector și broker | O vizualizare în browser a unei aplicații care rulează și un serviciu în fundal care găsește agenții de pe o mașină. |

Paginile spun pentru fiecare cerere dacă a fost rulată pentru ele. Instrumentele din linia de comandă, inspectorul și brokerul nu au fost încercate deloc.

## Agenții {#the-agents}

Există câte un pachet de agent pentru fiecare framework de UI. Sursele se află în [depozitul ui-labs](https://github.com/lextudio/ui-labs).

| Pachet | Pentru |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform și WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Toate răspund la aceleași cereri, așa că un script care funcționează cu unul funcționează și cu celelalte.

## Ce urmează {#where-to-go-next}

- [Adăugați DevFlow la aplicația dumneavoastră](add-to-your-app.md): pachetul, trei linii de cod și o primă cerere.
- [API-ul HTTP](http-api.md): fiecare cerere și lease-ul de care are nevoie un apelant înainte de a modifica ceva.
- [Automatizați OpenDevelop](opendevelop.md): porniți IDE-ul pentru un script și folosiți acțiunile pe care le oferă.
