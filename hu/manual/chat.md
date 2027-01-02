# Csevegés és MI-alapú kódkiegészítés

A Csevegés ablak az OpenDevelop része. Nem tartalmaz MI-modellt. A Codex, a Claude Code és az OpenCode parancssori eszközökkel működik, amelyeket Ön telepít, és amelyekbe Ön jelentkezik be. A [Copilot CLI for Chat](#github-copilot) kiegészítő a GitHub Copilotot adja hozzá. Amit elküld, és a körülötte lévő kód, a használt eszköz szolgáltatásához kerül, annak feltételei szerint.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [A Csevegés beállítása](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Csevegés {#chat}

A **Nézet > Csevegés** paranccsal nyitható meg. Kiválaszthatja a modellt, és ahol a modellnek van ilyen, a gondolkodási ráfordítást és a gyors módot is. Amíg az ügynök dolgozik, küldhet további üzenetet: az irányíthatja a választ, várakozhat a sorban, vagy leállíthatja a választ, és azonnal elmehet.

Az ügynökök olvashatják, amit az IDE tud: a megnyitott dokumentumot a mentetlen módosításokkal, a **Hibalistát**, a megoldást, a szüneteltetett program hívási vermét és változóit, valamint a legutóbbi teszteredményeket. Így nem indíthatnak összeállítást vagy tesztfuttatást. Amit egy ügynök elolvas, az az üzeneteihez hasonlóan az eszköze szolgáltatásához kerül.

Saját MCP-kiszolgálóit is megadhatja az ügynököknek, egyszer mindegyikhez, az **Eszközök > Beállítások > Eszközök > MCP-kiszolgálók** lapon. A megnyitott megoldás mappájában lévő `.mcp.json` fájl a kiszolgálóit akkor adja hozzá, amikor [megbízik a mappában](workspace-trust.md). Ezt nem próbáltam ki.

## GitHub Copilot {#github-copilot}

Az [Extra kiegészítők](extra-addins.md) közé tartozó **Copilot CLI for Chat** kiegészítő a GitHub Copilot CLI-t adja hozzá a Csevegés ablak ügynökeihez. Telepítse a Copilot CLI 1.0-s vagy újabb verzióját az `npm install -g @github/copilot` paranccsal, és jelentkezzen be a `copilot login` paranccsal. Ha az OpenDevelop nem találja, állítsa az `OD_COPILOT_BIN` változót a teljes elérési útjára. A fejlesztők Ubuntun telepítették a kiegészítőt az OpenDevelop 6.0.2-be, és a Copilot CLI-t megtalálták az ügynökök listájában, nem telepítettként jelölve. A vele folytatott beszélgetést nem próbálták ki.

## MI-alapú kódkiegészítés {#ai-code-completion}

A Csevegésben kiválasztott ügynök javaslatot tehet kódra a kurzornál. Javaslat kéréséhez nyomja le az **Alt+\\** billentyűkombinációt, elfogadásához a **Tab** billentyűt. A gépelés közbeni javaslatok alapértelmezés szerint ki vannak kapcsolva. Ha a kiegészítéshez másik ügynököt vagy modellt szeretne használni, nyissa meg az **Eszközök > Beállítások > Szövegszerkesztő > MI-kiegészítés** lapot.

## Mit próbáltunk ki {#what-was-tried}

Apple-chipes macOS-en, a 6.0.0 egyik tesztverziójával, az IDE automatizálásán keresztül: a **Nézet > Csevegés** parancs megvan, és egy C#-fájl szerkesztője felkínálja a Csevegés kiegészítési forrását. Nem küldtem üzenetet és nem kértem javaslatot, ezért a lap minden egyéb tartalma a kiadási megjegyzésekből származik. A Windowst és a Linuxot nem próbáltuk ki.
