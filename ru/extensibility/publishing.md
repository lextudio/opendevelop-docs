# Упаковка и публикация

Расширения публикуются в виде файлов `.odaddin` в GitHub Releases. Регистрации и централизованного одобрения нет.

Расширениям нужна OpenDevelop 6.0.0 или новее, поэтому укажите это в README и заметках о выпуске.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an add-in](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Создайте пакет {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Результат — `bin/odaddin/<project name>.odaddin`. Версия записывается в манифест автоматически. Она должна быть [семантической версией](https://semver.org/), например `1.2.3` или `1.2.3-rc.1`.

Чтобы проверить пакет, выберите **Установить из архива** в Менеджере плагинов.

## Опубликуйте {#publish-it}

Создайте выпуск в **открытом** репозитории GitHub. Его тег — это `v`, за которым следует версия пакета:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Тег и версия в пакете должны совпадать. Иначе OpenDevelop его не установит.
- Сохраняйте одно и то же имя файла в каждом выпуске. По нему OpenDevelop распознаёт расширение.
- Один выпуск может содержать несколько расширений. Тогда они имеют общую с ним версию.
- Помечайте тестовые версии как предварительные выпуски. Окончательный выпуск OpenDevelop показывает их, только когда в Менеджере плагинов отмечено **Показывать нестабильные версии**.

## Как пользователи его устанавливают {#how-users-install-it}

Пользователи добавляют ваш репозиторий в виде `owner/repo` в разделе **Инструменты > Параметры > Плагины > Доверенные репозитории**. После этого Менеджер плагинов предлагает ваши расширения и их обновления. Объясните пользователям, почему вам можно доверять, потому что расширение выполняется со всеми их правами, даже в отдельном процессе.

## Другие способы публикации {#other-ways-to-publish}

Полезные расширения под лицензией MIT можно предложить в [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), который доверен по умолчанию. Предложите расширение через задачу «New add-in proposal» в [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Одобрение не гарантируется. [Руководство для участников OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) сравнивает варианты.
