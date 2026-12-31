<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Otwórz projekt, który już masz

Otwórz rozwiązanie lub folder z innego edytora, a potem zbuduj i uruchom program.

To jest przewodnik **Otwórz projekt, który już masz** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Otwórz go {#open}

Wybierz rozwiązanie (.sln lub .slnx) albo plik projektu. OpenDevelop obsługuje projekty w stylu SDK: ich pierwszy wiersz podaje Sdk. Starsze projekty trzeba najpierw przekonwertować.

Przycisk w środowisku IDE: **Otwórz projekt/rozwiązanie**

## 2. Zdecyduj, czy mu ufasz {#trust}

Budowanie projektu może uruchomić kod z jego folderu, dlatego OpenDevelop najpierw pyta. Wybierz „Zaufaj folderowi”, jeśli wiesz, skąd pochodzi kod. W trybie ograniczonym możesz czytać i edytować, ale nie budować ani uruchamiać. Decyzję zmienisz w Narzędzia > Zaufanie obszaru roboczego. Następnie oznacz ten krok jako wykonany.

## 3. Zbuduj go {#build}

Naciśnij F8. Jeśli coś jest nie tak, zobaczysz to w panelu „Lista błędów”; kliknij pozycję dwukrotnie, aby przejść do tego miejsca. Jeśli brakuje .NET SDK lub jest niewłaściwy, wybierz inny w Narzędzia > Opcje > .NET SDK. Następnie oznacz ten krok jako wykonany.

## 4. Uruchom go {#run}

Jeśli rozwiązanie zawiera kilka programów, kliknij prawym przyciskiem myszy w panelu „Projekty” ten, który ma się uruchamiać, i wybierz „Ustaw jako projekt startowy”. Potem naciśnij F5.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## 5. Albo otwórz folder {#folder}

Plik > Otwórz > Otwórz folder otwiera folder bez rozwiązania, tak jak w innych edytorach. Panel „Projekty” pokazuje jego pliki, a program Node.js lub stronę internetową z .vscode/launch.json można uruchomić. Następnie oznacz ten krok jako wykonany.

## 6. Co dalej {#more}

Podręcznik mówi więcej o rozwiązaniach, folderach i starszych projektach.

[Otwórz podręcznik](../projects.md)

## Więcej informacji {#read-more}

- [Twój pierwszy projekt](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
