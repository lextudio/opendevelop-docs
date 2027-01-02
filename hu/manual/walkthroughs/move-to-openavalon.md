<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# WPF- vagy Windows Forms-program futtatása minden rendszeren

Vigyen át egy programot a Microsoft WPF vagy Windows Forms rendszeréről az OpenAvalonra. Sok programnál ez egyetlen sor.

Ez az IDE **WPF- vagy Windows Forms-program futtatása minden rendszeren** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. A program előkészítése {#prepare}

Készítsen commitot a munkájából, hogy visszatérhessen hozzá. A projektnek SDK-stílusúnak kell lennie, és a .NET 10 vagy a .NET 11 legyen a célja. A régebbi programot előbb Windowson frissítse, és ellenőrizze, hogy még működik-e. Ezután jelölje késznek ezt a lépést.

## 2. Egyetlen sor módosítása {#line}

Nyissa meg a megoldást. A „Projektek” panelen kattintson a jobb gombbal a projektre, és válassza a „Projektfájl szerkesztése” parancsot. Cserélje le az első sort erre, mást ne módosítson, és mentse a fájlt:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.247">
```

## 3. Összeállítás {#build}

Állítsa össze a megoldást (Ctrl+Shift+B). Az első összeállítás letölti az OpenAvalont. Az XAML és a kód változatlan marad. Ha az összeállítás hibát jelez, keresse meg az utolsó lépés útmutatójában. Ezután jelölje késznek ezt a lépést.

## 4. A terv megtekintése {#design}

Nyisson meg egy ablakot vagy űrlapot. A tervezőnézet macOS-en és Linuxon is megjeleníti. Ezután jelölje késznek ezt a lépést.

## 5. A program futtatása {#run}

Indítsa el a programot (F5), és próbáljon ki minden ablakot. Ha teheti, próbálja ki a programot egy második rendszeren is.

Gomb az IDE-ben: **Hibakeresés indítása**

## 6. Hogyan tovább {#more}

Az útmutató felsorolja, mi igényel több munkát, például a közvetlen Windows-hívások és más cégek vezérlői.

[Útmutató megnyitása](../../ui-framework/migrating.md)

## További információ {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
