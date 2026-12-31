# Automatizați OpenDevelop

OpenDevelop găzduiește un agent DevFlow. Un script poate porni IDE-ul, deschide un proiect, îl poate compila și poate citi rezultatul. Documentația OpenDevelop folosește acest lucru pentru a face capturile de ecran și pentru a verifica dacă există fiecare comandă de meniu și tastă rapidă numită în manual. Scripturile se află în folderul `tests` din [depozitul documentației](https://github.com/lextudio/opendevelop-docs).

## Porniți IDE-ul pentru un script {#start-the-ide-for-a-script}

Porniți programul cu aceste setări:

| Setare | De ce |
|---|---|
| Variabila de mediu `DEVFLOW_AGENT_PORT=<port>` | Portul agentului. Implicit este 9299. |
| Variabila de mediu `OD_TEST_MODE=1` | Omite ecranul de pornire și întrebările de la prima rulare. |
| Argumentul `-configdir:<folder>` | Un folder nou pentru setări, astfel încât setările dumneavoastră să nu fie nici citite, nici modificate. |
| Argumentul `-addindir:<folder>` | Încarcă încă un supliment dintr-un folder. Opțional. |

Alegeți un port liber, așteptați până când agentul răspunde la `GET /api/v1/agent/status` și mai așteptați câteva secunde: o cerere în timpul pornirii poate bloca IDE-ul.

## Acțiunile IDE-ului {#actions-of-the-ide}

IDE-ul oferă peste 500 de acțiuni personalizate. `GET /api/v1/invoke/actions` le listează. Numele lor încep cu `od.`. Iată câteva dintre cele folosite de aceste pagini:

| Acțiune | Ce face |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Deschide fereastra Proiect Nou, apoi o completează și o trimite. |
| `od.open-solution`, `od.open-file` | Deschide o soluție și un fișier. |
| `od.build-solution` | Compilează și returnează erorile. |
| `od.run-project`, `od.run-output` | Rulează proiectul de pornire și citește ieșirea consolei. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Depanează. |
| `od.menu.describe-path` | Listează elementele de meniu de sub o cale din arborele AddIn, cum ar fi `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Panoul Teste unitare. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Operează designerele vizuale. |

O acțiune se apelează cu `POST /api/v1/invoke/actions/<name>` și corpul `{"args":[...]}`. În răspuns, verificați `success` și `returnValue`; lipsa unui răspuns nu înseamnă reușită.

Arborele de ferestre și controale al IDE-ului se află la `GET /api/v1/ui/tree`. Limitele sunt relative la conținutul ferestrei. Meniurile și alte pop-up-uri sunt noduri separate de tip `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` face o captură a unei ferestre după id-ul ei. Pe macOS arată numai ferestrele programului însuși, iar un ecran blocat dă imagini goale.

## Lease-ul în IDE {#the-lease-in-the-ide}

IDE-ul cere lease-ul ca orice alt agent: o cerere care modifică ceva, fără un lease pe care să îl dețineți, primește răspunsul „Another DevFlow session is driving this app”, chiar și atunci când nu îl deține nimeni altcineva. Consultați [API-ul HTTP](http-api.md#lease). IDE-ul dezactivează verificarea numai când pornește cu `OD_TEST_MODE=1`, ceea ce folosesc scripturile documentației, așa că acestea nu revendică niciodată un lease. Fără această variabilă, revendicați mai întâi lease-ul.
