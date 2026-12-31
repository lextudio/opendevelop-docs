# Android SDK e emuladores

Duas janelas do OpenDevelop tratam das ferramentas Android: o **Gestor do SDK Android** instala e remove as partes do Android SDK, e o **Gestor de dispositivos** apresenta os dispositivos que os designers podem ter como destino, incluindo os emuladores Android. Ambos arrancam as ferramentas de linha de comandos do Android SDK (`sdkmanager`, `avdmanager`) e mostram o que comunicam.

Estas janelas foram experimentadas em macOS (Apple silicon) com um Android SDK já instalado em `~/Library/Android/sdk`, e com o OpenDevelop 5.9.8 e uma versão de teste da 6.0.0, conforme indicado abaixo. O Windows e o Linux não foram experimentados.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [A sua primeira aplicação móvel](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Abrir as janelas {#open-the-windows}

Ambas as entradas estão no menu **Ferramentas**: **Gestor do SDK Android** e **Gestor de dispositivos**.

## Qual o Android SDK utilizado {#which-android-sdk-is-used}

As compilações e a depuração no IDE utilizam o mesmo SDK. O IDE usa o primeiro destes:

1. `AndroidSdkDirectory`, se o seu projeto o definir.
2. Uma variável de ambiente `AndroidSdkDirectory` com a qual o IDE foi arrancado.
3. A pasta que escolheu no Gestor do SDK Android.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. A pasta habitual do seu sistema, por exemplo `~/Library/Android/sdk` em macOS.

Para as pastas dos itens 3 a 6, uma pasta sem `platform-tools/adb` ou sem `platforms` é ignorada, sem qualquer mensagem. Uma compilação na linha de comandos não lê a escolha do Gestor do SDK.

Em macOS com Apple silicon, uma nova aplicação Android compilou no IDE sem definição de SDK, enquanto o `dotnet build` na linha de comandos falhou com XA5207 na mesma máquina. Não experimentei a ordem acima nem a depuração.

## Gestor do SDK Android {#android-sdk-manager}

![A janela do Gestor do SDK Android](../../manual/images/android-sdk-manager.png)

A janela tem o título **SDKs e ferramentas do Android**. De cima para baixo:

- **Localização do SDK Android** é uma caixa com uma lista pendente e um botão **...** para procurar a pasta. O SDK de teste, em `~/Library/Android/sdk`, foi encontrado sem qualquer definição.
- Os separadores **Plataformas** e **Ferramentas**. Cada um é uma árvore com as colunas Nome, Versão, Tamanho e Estado. A indicação por cima da árvore diz "Marque ou desmarque itens para instalar ou remover."
- Um botão no canto inferior esquerdo que diz, por exemplo, "2 atualizações disponíveis", o contador "Instalar: 0" e o botão **Aplicar alterações**. **Aplicar alterações** aparece esbatido na captura de ecrã, onde nada está assinalado.

O separador **Plataformas** tem um nó para cada nível de API, por exemplo "API Level 36" e "Android 15.0 (API 35)", e um nó para cada pré-visualização. Um quadrado cheio na caixa de verificação significa que alguns, mas não todos, os pacotes por baixo do nó estão instalados.

Na máquina de teste, a ferramenta apresentou 613 pacotes, 13 deles instalados: três plataformas, quatro versões das Build-Tools, as Platform-Tools, duas versões das Command-line Tools, o Emulator, uma imagem de sistema e um NDK. A leitura da lista demora alguns segundos.

### Instalar e remover pacotes {#install-and-remove-packages}

Assinale o pacote, ou desmarque um instalado, e prima **Aplicar alterações**. A coluna Estado mostrou "A instalar" durante a instalação e depois "Instalado". Não vi o texto durante uma remoção.

Experimentei isto com o pequeno pacote `sources;android-30` ("Sources for Android 30"). Mostrou "A instalar", depois "Instalado" após cerca de 20 segundos, e a pasta `~/Library/Android/sdk/sources/android-30` existia. Removi-o novamente da mesma forma e a pasta desapareceu. Isto foi numa versão de teste da 6.0.0. Os programadores do OpenDevelop dizem que a instalação de um pacote na 5.9.8 podia falhar com "Broken pipe"; não experimentei isto na 5.9.8. Pacotes maiores e imagens de sistema não foram experimentados.

Não experimentado: o separador **Ferramentas**, o botão **...**, a escolha de outra localização do SDK e o botão "atualizações disponíveis".

## Gestor de dispositivos {#device-manager}

![A janela do Gestor de dispositivos](../../manual/images/android-device-manager.png)

A janela tem o título **Gerir dispositivos**. Tem uma lista para cada tipo de dispositivo:

- **Este computador**,
- **Simuladores iOS**, com o respetivo runtime e estado,
- **Emuladores Android**, com o respetivo nível de API e estado.

Uma linha por cima da lista diz se cada origem está pronta, por exemplo "iOS simulators: ready   Android emulators: ready". A lista de emuladores Android aparece alguns segundos após a janela abrir. A janela lê-a executando `avdmanager list avd`. Na máquina de teste mostrou o único dispositivo virtual existente, `maui_preview_35`, com o runtime "Android API 35" e o estado Shutdown. Verifiquei que o `avdmanager` apresenta o mesmo dispositivo.

Os botões à direita são **Iniciar**, **Parar**, **Editar**, **Eliminar** e **Ocultar dos seletores**, depois **Novos simuladores iOS** e **Novo emulador Android**, e **Atualizar**. Os cinco primeiros atuam sobre a linha selecionada e ficam esbatidos enquanto nada está selecionado. **Atualizar** lê novamente todas as origens; foi experimentado, e a lista manteve-se igual.

No teste, não consegui selecionar uma linha com o rato, pelo que **Iniciar**, **Parar**, **Editar**, **Eliminar** e **Ocultar dos seletores** não foram experimentados.

### Novo emulador Android {#new-android-emulator}

![A janela Criar dispositivo virtual Android](../../manual/images/android-new-emulator.png)

**Novo emulador Android** abre a janela **Criar dispositivo virtual Android**:

- À esquerda: **Nome**, **Dispositivo base**, **Processador**, **SO** e as caixas de verificação **Google APIs** e **Google Play Store**.
- Ao centro: uma tabela de propriedades com um valor para cada uma (Battery, câmaras, núcleos de CPU, GPS, modo de emulação de GPU, densidade do LCD, Memory (RAM), tamanho do cartão SD e mais), um botão no fim de cada linha para a remover, e **Adicionar propriedade** com um botão **Adicionar** para mais.
- À direita: **Detalhes**.
- **Cancelar** e **Guardar** em baixo.

No teste, as caixas **Dispositivo base** e **SO** estavam vazias quando a janela se abriu, e **Processador** mostrava `x86_64`, embora o Mac tenha um processador arm64 e a imagem de sistema instalada seja para arm64. A única imagem instalada era `arm64-v8a`; não verifiquei se a janela a oferece. Não preenchi o formulário, não premi **Guardar** nem arranquei um emulador.

## O que não foi experimentado {#what-was-not-tried}

- Criar, editar, arrancar, parar e eliminar um dispositivo virtual.
- O Gestor de dispositivos em Windows e Linux, e o Gestor do SDK Android em qualquer sistema que não seja o macOS.
- Executar um programa num emulador ou num telemóvel.
