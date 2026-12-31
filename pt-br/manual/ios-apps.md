# Aplicativos para iOS: compilar e executar no Simulador

Esta página percorre um pequeno aplicativo para iOS, do modelo até o simulador do iOS, primeiro pela linha de comando e depois com **Depurar** no OpenDevelop. É necessário um Mac: as ferramentas do iOS usam o Xcode.

![O aplicativo do modelo em execução no simulador do iOS](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Seu primeiro aplicativo móvel](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Do que você precisa primeiro {#what-you-need-first}

- Um Mac com o **Xcode** instalado e aberto uma vez, para que tenha aceitado a licença e instalado os simuladores.
- A **carga de trabalho iOS** do .NET: `dotnet workload install ios`. Verifique com `dotnet workload list`.
- O OpenDevelop não precisa de uma identidade de assinatura nem de uma conta da Apple para o simulador. Um dispositivo real precisa: consulte [Depurar em um iPhone ou iPad](#debug-on-an-iphone-or-ipad).

## Criar e compilar o aplicativo {#create-and-build-the-app}

Em um terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

A primeira compilação levou cerca de um minuto. Ela mostrou um aviso de que o arquivo de configurações `Settings.plist` do Xamarin está obsoleto; mesmo assim, a compilação teve êxito. O aplicativo está em `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Em um Mac com Intel, use `iossimulator-x64`.

Para colocá-lo em um simulador à mão:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

O aplicativo mostrou "Hello, iOS!".

## Executá-lo no OpenDevelop {#run-it-from-opendevelop}

1. Escolha **Arquivo > Abrir** e selecione `IosApp.csproj`. O OpenDevelop cria um `IosApp.sln` ao lado dele.
2. Em **Depurar > iOS Simulator**, as opções são **Automático** e todos os simuladores que `xcrun simctl` lista, cada um com a versão do iOS. O que está inicializado tem um ponto. Escolha um ou deixe em **Automático**.
3. Escolha **Depurar > Executar** (F5). A saída **Depurar** mostra a compilação, depois "Installing on iPhone 17 (iOS 27.2)...", e o aplicativo é iniciado no simulador com o depurador anexado.

**Tenha paciência na primeira vez.** Com **Automático**, o OpenDevelop escolheu um iPhone 17 com iOS 27.2 que nunca tinha sido inicializado. A etapa de instalação levou cerca de cinco minutos até o aplicativo aparecer, e a saída **Depurar** não mostrou nada de novo nesse intervalo. Um simulador que já tinha sido inicializado, e uma segunda execução, foram bem mais rápidos: a compilação sozinha levou sete segundos. Se a espera o preocupar, inicialize o simulador uma vez você mesmo (`xcrun simctl boot ...` e `xcrun simctl bootstatus ... -b`) antes da primeira execução.

## Depurar em um iPhone ou iPad {#debug-on-an-iphone-or-ipad}

Ali, o aplicativo não é um processo do seu Mac, portanto o depurador não pode se anexar a ele de fora. O OpenDevelop coloca um pequeno agente (`SharpDbg.IosAgent`) no aplicativo. O agente é executado dentro do aplicativo e se comunica com o IDE pelo cabo USB ou por Wi-Fi.

**Do que você precisa.**

- Tudo o que está acima e o dispositivo pareado com o Mac. Conecte-o com um cabo USB ou deixe-o na mesma rede que o Mac.
- Uma conta da Apple com a qual o Xcode esteja conectado. Uma gratuita basta para experimentar o seu aplicativo: consulte [Assinar o aplicativo](#sign-the-app).

**Passos.**

1. Em **Depurar > Dispositivo iOS**, ou na lista suspensa ao lado de **Executar** na barra de ferramentas, os dispositivos pareados que o `devicectl` conhece são listados ao lado dos simuladores. Um ponto marca um que pode ser alcançado, por cabo ou por Wi-Fi. Escolha o seu dispositivo. A escolha é armazenada com o projeto. Se o aplicativo ainda não tiver um perfil de provisionamento válido para o dispositivo, o OpenDevelop pergunta [como assiná-lo](#sign-the-app) quando você pressiona F5.
2. Pressione F5. O OpenDevelop compila o aplicativo para `ios-arm64` com o agente dentro, para que o SDK do iOS assine os dois. Ele inicia o aplicativo com `devicectl` e se conecta ao agente. Com um cabo conectado, usa o cabo. A saída do aplicativo aparece no painel **Depurar**.
3. Defina pontos de interrupção, execute passo a passo e examine variáveis. **Depurar > Parar processo** encerra o aplicativo no dispositivo.

**Bom saber.**

- **O iOS encerra um aplicativo que leva cerca de 20 segundos para iniciar,** e o tempo em um ponto de interrupção conta. Quando parei em `FinishedLaunching` por mais tempo que isso, o aplicativo desapareceu e a sessão de depuração terminou. Depois da inicialização, não há esse limite: segurei o aplicativo em um ponto de interrupção em um temporizador por 40 segundos, e ele continuou.
- **Automático** sempre significa um simulador. Um dispositivo que você escolheu e que não está conectado é um erro. O OpenDevelop nunca escolhe outro por você.
- O aplicativo espera até 15 segundos pela conexão do IDE, porque o iOS encerra um aplicativo que demora demais para iniciar.
- Por Wi-Fi, o depurador usa o túnel criptografado que o macOS mantém entre o Mac e um dispositivo pareado. A porta de depuração não está aberta a outros na rede.
- Anexar a um aplicativo que já está em execução no dispositivo não é suportado.
- Se F5 logo depois de abrir a solução falhar com `NETSDK1047`, pressione de novo. Aconteceu comigo uma vez.

**O que funciona e o que não funciona.** Testei isso em um iPad Pro (10,5 polegadas) com iOS 17.7 por USB, a partir de um Mac com Apple silicon e Xcode 27.2, em um build de desenvolvimento.

| Funciona | Não funciona em um dispositivo |
|---|---|
| Pontos de interrupção, também um que você adiciona enquanto o aplicativo está em execução, pontos de interrupção de função e uma mensagem de log em um ponto de interrupção | Um novo valor na janela **Variáveis Locais** |
| Contornar, Intervir, Sair e **Interromper** | Definir a próxima instrução |
| Variáveis locais, os membros de um objeto, Automáticos e valores no editor | Memória, Registradores e Desmontagem |
| Avaliar uma expressão, também uma que chama um método ou atribui um valor, como `count = 5` | |
| Pilha de chamadas, threads, pilhas paralelas e módulos carregados | |
| Parar em uma exceção tratada, com o tipo e a mensagem em um cartão | |
| A saída do aplicativo, **Executar sem depuração** e iniciar sobre um aplicativo que já está em execução | |
| **Reiniciar**, que compila o projeto e inicia o aplicativo novamente. Levou 100 segundos | |

**Por Wi-Fi**, estes foram testados em um iPad com iOS 17.7: inicialização, um ponto de interrupção, variáveis locais, uma mensagem de log em um ponto de interrupção, **Reiniciar** e **Parar processo**.

**Não testado:** um iPhone, versões mais novas do iOS, a configuração Release, condições em pontos de interrupção e um dispositivo que não está conectado.

## Assinar o aplicativo {#sign-the-app}

A Apple permite que um aplicativo seja executado em um dispositivo somente quando uma equipe o assinou. As equipes vêm das contas no Xcode, porque a Apple permite que apenas o Xcode faça login em uma conta da Apple.

**Ferramentas > Opções > Ferramentas > Assinatura do iOS** lista as equipes do Xcode. Se a sua não estiver ali, clique no botão **Iniciar sessão pelo Xcode** ao lado de **Equipes**. A janela conduz você pelo login e termina quando o Xcode tiver uma nova equipe. Você digita a senha no Xcode; o OpenDevelop não a vê. Para remover uma equipe, saia da conta no Xcode.

| Conta | Bom saber |
|---|---|
| Gratuita | Um perfil é válido por 7 dias, e no máximo 3 desses aplicativos podem estar em um dispositivo |
| Uma equipe do Apple Developer Program (paga) | O OpenDevelop também cria um certificado de desenvolvimento e registra o dispositivo, quando faltam |

Quando você inicia um aplicativo que não tem um perfil válido para o dispositivo, a janela **Assinar para um dispositivo iOS** se abre:

1. Escolha a equipe.
2. Verifique o **ID do aplicativo**, como `com.example.app`. Ele não pode pertencer a outra equipe.
3. Escolha **Criar e continuar**.

Isso cria o ID do aplicativo e um perfil de desenvolvimento na sua conta da Apple. Em vez disso, **Usar um simulador** inicia o aplicativo nele desta vez.

- Com **Renovar automaticamente quando expirar**, o OpenDevelop cria um novo perfil na próxima inicialização depois que o antigo expirar. Para impedir que ele crie perfis, escolha **Usar somente os existentes** em **Perfis de provisionamento** nas opções.
- O OpenDevelop guarda a equipe e o ID do aplicativo nas suas próprias configurações do projeto, não no arquivo de projeto.
- Um projeto que declara o próprio `CodesignKey` ou `CodesignProvision` é deixado como está.
- Uma chave do App Store Connect não é necessária aqui. Ela serve apenas para [aplicativos para Mac](publishing.md#macos).

O login com o Xcode foi testado em um Mac. Os desenvolvedores também criaram um perfil para um aplicativo que depois foi executado em um iPad. Fizeram isso com um comando, não com F5 e a janela **Assinar para um dispositivo iOS**, que não foi testada.

## O que foi testado {#what-was-tried}

No macOS (Apple silicon) com o Xcode 27.2, a carga de trabalho iOS 27.2, o OpenDevelop 6.0 e o modelo acima: a compilação, a instalação e a inicialização pela linha de comando em um simulador iOS 26.5; e **Depurar > Executar** no IDE, que compilou, instalou em um simulador iOS 27.2 e chegou a "debugging" com o aplicativo em execução. **Não testado:** pontos de interrupção em um aplicativo para iOS no simulador, Hot Reload, builds de lançamento e a App Store, um Mac com Intel, aplicativos MAUI para iOS (consulte [Designers](designers.md) para o designer MAUI).
