# Git

OpenDevelop visar Git-status för dina filer. Det har också två vyer för en lagringsplats:

- **[Git-ändringar](#stage-and-commit)** stagear och committar dina ändringar.
- **[Git Workbench](#git-workbench)** visar grafen över alla commits och arbetar med grenar, taggar och stash-poster.

De använder `git` på din dator, med dina inställningar, din inloggning och dina hookar. Om OpenDevelop inte hittar det, [ange dess sökväg](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Spara versioner med Git](walkthroughs/use-git.md), [Merga grenar i Git](walkthroughs/git-branches.md), [Arbeta med GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Vad panelen Projekt visar {#what-the-projects-pad-shows}

När en lösnings mapp är en Git-lagringsplats har en fil som du har ändrat en liten markering på sin ikon i panelen **Projekt**.

![En ändrad fil markerad i panelen Projekt](../../manual/images/git.png)

## Ändrade rader i redigeraren {#changed-lines-in-the-editor}

I en fil som Git spårar markerar en list i marginalen till vänster om koden de rader som skiljer sig från den senaste commiten:

| Färg | Betydelse |
|---|---|
| Grön | Rader som du har lagt till |
| Blå | Rader som du har ändrat, och raden ovanför rader som du har tagit bort |
| Gul | Rader som du har ändrat sedan du senast sparade filen |

En tillagd rad intill en ändrad rad markeras blå, som en del av ändringen. Listerna visas även för en fil som inte ingår i den öppna lösningen.

Att peka på en list är tänkt att visa den committade versionen av raderna i ett popupfönster; detta har inte provats.

## Kommandon {#commands}

Högerklicka på en lösning, ett projekt, en mapp eller en fil i panelen **Projekt**. Dessa kommandon finns längst ned på menyn:

| För att göra detta | Kommando | Vad som öppnas |
|---|---|---|
| Committa dina ändringar | **Git Commit** | **Git-ändringar** |
| Se vad som har ändrats | **Git Diff** | [Jämförelsen](#compare-a-file) för en fil, eller **Git-ändringar** för en mapp |
| Läsa historiken | **Git Show Log** | Loggen i panelen **Utdata** |
| Se lagringsplatsens graf | **Visa i Git Workbench** | **Git Workbench** |

## Stagea och committa {#stage-and-commit}

Öppna **Visa > Git-ändringar**. Panelen ligger till höger.

Från 6.0.1 väljer du **Skapa Git-lagringsplats** i panelen om lösningen eller den öppna mappen inte finns i en Git-lagringsplats. Det skapar lagringsplatsen i den mappen, lägger till en `.gitignore` för .NET om det inte finns någon och checkar inte in något. Den första grenen får det namn som din Git-inställning `init.defaultBranch` anger. Arbetsytan måste vara [betrodd](first-project.md#open-a-project-you-already-have).

1. Peka på en fil i **Inte stageade** och välj **Stagea**, eller **Stagea alla** ovanför listan.
2. Skriv commit-meddelandet.
3. Välj **Committa**, eller tryck på Ctrl+Retur i meddelandet.

För att rätta den senaste commiten markerar du först **Amend**. Om meddelandet är tomt fyller OpenDevelop i det från den senaste commiten.

**Kasta ändringar** kastar bort det som inte är stageat. OpenDevelop frågar dig två gånger. Nya filer tas bort. Det går inte att ångra.

Knapparna överst hämtar (fetch), gör pull, push och stash. Ett tal på **Pull** eller **Push** anger hur många commits som väntar.

Från 6.0.1 visar panelen efter en incheckning dess hash och ämnesrad. I en lagringsplats utan fjärrlagringsplats är **Fetch**, **Pull** och **Push** nedtonade.

En fil visas i listan så snart du sparar, skapar, tar bort eller byter namn på den i OpenDevelop.

## Jämför en fil {#compare-a-file}

Dubbelklicka på en fil i **Git-ändringar** eller i detaljerna för en commit. En flik visar hela filen före och efter, sida vid sida. Alt+nedpil och Alt+uppil går till nästa och föregående ändring.

![Git-ändringar till höger och jämförelsen av Program.cs](../../manual/images/git-changes.png)

För ändringar som inte är committade behöver du inte ta hela filen:

- **En ändring:** använd knapparna mellan de två sidorna för att stagea, avstagea eller kasta den.
- **Några rader:** markera dem, högerklicka och välj **Stagea markerade rader**, **Avstagea markerade rader** eller **Kasta markerade rader**.

En fil som inte är UTF-8-text kan bara stageas i sin helhet.

## Git Workbench {#git-workbench}

Öppna **Visa > Git Workbench**. En flik visar de 300 nyaste commiterna med sina grenar, taggar och stash-poster. **Läs in fler** hämtar äldre.

![Grafen för en liten lagringsplats i Git Workbench](../../manual/images/git-workbench.png)

| För att göra detta | Så här |
|---|---|
| Se en commit och dess filer | Markera den |
| Jämföra två commits | Markera båda |
| Hitta en commit | Skriv ett meddelande, en författare, en gren, en tagg eller en hash i **Sök commits** och tryck på Retur. Sökningen görs bara bland de inlästa commiterna |
| Visa en gren, eller dölja remote-grenarna | Använd listan över grenar och **Visa remote-grenar** i verktygsfältet |
| Skapa en gren eller tagg, cherry-pick, revert, checka ut eller återställa | Högerklicka på en commit |
| Checka ut, slå samman, rebasa, pusha, byta namn på eller ta bort en gren | Högerklicka på dess namn i grafen. Ett dubbelklick checkar ut den |
| Tillämpa eller ta bort en stash-post | Högerklicka på den |

Innan ett kommando förlorar arbete, skriver om commits eller ändrar en remote frågar OpenDevelop dig.

Om en öppen fil har text som du inte har sparat frågar en utcheckning och en hård återställning först. **Avbryt** behåller texten.

Om lagringsplatsen har undermoduler väljer du en av dem i listan över lagringsplatser.

### Se vilka taggar som är pushade {#see-which-tags-are-pushed}

| Grafen visar | Taggen |
|---|---|
| `v1.0 \| origin` | Finns på remoten `origin` |
| `v1.0 \| ↑` | Finns inte på någon remote |
| `v1.0 \| origin ≠` | Ligger på en annan commit på `origin` |
| `v1.0` | Okänt. Välj **Uppdatera** för att fråga remoten |

När du pushar en gren erbjuder OpenDevelop de taggar som remoten inte har, men markerar dem inte: en tagg kan starta en utgivning. För att pusha eller ta bort en enskild tagg högerklickar du på den.

## Lösa konflikter {#resolve-conflicts}

När en sammanslagning, rebase, cherry-pick eller revert stannar vid en konflikt öppnas **Git-ändringar** och visar **Fortsätt** och **Avbryt åtgärden**.

1. Dubbelklicka på en fil med en konflikt. De två sidorna finns överst, och resultatet nedanför.
2. För varje konflikt väljer du **Vänster**, **Höger** eller **Båda** till vänster om resultatet, eller redigerar resultatet. Alt+nedpil går till nästa konflikt, Alt+uppil till föregående.
3. När **Återstående konflikter** är 0 väljer du **Markera som löst**. Det sparar filen, stagear den och stänger fliken.
4. När alla filer är lösta väljer du **Fortsätt** i **Git-ändringar**. Efter en sammanslagning skapar det merge-commiten.

![Tre konflikter i Plant.cs, med Vänster, Höger och Båda bredvid var och en](../../manual/images/git-merge.png)

För att ta en sida av en hel fil högerklickar du på den i **Git-ändringar** och väljer **Använd en sida**. Det är också sättet för bilder och för en fil som den ena sidan har tagit bort.

**Avbryt åtgärden** går tillbaka till läget före. Konflikterna som du har löst går förlorade.

## Inställningar {#options}

Under **Verktyg > Inställningar > Git AddIn**:

| Alternativ | Standard |
|---|---|
| **Lägg automatiskt till nya filer i Git** | På |
| **Ta automatiskt bort borttagna filer från Git** | På |
| **Sökväg till git (tomt: hitta den)** | Tom |
| **Git Workbench: antal commits att läsa in åt gången** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | På |

## Begränsningar {#limits}

- I en mapp som du inte [litar på](workspace-trust.md) kan du titta på lagringsplatsen men inte ändra den: `git` kan starta program som lagringsplatsen namnger.
- Det finns ingen interaktiv rebase, och du kan inte lägga till eller redigera remotes.
- Även [webbversionen](web.md) har dessa vyer, för lagringsplatser på GitHub. Den har [inga hookar, ingen SSH och ingen Git LFS](web.md#git).

Utvecklarna provade dessa vyer på Windows och macOS, och fliken som [löser konflikter](#resolve-conflicts) endast på Windows. Jag har inte provat dem.

## Annat Git-arbete {#other-git-work}

För allt annat öppnar du panelen **Terminal** och använder `git` där. **Git Workbench** visar resultatet av sig självt. Terminalen startar i projektets mapp om du högerklickar på projektet och väljer **Öppna i terminal**.

För att klona en lagringsplats på GitHub, se [GitHub](github.md).
