# Aplicações iOS: compilar e executar no Simulador

Esta página percorre uma pequena aplicação iOS, desde o modelo até ao Simulador de iOS, primeiro com a linha de comandos e depois com **Depurar** no OpenDevelop. Precisa de um Mac: as ferramentas iOS utilizam o Xcode.

![A aplicação do modelo em execução no Simulador de iOS](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [A sua primeira aplicação móvel](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## O que precisa primeiro {#what-you-need-first}

- Um Mac com o **Xcode** instalado e aberto uma vez, para que tenha aceitado a licença e instalado os simuladores.
- A **carga de trabalho iOS** do .NET: `dotnet workload install ios`. Verifique com `dotnet workload list`.
- O OpenDevelop não precisa de uma identidade de assinatura nem de uma conta Apple para o Simulador. Um dispositivo real precisa: consulte [Depurar num iPhone ou iPad](#debug-on-an-iphone-or-ipad).

## Criar e compilar a aplicação {#create-and-build-the-app}

Num terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

A primeira compilação demorou cerca de um minuto. Mostrou um aviso, de que o ficheiro de definições da Xamarin `Settings.plist` está obsoleto; a compilação teve êxito na mesma. A aplicação está em `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Num Mac Intel utilize `iossimulator-x64`.

Para a colocar num Simulador à mão:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

A aplicação mostrou "Hello, iOS!".

## Executar a partir do OpenDevelop {#run-it-from-opendevelop}

1. Escolha **Ficheiro > Abrir** e selecione `IosApp.csproj`. O OpenDevelop cria um `IosApp.sln` junto dele.
2. Em **Depurar > iOS Simulator**, as escolhas são **Automático** e cada simulador que o `xcrun simctl` apresenta, cada um com a respetiva versão do iOS. O que está arrancado tem um ponto. Escolha um, ou deixe **Automático**.
3. Escolha **Depurar > Executar** (F5). A saída **Depurar** mostra a compilação, depois "Installing on iPhone 17 (iOS 27.2)..." e a aplicação arranca no Simulador com o depurador anexado.

**Tenha paciência da primeira vez.** Com **Automático**, o OpenDevelop escolheu um iPhone 17 com iOS 27.2 que nunca tinha sido arrancado. A fase de instalação demorou cerca de cinco minutos antes de a aplicação aparecer, e a saída **Depurar** não mostrou nada de novo entretanto. Um simulador que já tinha sido arrancado e uma segunda execução foram muito mais rápidos: só a compilação demorou sete segundos. Se a espera o preocupar, arranque o simulador uma vez você mesmo (`xcrun simctl boot ...` e `xcrun simctl bootstatus ... -b`) antes da primeira execução.

## Depurar num iPhone ou iPad {#debug-on-an-iphone-or-ipad}

Aí, a aplicação não é um processo do seu Mac, pelo que o depurador não se lhe pode anexar de fora. O OpenDevelop coloca um pequeno agente (`SharpDbg.IosAgent`) na aplicação. O agente é executado dentro da aplicação e comunica com o IDE pelo cabo USB, ou por Wi-Fi.

**O que precisa.**

- Tudo o que está acima, e o dispositivo emparelhado com o Mac. Ligue-o com um cabo USB, ou tenha-o na mesma rede do Mac.
- Uma conta Apple com a qual o Xcode tenha sessão iniciada. Uma gratuita basta para experimentar a sua aplicação: consulte [Assinar a aplicação](#sign-the-app).

**Passos.**

1. Em **Depurar > Dispositivo iOS**, ou na lista pendente junto a **Executar** na barra de ferramentas, os dispositivos emparelhados que o `devicectl` conhece são apresentados junto aos simuladores. Um ponto assinala um que pode ser contactado, por cabo ou por Wi-Fi. Escolha o seu dispositivo. A escolha é armazenada com o projeto. Se a aplicação ainda não tiver um perfil de aprovisionamento válido para o dispositivo, o OpenDevelop pergunta [como a assinar](#sign-the-app) quando prime F5.
2. Prima F5. O OpenDevelop compila a aplicação para `ios-arm64` com o agente lá dentro, para que o SDK iOS assine ambos. Arranca a aplicação com o `devicectl` e liga-se ao agente. Com um cabo ligado, utiliza o cabo. A saída da aplicação aparece no painel **Depurar**.
3. Defina pontos de interrupção, execute passo a passo e veja variáveis. **Depurar > Parar processo** termina a aplicação no dispositivo.

**Convém saber.**

- **O iOS termina uma aplicação que demore cerca de 20 segundos a arrancar,** e o tempo num ponto de interrupção conta. Quando parei em `FinishedLaunching` durante mais do que isso, a aplicação desapareceu e a sessão de depuração terminou. Após o arranque não há esse limite: mantive a aplicação num ponto de interrupção num temporizador durante 40 segundos e ela continuou.
- **Automático** significa sempre um simulador. Um dispositivo que escolheu e que não está ligado é um erro. O OpenDevelop nunca escolhe outro por si.
- A aplicação aguarda até 15 segundos pela ligação do IDE, porque o iOS termina uma aplicação que demore demasiado a arrancar.
- Por Wi-Fi, o depurador utiliza o túnel encriptado que o macOS mantém entre o Mac e um dispositivo emparelhado. A porta de depuração não está aberta a outros na rede.
- Anexar a uma aplicação já em execução no dispositivo não é suportado.
- Se F5, logo após abrir a solução, falhar com `NETSDK1047`, prima novamente. Aconteceu-me uma vez.

**O que funciona e o que não funciona.** Experimentei isto num iPad Pro (10,5 polegadas) com iOS 17.7 por USB, a partir de um Mac com Apple silicon e Xcode 27.2, numa versão de desenvolvimento.

| Funciona | Não funciona num dispositivo |
|---|---|
| Pontos de interrupção, também um que adicione enquanto a aplicação está em execução, pontos de interrupção em funções e uma mensagem de registo num ponto de interrupção | Um novo valor na janela **Variáveis locais** |
| Passar por cima, entrar e sair, e **Interromper** | Definir a próxima instrução |
| Variáveis locais, os membros de um objeto, Automáticas e valores no editor | Memória, Registos e Desassemblagem |
| Avaliar uma expressão, também uma que chame um método ou atribua um valor, como `count = 5` | |
| Pilha de chamadas, threads, pilhas paralelas e módulos carregados | |
| Parar numa exceção tratada, com o respetivo tipo e mensagem num cartão | |
| A saída da aplicação, **Executar sem depurador** e arrancar de novo sobre uma aplicação já em execução | |
| **Reiniciar**, que compila o projeto e arranca a aplicação novamente. Demorou 100 segundos | |

**Por Wi-Fi**, isto foi testado num iPad com iOS 17.7: arranque, um ponto de interrupção, variáveis locais, uma mensagem de registo num ponto de interrupção, **Reiniciar** e **Parar processo**.

**Não experimentado:** um iPhone, versões mais recentes do iOS, a configuração Release, condições em pontos de interrupção e um dispositivo que não esteja ligado.

## Assinar a aplicação {#sign-the-app}

A Apple só permite que uma aplicação seja executada num dispositivo quando uma equipa a assinou. As equipas vêm das contas no Xcode, porque a Apple só permite que o Xcode inicie sessão numa conta Apple.

**Ferramentas > Opções > Ferramentas > Assinatura iOS** apresenta as equipas do Xcode. Se a sua não estiver aí, clique no botão **Iniciar sessão com o Xcode** junto a **Equipas**. A janela guia-o pelo início de sessão e termina quando o Xcode tiver uma nova equipa. Introduz a palavra-passe no Xcode; o OpenDevelop não a vê. Para remover uma equipa, termine a sessão no Xcode.

| Conta | Convém saber |
|---|---|
| Gratuita | Um perfil é válido durante 7 dias e, no máximo, podem estar 3 aplicações dessas num dispositivo |
| Uma equipa do Apple Developer Program (paga) | O OpenDevelop também cria um certificado de desenvolvimento e regista o dispositivo, quando faltam |

Quando arranca uma aplicação sem um perfil válido para o dispositivo, abre-se a janela **Assinar para um dispositivo iOS**:

1. Escolha a equipa.
2. Verifique o **ID da aplicação**, como `com.example.app`. Não pode pertencer a outra equipa.
3. Escolha **Criar e continuar**.

Isto cria o ID da aplicação e um perfil de desenvolvimento na sua conta Apple. **Utilizar um simulador** arranca antes a aplicação aí desta vez.

- Com **Renovar automaticamente quando expirar**, o OpenDevelop cria um novo perfil no arranque seguinte depois de o antigo ter expirado. Para o impedir de criar perfis, escolha **Utilizar apenas os existentes** em **Perfis de aprovisionamento** nas opções.
- O OpenDevelop guarda a equipa e o ID da aplicação nas suas próprias definições do projeto, não no ficheiro de projeto.
- Um projeto que indique o seu próprio `CodesignKey` ou `CodesignProvision` é deixado como está.
- Não é necessária aqui uma chave do App Store Connect. Só serve para [aplicações Mac](publishing.md#macos).

O início de sessão com o Xcode foi experimentado num Mac. Os programadores também fizeram criar um perfil para uma aplicação que depois foi executada num iPad. Fizeram-no com um comando, não com F5 e a janela **Assinar para um dispositivo iOS**, que não foi experimentada.

## O que foi experimentado {#what-was-tried}

Em macOS (Apple silicon) com o Xcode 27.2, a carga de trabalho iOS 27.2, o OpenDevelop 6.0 e o modelo acima: a compilação, instalação e execução pela linha de comandos num simulador iOS 26.5; e **Depurar > Executar** no IDE, que compilou, instalou num simulador iOS 27.2 e chegou ao estado "debugging" com a aplicação em execução. **Não experimentado:** pontos de interrupção numa aplicação iOS no Simulador, Hot Reload, compilações de lançamento e a App Store, um Mac Intel, aplicações MAUI iOS (consulte [Designers](designers.md) para o designer de MAUI).
