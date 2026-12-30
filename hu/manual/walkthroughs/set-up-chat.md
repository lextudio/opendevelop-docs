<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# A Csevegés beállítása

Kapcsolja össze a Codexet, a Claude Code-ot vagy az OpenCode-ot a Csevegés ablakkal.

Ez az IDE **A Csevegés beállítása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.

## 1. Telepítsen egy parancssori eszközt {#install}

A Csevegés egy Ön által telepített eszközzel működik. Egy is elég. Ha a számítógépen van Node.js, nyissa meg a „Terminál” panelt, és futtassa a választott sort.

Codex:

```bash
npm install -g @openai/codex
```

Claude Code:

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode:

```bash
npm install -g opencode-ai
```

## 2. Bejelentkezés {#sign-in}

Futtassa az eszközéhez tartozó sort a „Terminál” panelen, és válaszoljon a kérdéseire:

```bash
codex login
claude auth login
opencode auth login
```

Amit elküld, az eszköz szolgáltatásához kerül, annak feltételei szerint.

## 3. Válassza ki az eszközt a Csevegésben {#open}

Nyissa meg a Csevegés ablakot, és válassza ki az eszközét az ügynökök listájából. Ha azt írja, hogy „nincs telepítve”, indítsa újra az OpenDevelopot, hogy megtalálja az új eszközt.

Gomb az IDE-ben: **Csevegés megnyitása**

## 4. Kérdezzen valamit {#ask}

Nyisson meg egy megoldást, írjon be egy kérdést, például „Mit csinál ez a projekt?”, és nyomja le a Ctrl+Enter billentyűkombinációt. Ha az ügynök fájlokat akar módosítani vagy parancsot futtatni, engedélyt kérhet Öntől.

## 5. Egészíttesse ki vele a kódot {#complete}

Egy szerkesztőben az Alt+\\ lenyomásával kérhet javaslatot, a Tab billentyűvel pedig elfogadhatja. Az ehhez használt ügynök és modell az Eszközök > Beállítások > Szövegszerkesztő > MI-kiegészítés helyen található.

## További információ {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
