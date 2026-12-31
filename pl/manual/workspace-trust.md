# Dlaczego OpenDevelop pyta, czy ufasz folderowi

Gdy otwierasz rozwiązanie z folderu, którego jeszcze nie zna, OpenDevelop pyta, czy ufasz temu folderowi. Ta strona wyjaśnia dlaczego. Jak odpowiedzieć, opisuje [Twój pierwszy projekt](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Otwórz projekt, który już masz](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Otwarcie projektu może uruchomić jego kod {#opening-a-project-can-run-its-code}

Rozwiązanie to więcej niż tekst. Kilka rzeczy, które środowisko IDE z nim robi, wykonuje kod dostarczony z rozwiązaniem:

| Praca | Uruchamia kod z folderu, ponieważ |
|---|---|
| Przywracanie i budowanie | MSBuild wykonuje cele i zadania wskazane przez pliki projektu |
| Analiza kodu | Analizatory i generatory źródeł Roslyn są ładowane do środowiska IDE |
| Uruchamianie, debugowanie i testowanie | Program i jego testy są uruchamiane |
| Projektanci | Widok projektu ładuje zestawy projektu i wykonuje konstruktory jego kontrolek |
| Usługi językowe | Uzupełnianie i błędy wymagają odwołań, co uruchamia hosty językowe |
| Terminal | W folderze uruchamia się powłoka |

Folder z nieznanego źródła może więc zrobić na Twoim komputerze cokolwiek, gdy tylko któraś z tych rzeczy się rozpocznie.

## Tryb ograniczony {#restricted-mode}

Jeśli nie ufasz folderowi, OpenDevelop otwiera rozwiązanie w trybie ograniczonym. Żadna z powyższych prac się nie wykonuje: możesz czytać i edytować pliki, tylko z kolorami z gramatyki, a nic nie jest budowane ani uruchamiane. Terminal mówi o tym na pasku stanu. **Przywróć pakiety** i **Uruchom bez debugera** też sprawdzają zaufanie.

Decyzja o zaufaniu obejmuje folder i wszystko pod nim. OpenDevelop nie pozwala zaufać całemu dyskowi ani folderowi użytkownika, ponieważ obejmowałoby to o wiele za dużo.
