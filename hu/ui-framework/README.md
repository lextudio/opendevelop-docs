# Felhasználóifelület-keretrendszer

Az OpenAvalon ismerős WPF programozási modellt visz asztali, mobil- és böngészős célokra. Maga az OpenDevelop az OpenAvalonnal futtatja WPF-alapú IDE-jét Windowson, macOS-en és Linuxon. Az OpenAvalon-csomagok előzetes kiadások; kiadás tervezése előtt tesztelje az alkalmazását minden célplatformon.

[Fedezze fel az OpenAvalont](/hu/openavalon/), hogy megtudja, mit nyújt az egyes platformokon.

## Itt kezdje {#start-here}

1. [Az első OpenAvalon-program](first-program.md): készítsen egy kis programot, és futtassa a rendszerén.
2. [WPF- vagy Windows Forms-program áttelepítése](migrating.md): módosítson egy meglévő projektet lépésről lépésre.
3. [OpenAvalon](openavalon.md): mit nyújt, az XAML-fordítással, a mobil- és böngészős gazdákkal, a kisegítő lehetőségekkel és a nyomtatással együtt.
4. [Az OpenAvalon-csomagok használata](use-openavalon.md): adja hozzá a csomagforrást, és kapcsolja be az XAML-forrásgenerátort.

## Miből áll {#what-it-is-made-of}

Az OpenAvalon WPF- és Windows Forms-programokat futtat Windowson, macOS-en és Linuxon, WPF-programokat pedig iOS-en, Androidon és a böngészőben, WebAssemblyben. Egy program használhat WPF-et, Windows Formsot vagy mindkettőt. Az alattuk lévő grafikus motor Metallal, Vulkannal vagy Direct3D 12-vel, a böngészőben pedig WebGPU-val rajzol. A részeket általában nem maga választja ki: az `OpenAvalon.Sdk` hozza magával őket.

Az OpenAvalont a LeXtudio tartja karban, mint az OpenDevelopot. Saját kódja az [MIT-licencet](https://github.com/lextudio/openavalon/blob/main/LICENSE) használja; a [harmadik felek közleményei](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) felsorolják a benne lévő projekteket és licenceiket.

## Honnan származik {#where-it-comes-from}

Az OpenAvalon Wiesław Šoltés három nyílt forráskódú projektjének, a LibreWPF-nek, a LibreWinFormsnak és a ProGPU-nak a kódját egyesíti. Ezek MIT-licencűek, és hálásak vagyunk értük. A LeXtudio hozzáadja saját tervezési munkáját és javításait, átveszi az új munkát ezekből a projektekből, felajánlja nekik a módosításait, és egymáshoz illeszkedő csomagokat tesz közzé.

## Összehasonlítás a Microsoft WPF-jével és Windows Formsával {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Rendszerek | Windows | Windows, macOS és Linux |
| Állapot | Támogatott termék | Előzetes verzió |
| A .NET SDK része | Igen | Nem, a projektfájl nevezi meg az `OpenAvalon.Sdk` csomagot |
| Nyomtatás és kisegítő lehetőségek | Igen | Disztribúciónként és platformonként eltér; lásd: [OpenAvalon](openavalon.md) |

Az OpenDevelop mindkettővel működik. Új projektnél érdemes `OpenAvalon.Sdk` csomaggal kezdeni, akkor is, ha a program elsősorban Windowsra készül: ez működik a legjobban az OpenDevelopban. A projektsablonok benne vannak, a tervező nézet Windowson, macOS-en és Linuxon működik, és a program később a többi rendszeren is futtatható. A kezdéshez lásd: [Az első OpenAvalon-program](first-program.md).

Válassza a Microsoft verzióját, ha előzetes helyett támogatott termékre van szüksége. Az azt használó projekt tervező nézete csak Windowson érhető el.

## Segítség kérése {#getting-help}

Kérdéseket, ötleteket és hibajelentéseket egyaránt szívesen fogadunk [GitHub issue-ként az OpenDevelopban](https://github.com/lextudio/OpenDevelop/issues), akár az IDE-ről, akár az OpenAvalonról szólnak. Adja meg a csomag verzióját, az operációs rendszert és architektúrát, valamint egy kis programot, amely reprodukálja a problémát.
