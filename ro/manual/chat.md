# Chat și completarea codului cu AI

Fereastra Chat face parte din OpenDevelop. Nu vine cu un model AI. Funcționează cu instrumentele din linia de comandă Codex, Claude Code și OpenCode, pe care le instalați și în care vă autentificați dumneavoastră. Suplimentul [Copilot CLI for Chat](#github-copilot) adaugă GitHub Copilot. Ce trimiteți, împreună cu codul din jur, ajunge la serviciul instrumentului pe care îl folosiți, în condițiile acestuia.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Configurați Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Deschideți-l cu **Vizualizare > Chat**. Puteți alege modelul, precum și efortul de raționament și modul rapid, acolo unde modelul le are. Cât timp agentul lucrează, puteți trimite alt mesaj: el poate orienta răspunsul, poate aștepta într-o coadă sau poate opri răspunsul și porni imediat.

Agenții pot citi ce știe IDE-ul: documentul deschis cu modificările pe care nu le-ați salvat, **Lista erorilor**, soluția, stiva de apeluri și variabilele unui program oprit și rezultatele ultimelor teste. Nu pot porni în acest fel o compilare sau o rulare de teste. Ce citește un agent ajunge la serviciul instrumentului său, ca și mesajele dumneavoastră.

Puteți da agenților și propriile servere MCP, o singură dată pentru toți, în **Instrumente > Opțiuni > Instrumente > Servere MCP**. Un fișier `.mcp.json` din folderul soluției deschise îi adaugă serverele când [aveți încredere în folder](workspace-trust.md). Nu am încercat acest lucru.

## GitHub Copilot {#github-copilot}

Suplimentul **Copilot CLI for Chat**, din [Suplimente adiționale](extra-addins.md), adaugă GitHub Copilot CLI la agenții ferestrei Chat. Instalați Copilot CLI 1.0 sau mai nou cu `npm install -g @github/copilot` și autentificați-vă cu `copilot login`. Dacă OpenDevelop nu îl găsește, setați variabila `OD_COPILOT_BIN` la calea sa completă. Dezvoltatorii au instalat suplimentul în OpenDevelop 6.0.2 pe Ubuntu și au găsit Copilot CLI în lista de agenți, marcat ca neinstalat. O conversație cu el nu a fost încercată.

## Completarea codului cu AI {#ai-code-completion}

Agentul pe care îl alegeți în Chat poate sugera cod la cursor. Apăsați **Alt+\\** pentru a cere o sugestie și **Tab** pentru a o accepta. Sugestiile în timp ce tastați sunt dezactivate implicit. Pentru a folosi alt agent sau model pentru completare, deschideți **Instrumente > Opțiuni > Editor de text > Completare AI**.

## Ce s-a încercat {#what-was-tried}

Pe macOS cu Apple silicon, cu o versiune de test 6.0.0, prin automatizarea IDE-ului: **Vizualizare > Chat** există, iar editorul unui fișier C# oferă sursa de completare a Chat. Nu am trimis un mesaj și nu am cerut o sugestie, așa că tot restul de pe această pagină provine din notele de lansare. Windows și Linux nu au fost încercate.
