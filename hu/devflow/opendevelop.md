# Az OpenDevelop automatizálása

Az OpenDevelop DevFlow-ügynököt futtat. Egy parancsfájl elindíthatja az IDE-t, megnyithat egy projektet, összeállíthatja, és beolvashatja az eredményt. Az OpenDevelop dokumentációja ezt használja a képernyőképek elkészítéséhez és annak ellenőrzéséhez, hogy a kézikönyvben megnevezett minden menüparancs és billentyűparancs létezik. A parancsfájlok a [dokumentáció tárházának](https://github.com/lextudio/opendevelop-docs) `tests` mappájában találhatók.

## Az IDE indítása parancsfájlhoz {#start-the-ide-for-a-script}

Indítsa el a programot a következő beállításokkal:

| Beállítás | Miért |
|---|---|
| `DEVFLOW_AGENT_PORT=<port>` környezeti változó | Az ügynök portja. Az alapértelmezés 9299. |
| `OD_TEST_MODE=1` környezeti változó | Kihagyja a nyitóképernyőt és az első futtatáskor feltett kérdéseket. |
| `-configdir:<folder>` argumentum | Új mappa a beállításoknak, hogy az Ön saját beállításait se olvassa, se módosítsa. |
| `-addindir:<folder>` argumentum | Egy további kiegészítőt tölt be egy mappából. Nem kötelező. |

Válasszon egy szabad portot, várja meg, amíg az ügynök válaszol a `GET /api/v1/agent/status` kérésre, majd várjon még néhány másodpercet: az indulás közben küldött kérés blokkolhatja az IDE-t.

## Az IDE műveletei {#actions-of-the-ide}

Az IDE több mint 500 egyéni műveletet kínál. A `GET /api/v1/invoke/actions` felsorolja őket. A nevük `od.` előtaggal kezdődik. Néhány, amelyet ezek a lapok használtak:

| Művelet | Mit tesz |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Megnyitja az Új projekt ablakot, illetve kitölti és elküldi. |
| `od.open-solution`, `od.open-file` | Megnyit egy megoldást vagy egy fájlt. |
| `od.build-solution` | Összeállít, és visszaadja a hibákat. |
| `od.run-project`, `od.run-output` | Futtatja az indítási projektet, és beolvassa a konzolkimenetét. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Hibakeresés. |
| `od.menu.describe-path` | Felsorolja egy AddIn-faútvonal, például a `/SharpDevelop/Workbench/MainMenu/Build` alatti menüelemeket. |
| `od.unit-test.tree`, `od.unit-test.run` | Az Egységtesztek panel. |
| `od.forms-designer.*`, `od.wpf-designer.*` | A vizuális tervezők működtetése. |

Egy műveletet a `POST /api/v1/invoke/actions/<name>` kéréssel és a `{"args":[...]}` törzzsel lehet meghívni. A válaszban ellenőrizze a `success` és a `returnValue` értéket; a hallgatás nem jelent sikert.

Az IDE ablak- és vezérlőfája a `GET /api/v1/ui/tree` címen érhető el. A határok az ablak tartalmához viszonyítva értendők. A menük és a többi előugró ablak külön, `PopupRoot` típusú csomópont. A `GET /api/v1/ui/screenshot?id=<id>` az azonosítója alapján készít képet egy ablakról. macOS-en csak a program saját ablakait mutatja, zárolt képernyő esetén pedig üres képek készülnek.

## A bérlet az IDE-ben {#the-lease-in-the-ide}

Az IDE ugyanúgy megköveteli a bérletet, mint bármely más ügynök: az Ön birtokában lévő bérlet nélkül küldött módosító kérés a „Another DevFlow session is driving this app” választ kapja, akkor is, ha senki más nem birtokolja. Lásd: [A HTTP API](http-api.md#lease). Az IDE csak akkor kapcsolja ki az ellenőrzést, ha `OD_TEST_MODE=1` beállítással indul; a dokumentáció parancsfájljai ezt használják, ezért sosem igényelnek bérletet. E változó nélkül előbb igényelje a bérletet.
