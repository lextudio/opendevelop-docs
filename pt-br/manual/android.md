# SDK do Android e emuladores

Duas janelas do OpenDevelop lidam com as ferramentas do Android: o **Gerenciador do SDK do Android** instala e remove as partes do SDK do Android, e o **Gerenciador de Dispositivos** lista os dispositivos que os designers podem usar como destino, incluindo emuladores de Android. Ambos iniciam as ferramentas de linha de comando do SDK do Android (`sdkmanager`, `avdmanager`) e mostram o que elas informam.

Essas janelas foram testadas no macOS (Apple silicon) com um SDK do Android que já estava instalado em `~/Library/Android/sdk`, e com o OpenDevelop 5.9.8 e uma versão de teste da 6.0.0, como indicado abaixo. O Windows e o Linux não foram testados.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Seu primeiro aplicativo móvel](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Abrir as janelas {#open-the-windows}

As duas entradas estão no menu **Ferramentas**: **Gerenciador do SDK do Android...** e **Gerenciador de Dispositivos...**.

## Qual SDK do Android é usado {#which-android-sdk-is-used}

As compilações e a depuração no IDE usam o mesmo SDK. O IDE usa o primeiro destes:

1. `AndroidSdkDirectory`, se o seu projeto o definir.
2. Uma variável de ambiente `AndroidSdkDirectory` com a qual o IDE foi iniciado.
3. A pasta que você escolheu no Gerenciador do SDK do Android.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. A pasta usual do seu sistema, por exemplo `~/Library/Android/sdk` no macOS.

Para as pastas dos itens 3 a 6, uma pasta sem `platform-tools/adb` ou sem `platforms` é ignorada, e nenhuma mensagem informa isso. Uma compilação na linha de comando não lê a escolha feita no Gerenciador do SDK.

No macOS com Apple silicon, um novo aplicativo para Android foi compilado no IDE sem nenhuma configuração de SDK, enquanto `dotnet build` na linha de comando falhou com XA5207 na mesma máquina. Não testei a ordem acima nem a depuração.

## Gerenciador do SDK do Android {#android-sdk-manager}

![A janela do Gerenciador do SDK do Android](../../manual/images/android-sdk-manager.png)

O título da janela é **SDKs e Ferramentas do Android**. De cima para baixo:

- **Local do SDK do Android** é uma caixa com uma lista suspensa e um botão **...** para procurar a pasta. O SDK de teste, em `~/Library/Android/sdk`, foi encontrado sem nenhuma configuração.
- As guias **Plataformas** e **Ferramentas**. Cada uma é uma árvore com as colunas Nome, Versão, Tamanho e Status. A dica acima da árvore diz "Marque ou desmarque itens para instalar ou remover."
- Um botão no canto inferior esquerdo que diz, por exemplo, "2 Atualizações Disponíveis", o contador "Instalar: 0" e o botão **Aplicar Alterações**. **Aplicar Alterações** está esmaecido na captura de tela, em que nada está marcado.

A guia **Plataformas** tem um nó para cada nível de API, por exemplo "API Level 36" e "Android 15.0 (API 35)", e um nó para cada versão prévia. Um quadrado preenchido na caixa de seleção significa que alguns, mas não todos, os pacotes abaixo do nó estão instalados.

Na máquina de teste, a ferramenta listou 613 pacotes, 13 deles instalados: três plataformas, quatro versões do Build-Tools, o Platform-Tools, duas versões do Command-line Tools, o Emulator, uma imagem de sistema e um NDK. A leitura da lista leva alguns segundos.

### Instalar e remover pacotes {#install-and-remove-packages}

Marque o pacote, ou desmarque um instalado, e pressione **Aplicar Alterações**. A coluna Status mostrou "Para instalar" enquanto a instalação era executada e, depois, "Instalado". Não vi o texto durante uma remoção.

Testei isso com o pacote pequeno `sources;android-30` ("Sources for Android 30"). Ele mostrou "Para instalar", depois "Instalado" após cerca de 20 segundos, e a pasta `~/Library/Android/sdk/sources/android-30` passou a existir. Removi-o do mesmo modo, e a pasta desapareceu. Isso foi em uma versão de teste da 6.0.0. Os desenvolvedores do OpenDevelop dizem que instalar um pacote na 5.9.8 podia falhar com "Broken pipe"; não testei isso na 5.9.8. Pacotes maiores e imagens de sistema não foram testados.

Não testados: a guia **Ferramentas**, o botão **...**, a escolha de outro local do SDK e o botão "Atualizações Disponíveis".

## Gerenciador de Dispositivos {#device-manager}

![A janela do Gerenciador de Dispositivos](../../manual/images/android-device-manager.png)

O título da janela é **Gerenciar dispositivos**. Ela tem uma lista para todos os tipos de dispositivo:

- **Este computador**,
- **Simuladores de iOS**, com o runtime e o estado,
- **Emuladores de Android**, com o nível de API e o estado.

Uma linha acima da lista informa se cada origem está pronta, por exemplo "iOS simulators: ready   Android emulators: ready". A lista de emuladores de Android aparece alguns segundos depois que a janela é aberta. A janela a lê executando `avdmanager list avd`. Na máquina de teste, ela mostrou o único dispositivo virtual que existia, `maui_preview_35`, com o runtime "Android API 35" e o estado Shutdown. Verifiquei que o `avdmanager` lista o mesmo dispositivo.

Os botões à direita são **Iniciar**, **Parar**, **Editar...**, **Excluir...** e **Ocultar dos seletores**, depois **Novos simuladores de iOS...** e **Novo emulador de Android...**, e **Atualizar**. Os cinco primeiros agem sobre a linha selecionada e ficam esmaecidos enquanto nada está selecionado. **Atualizar** lê todas as origens novamente; foi testado, e a lista permaneceu a mesma.

Não consegui selecionar uma linha com o mouse no teste, portanto **Iniciar**, **Parar**, **Editar...**, **Excluir...** e **Ocultar dos seletores** não foram testados.

### Novo emulador de Android {#new-android-emulator}

![A janela Create Android Virtual Device](../../manual/images/android-new-emulator.png)

**Novo emulador de Android...** abre a janela **Create Android Virtual Device**:

- À esquerda: **Nome**, **Dispositivo base**, **Processador**, **SO** e as caixas de seleção **Google APIs** e **Google Play Store**.
- No meio: uma tabela de propriedades com um valor para cada uma (Battery, cameras, CPU cores, GPS, GPU emulation mode, LCD density, Memory (RAM), SD card size e outras), um botão no fim de cada linha para removê-la e **Adicionar Propriedade** com um botão **Adicionar** para incluir mais.
- À direita: **Detalhes**.
- **Cancelar** e **Salvar** na parte inferior.

No teste, as caixas **Dispositivo base** e **SO** estavam vazias quando a janela foi aberta, e **Processador** mostrava `x86_64`, embora o Mac tenha um processador arm64 e a imagem de sistema instalada seja para arm64. A única imagem instalada era `arm64-v8a`; não verifiquei se a janela a oferece. Não preenchi o formulário, não pressionei **Salvar** nem iniciei um emulador.

## O que não foi testado {#what-was-not-tried}

- Criar, editar, iniciar, parar e excluir um dispositivo virtual.
- O Gerenciador de Dispositivos no Windows e no Linux, e o Gerenciador do SDK do Android em qualquer sistema que não seja o macOS.
- Executar um programa em um emulador ou em um telefone.
