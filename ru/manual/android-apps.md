# Приложения для Android: сборка и запуск в эмуляторе

На этой странице небольшое приложение Android проходит путь от шаблона до эмулятора Android: сначала через командную строку, а затем с помощью **отладки** в OpenDevelop. Об установке Android SDK и создании эмуляторов см. [Android SDK и эмуляторы](android.md).

![Приложение из шаблона, запущенное в эмуляторе Android](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Чтобы выполнять шаги в самой IDE, используйте пошаговое руководство: [Ваше первое мобильное приложение](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Что нужно сначала {#what-you-need-first}

- **Рабочая нагрузка .NET Android**: `dotnet workload install android`.
- Android SDK (см. [Android SDK и эмуляторы](android.md)) с платформой, на которую нацелен шаблон, и эмулятор (AVD).
- **JDK 17**. Некоторые другие версии средства сборки отклоняют; на использованном компьютере были установлены JDK 8, 11, 17 и 25, и применялась 17.

## Создайте и соберите приложение {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Сначала это не удалось** с ошибкой `error XA5207: Could not find android.jar for API level 37.0`. Шаблон нацелен на новейший уровень API, а сборка искала SDK в `~/Library/Developer/Xamarin/android-sdk-macosx`, а не в `~/Library/Android/sdk`, куда его помещают Android Studio и Диспетчер Android SDK в OpenDevelop. Собственные сборки IDE находят эту папку (см. [Какой Android SDK используется](android.md#which-android-sdk-is-used)); в командной строке либо установите платформу, названную в сообщении, либо укажите сборке, где находится SDK:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Эта сборка заняла около минуты и создала `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` делает APK пригодным для установки обычной командой `adb install`; без него отладочная сборка рассчитывает на быстрое развёртывание из IDE.

Запустите эмулятор (**Инструменты > Диспетчер устройств** или `emulator -avd NAME`; добавьте `-no-window`, чтобы он был без окна), затем:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Имя активности содержит сгенерированный хеш; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` выведет ваше. Приложение показало «Hello, Android!».

## Запустите его из OpenDevelop {#run-it-from-opendevelop}

1. Выберите **Файл > Открыть** и укажите `AndroidApp.csproj`; OpenDevelop создаст рядом `AndroidApp.sln`.
2. Запустите эмулятор. В выборе устройства для проекта есть **Автоматически** и все подключённые устройства и эмуляторы (здесь `emulator-5554`).
3. Выберите **Отладка > Запустить** (F5). В выводе **Отладка** примерно через минуту после запуска появилось «Connecting to Android debug adapter...», а затем «Connected to Android debug adapter», и приложение работало в эмуляторе.

## Что было проверено {#what-was-tried}

В macOS (Apple silicon) с рабочей нагрузкой Android 37.2, эмулятором Android 15 на arm64 и OpenDevelop 6.0: сборка из командной строки, установка и запуск, а также **Отладка > Запустить**, при которой подключился адаптер отладки и приложение запустилось. Запуск из IDE происходил после описанной сборки из командной строки, поэтому на панели **Отладка** не было вывода сборки; собирает ли IDE с той же настройкой SDK сама, **не** проверялось. **Не проверялось:** точки останова в приложении Android, Hot Reload, реальные устройства, релизные сборки и подписывание, Windows и Linux, приложения MAUI для Android.
