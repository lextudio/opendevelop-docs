# Aplicações Android: compilar e executar no emulador

Esta página percorre uma pequena aplicação Android, desde o modelo até um emulador Android, primeiro com a linha de comandos e depois com **Depurar** no OpenDevelop. Para instalar o Android SDK e criar emuladores, consulte [Android SDK e emuladores](android.md).

![A aplicação do modelo em execução no emulador Android](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [A sua primeira aplicação móvel](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## O que precisa primeiro {#what-you-need-first}

- A **carga de trabalho Android** do .NET: `dotnet workload install android`.
- O Android SDK (consulte [Android SDK e emuladores](android.md)) com a plataforma de destino do modelo, e um emulador (AVD).
- Um **JDK 17**. As ferramentas de compilação rejeitam algumas outras versões; a máquina utilizada aqui tinha os JDK 8, 11, 17 e 25 instalados, e foi utilizado o 17.

## Criar e compilar a aplicação {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Isto falhou de início** com `error XA5207: Could not find android.jar for API level 37.0`. O modelo tem como destino o nível de API mais recente, e a compilação procurou o SDK em `~/Library/Developer/Xamarin/android-sdk-macosx`, não em `~/Library/Android/sdk`, onde o Android Studio e o Gestor do SDK do OpenDevelop o colocam. As compilações do próprio IDE encontram essa pasta (consulte [Qual o Android SDK utilizado](android.md#which-android-sdk-is-used)); na linha de comandos, instale a plataforma que a mensagem indica ou diga à compilação onde está o SDK:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Essa compilação demorou cerca de um minuto e criou `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` torna o APK instalável com um simples `adb install`; sem ela, uma compilação Debug espera a implementação rápida do IDE.

Arranque um emulador (**Ferramentas > Gestor de dispositivos** ou `emulator -avd NAME`; acrescente `-no-window` para um sem janela) e depois:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

O nome da atividade tem um hash gerado; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` mostra o seu. A aplicação mostrou "Hello, Android!".

## Executar a partir do OpenDevelop {#run-it-from-opendevelop}

1. Escolha **Ficheiro > Abrir** e selecione `AndroidApp.csproj`; o OpenDevelop cria um `AndroidApp.sln` junto dele.
2. Arranque o emulador. A escolha de dispositivo do projeto oferece **Automático** e cada dispositivo ou emulador ligado (aqui `emulator-5554`).
3. Escolha **Depurar > Executar** (F5). A saída **Depurar** disse "Connecting to Android debug adapter..." e depois "Connected to Android debug adapter", cerca de um minuto após o arranque, e a aplicação estava em execução no emulador.

## O que foi experimentado {#what-was-tried}

Em macOS (Apple silicon) com a carga de trabalho Android 37.2, um emulador Android 15 arm64 e o OpenDevelop 6.0: a compilação, instalação e execução pela linha de comandos e **Depurar > Executar**, que ligou o adaptador de depuração e executou a aplicação. A execução no IDE ocorreu depois da compilação pela linha de comandos acima, pelo que o painel **Depurar** não mostrou saída de compilação; **não** foi verificado se o IDE compila sozinho com a mesma definição de SDK. **Não experimentado:** pontos de interrupção numa aplicação Android, Hot Reload, dispositivos reais, compilações de lançamento e assinatura, Windows e Linux, aplicações MAUI Android.
