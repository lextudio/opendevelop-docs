# Dodatki

Dodatki dodają do OpenDevelop funkcje, takie jak projektant lub język. OpenDevelop ma ich wiele w zestawie. **Menedżer dodatków** instaluje kolejne, a także potrafi je aktualizować i usuwać.

Otwórz go poleceniem **Narzędzia > Menedżer dodatków**.

![Menedżer dodatków](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Opublikuj dodatek](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Listy {#the-lists}

Menedżer ma trzy listy:

- **Zainstalowane** pokazuje dodatki, które zostały przez Ciebie zainstalowane. Zaznacz **Pokaż preinstalowane dodatki**, aby zobaczyć także te dostarczane z OpenDevelop.
- **Dostępne** pokazuje dodatki, które można zainstalować.
- **Aktualizacje** pokazuje nowsze wersje posiadanych dodatków.

Pisz w polu **Szukaj**, aby zawęzić listę.

## Instalowanie dodatku {#install-an-addin}

Zaznacz dodatek na liście **Dostępne** i wybierz **Zainstaluj**. Aby zainstalować dodatek z pliku, wybierz **Zainstaluj z archiwum** i wskaż plik `.odaddin` lub `.addin`. Gdy otworzysz plik `.odaddin` poleceniem **Plik > Otwórz > Plik**, OpenDevelop także zapyta, czy go zainstalować; tego nie wypróbowałem. Zmiana zaczyna działać po ponownym uruchomieniu OpenDevelop. Dodatek wyłącza się poleceniem **Wyłącz**, a usuwa poleceniem **Odinstaluj**.

## Skąd pochodzą dodatki {#where-addins-come-from}

Menedżer wymienia dodatki wydane w GitHub przez repozytoria, którym ufasz. OpenDevelop 6.0 na początku ufa `lextudio/opendevelop-addins`. Inne dodaj w obszarze **Narzędzia > Opcje > Dodatki > Zaufane repozytoria** w postaci `owner/repository`. **Narzędzia > Opcje > Dodatki > Ogólne** zawiera opcję automatycznego sprawdzania aktualizacji.

Dodatek działa wewnątrz OpenDevelop ze wszystkimi Twoimi uprawnieniami, więc może zrobić wszystko to, co Ty. Ufaj tylko repozytoriom, których autorów znasz.

Dodatek, który nie obsługuje Twojego systemu, jest odrzucany przy instalacji z komunikatem wymieniającym obsługiwane systemy.

## Dodatki z repozytorium opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Repozytorium `lextudio/opendevelop-addins` publikuje dodatki, które nie są dostarczane w pakiecie OpenDevelop, takie jak klient HTTP, profiler, pokrycie kodu, projekty C++ i Workflow Designer. Są mniej stabilne i mają mniejsze wsparcie niż dodatki dostarczane z OpenDevelop. Strona [Dodatkowe dodatki (wersja zapoznawcza)](extra-addins.md) je wymienia i opisuje, co zaobserwowano podczas ich wypróbowywania.

## Napisz własny {#write-your-own}

Zobacz [przewodnik po rozszerzalności](../extensibility/README.md).
