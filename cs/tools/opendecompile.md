# OpenDecompile {#opendecompile}

OpenDecompile otevírá sestavení .NET a zobrazuje je jako C#. Je to doplněk dekompilátoru z OpenDevelopu samostatně, bez IDE. Nejdřív si přečtěte, v jakém je stavu, na stránce [Samostatné nástroje](README.md): byl sestaven a vyzkoušen jen v macOS na čipu Apple a zatím nic nelze stáhnout. Ikona pochází z [Project Roma](https://github.com/lextudio/project-roma), který má licenci MIT.

## Co můžete dělat {#what-you-can-do}

- Otevřete sestavení a procházejte ho v panelu **Sestavení**.
- Prohledávejte ho v panelu **Hledat** a v panelu **Analyzovat** zjistěte, kde se něco používá.
- Čtěte dekompilovaný kód v editoru.
- Používejte nabídky **Soubor**, **Zobrazení** a **Okno** dekompilátoru.
- Zvolte jazyk rozhraní. Řídí se systémem, jako v IDE, a má stejné jazyky.

Funguje jako ILSpy: sestavení jsou strom ve vlastním panelu. V IDE jsou to místo toho projekty, ale funkce jsou stejné. Popisuje je stránka [OpenDevelop jako náhrada za ILSpy](../manual/ilspy.md).

## Co nemá {#what-it-does-not-have}

Nejsou tu projekty, sestavování ani ladicí program. Textový editor slouží jen k zobrazení kódu.

## Nevyzkoušeno {#not-tried}

- Windows a Linux.
- Všechno, co [tato stránka](../manual/ilspy.md#not-tried) uvádí jako nevyzkoušené.
