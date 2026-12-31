# Pakowanie i publikowanie

Rozszerzenia publikuje się jako pliki `.odaddin` w GitHub Releases. Nie ma rejestracji ani centralnego zatwierdzania.

Rozszerzenia wymagają OpenDevelop 6.0.0 lub nowszego, więc napisz o tym w pliku README i informacjach o wydaniu.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Opublikuj dodatek](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Tworzenie pakietu {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Wynikiem jest `bin/odaddin/<project name>.odaddin`. Wersja jest zapisywana w manifeście automatycznie. Musi to być [wersja semantyczna](https://semver.org/), taka jak `1.2.3` lub `1.2.3-rc.1`.

Aby przetestować pakiet, w Menedżerze dodatków wybierz polecenie **Zainstaluj z archiwum...**.

## Publikowanie {#publish-it}

Utwórz wydanie w **publicznym** repozytorium GitHub. Jego tag to `v`, po którym następuje wersja pakietu:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Tag i wersja w pakiecie muszą się zgadzać. W przeciwnym razie OpenDevelop go nie zainstaluje.
- Zachowuj tę samą nazwę pliku w każdym wydaniu. OpenDevelop używa jej do rozpoznawania rozszerzenia.
- Jedno wydanie może zawierać kilka rozszerzeń. Mają wtedy wspólną wersję.
- Wersje testowe oznaczaj jako wersje wstępne. Ostateczne wydanie OpenDevelop pokazuje je tylko wtedy, gdy w Menedżerze dodatków zaznaczono **Pokaż wersje wstępne**.

## Jak użytkownicy je instalują {#how-users-install-it}

Użytkownicy dodają Twoje repozytorium w postaci `owner/repo` w obszarze **Narzędzia > Opcje > Dodatki > Zaufane repozytoria**. Następnie Menedżer dodatków oferuje Twoje rozszerzenia i ich aktualizacje. Wyjaśnij użytkownikom, dlaczego mogą Ci ufać, ponieważ rozszerzenie działa ze wszystkimi ich uprawnieniami, nawet we własnym procesie.

## Inne sposoby publikowania {#other-ways-to-publish}

Przydatne rozszerzenia na licencji MIT można zaproponować do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), któremu ufa się domyślnie. Zaproponuj je, tworząc zgłoszenie „New add-in proposal” w [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Zatwierdzenie nie jest gwarantowane. [Przewodnik dla współtwórców OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) porównuje możliwości.
