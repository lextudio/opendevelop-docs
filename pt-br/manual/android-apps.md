# Aplicativos para Android: compilar e executar no emulador

Esta página percorre um pequeno aplicativo para Android, do modelo até um emulador de Android, primeiro pela linha de comando e depois com **Depurar** no OpenDevelop. Para instalar o SDK do Android e criar emuladores, consulte [SDK do Android e emuladores](android.md).

![O aplicativo do modelo em execução no emulador do Android](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Seu primeiro aplicativo móvel](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Do que você precisa primeiro {#what-you-need-first}

- A **carga de trabalho Android** do .NET: `dotnet workload install android`.
- O SDK do Android (consulte [SDK do Android e emuladores](android.md)) com a plataforma a que o modelo se destina e um emulador (AVD).
- Um **JDK 17**. As ferramentas de compilação rejeitam algumas outras versões; a máquina usada aqui tinha os JDK 8, 11, 17 e 25 instalados, e o 17 foi usado.

## Criar e compilar o aplicativo {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Isso falhou na primeira vez** com `error XA5207: Could not find android.jar for API level 37.0`. O modelo se destina ao nível de API mais novo, e a compilação procurou o SDK em `~/Library/Developer/Xamarin/android-sdk-macosx`, não em `~/Library/Android/sdk`, onde o Android Studio e o Gerenciador do SDK do OpenDevelop o colocam. As compilações do próprio IDE encontram essa pasta (consulte [Qual SDK do Android é usado](android.md#which-android-sdk-is-used)); na linha de comando, instale a plataforma que a mensagem cita ou informe à compilação onde o SDK está:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Essa compilação levou cerca de um minuto e gerou `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` torna o APK instalável com um simples `adb install`; sem ele, um build Debug espera a implantação rápida do IDE.

Inicie um emulador (**Ferramentas > Gerenciador de Dispositivos...** ou `emulator -avd NAME`; adicione `-no-window` para um sem janela) e depois:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

O nome da atividade tem um hash gerado; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` mostra o seu. O aplicativo mostrou "Hello, Android!".

## Executá-lo no OpenDevelop {#run-it-from-opendevelop}

1. Escolha **Arquivo > Abrir** e selecione `AndroidApp.csproj`; o OpenDevelop cria um `AndroidApp.sln` ao lado dele.
2. Inicie o emulador. A escolha de dispositivo do projeto oferece **Automático** e cada dispositivo ou emulador conectado (aqui, `emulator-5554`).
3. Escolha **Depurar > Executar** (F5). A saída **Depurar** disse "Connecting to Android debug adapter..." e depois "Connected to Android debug adapter", cerca de um minuto após o início, e o aplicativo estava em execução no emulador.

## O que foi testado {#what-was-tried}

No macOS (Apple silicon) com a carga de trabalho Android 37.2, um emulador Android 15 arm64 e o OpenDevelop 6.0: a compilação, a instalação e a inicialização pela linha de comando, e **Depurar > Executar**, que conectou o adaptador de depuração e executou o aplicativo. A execução no IDE aconteceu depois da compilação pela linha de comando acima, portanto o painel **Depurar** não mostrou saída de compilação; **não** foi verificado se o IDE compila sozinho com a mesma configuração de SDK. **Não testado:** pontos de interrupção em um aplicativo para Android, Hot Reload, dispositivos reais, builds de lançamento e assinatura, Windows e Linux, aplicativos MAUI para Android.
