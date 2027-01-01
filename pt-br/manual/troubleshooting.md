# Solução de problemas

Encontre o sintoma e siga o link. Cada entrada descreve algo que acontece no OpenDevelop como ele é hoje.

## A compilação não começa ou falha logo {#the-build-does-not-start-or-it-fails-at-once}

- **A solução está no Modo Restrito.** Uma solução em que o OpenDevelop não confia pode ser lida e editada, mas não compilada, executada,
  depurada nem testada. Escolha **Ferramentas > Confiança do Workspace** para confiar na pasta dela. Consulte [Seu primeiro projeto](first-project.md#open-a-project-you-already-have).
- **O projeto precisa de um .NET mais recente.** A compilação usa o SDK selecionado em **Ferramentas > Opções > Geral > .NET SDK**. Se o projeto
  tiver como destino uma versão do .NET à qual esse SDK não dá suporte, selecione outro SDK ou escolha **Adicionar Caminho Personalizado** para usar um que esteja em uma
  pasta. Consulte [Instalar o OpenDevelop](installation.md#choose-the-net-sdk) e [Compilar](building.md).
- **O arquivo de projeto é antigo.** O OpenDevelop dá suporte somente a projetos no estilo SDK. Consulte
  [como reconhecer e converter um projeto antigo](projects.md#sdk-style).

## A compilação para com MSB3086 e al.exe {#al-exe}

No Windows, com o [MSBuild do Visual Studio](installation.md#build-tools), um projeto com recursos em um segundo idioma, como `Strings.de.resx`, pode parar com `MSB3086: Task could not find al.exe`. A ferramenta `al.exe` faz parte das ferramentas do SDK do .NET Framework. O mesmo acontece com o MSBuild fora do OpenDevelop. Faça uma destas coisas:

- Instale as ferramentas do SDK do .NET Framework com o Visual Studio Installer.
- Adicione isto ao arquivo de projeto. O SDK do .NET passa a gravar esses arquivos sozinho, sem o `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## A primeira compilação demora muito {#the-first-build-takes-a-long-time}

A primeira compilação de um projeto baixa os pacotes NuGet dele, o que pode levar alguns minutos. Um projeto que usa o OpenAvalon
também o baixa. As compilações seguintes são rápidas. Consulte [Compilar](building.md#packages).

## O editor marca erros que a compilação não tem {#the-editor-marks-errors-that-the-build-does-not-have}

Antes da primeira compilação, o editor pode marcar tipos e outros nomes que ainda não encontra. A compilação
baixa os pacotes e cria o código que falta, e então as marcas desaparecem. Compile a solução. Consulte
[Seu primeiro programa com o OpenAvalon](../ui-framework/first-program.md).

## O modo de design está vazio ou diz que não consegue desenhar {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Um programa que nunca foi compilado não tem nada para mostrar.** Compile primeiro a solução. Consulte [Designers visuais](designers.md).
- **No macOS e no Linux, um programa que usa o WPF da Microsoft não pode ser desenhado.** O modo de design informa isso. Mude o projeto para o
  OpenAvalon. Consulte [Migrar um programa do WPF ou do Windows Forms](../ui-framework/migrating.md).
- **O projeto usa um OpenAvalon mais recente do que o IDE.** O modo de design então pede que você atualize o OpenDevelop. Compilar e executar o programa continua funcionando.
  Consulte [Atualizações](installation.md#updates).
- **Um formulário do Windows Forms mostra caixas em vez dos controles.** Em um computador lento, o primeiro formulário que você abre depois de iniciar
  o IDE pode ficar como um esboço de linhas, em um projeto que usa o OpenAvalon. O design desenha o formulário sozinho quando a imagem dele está pronta. Seu código não é afetado.

## Uma caixa de mensagem fica na tela no Linux {#message-box-stays}

Com X11, uma caixa de mensagem sobre uma caixa de diálogo pode continuar visível depois que você escolhe **OK**, até a próxima janela ser aberta. Ela não faz mais nada, e nada se perde. É uma limitação conhecida do OpenDevelop 6.0.1.

## As janelas piscam ou ficam pretas no Linux com Wayland {#wayland}

A partir da versão 6.0.1, as janelas são exibidas de uma nova maneira no Wayland, testada somente no GNOME com os drivers Mesa. Se as janelas piscarem, ficarem pretas ou pararem de atualizar, inicie o OpenDevelop assim e [informe-nos](https://github.com/lextudio/OpenDevelop/issues) o seu driver e ambiente de área de trabalho:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Com o Wayland, o botão **Árvore Visual Dinâmica** do selo de Recarga Dinâmica não traz o OpenDevelop para a frente. Mude você mesmo para a janela dele.

## Um menu ou uma tecla se comporta de forma estranha no GNOME {#gnome}

- Um menu aberto continua aberto após um clique na área de trabalho. Pressione Escape para fechá-lo.
- O próprio GNOME usa Ctrl+Alt+F10. Para **Forçar execução até o cursor**, escolha outra tecla em **Ferramentas > Opções > Geral > Teclado**.

## O painel Testes de unidade não mostra testes ou não consegue executá-los {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

O painel executa testes somente por meio do Microsoft.Testing.Platform. Um projeto criado com o modelo do xUnit, do MSTest ou do NUnit do .NET 10
usa o executor VSTest, mais antigo. Consulte [Usar o Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Um ponto de interrupção nunca é atingido {#a-breakpoint-is-never-hit}

Compile a configuração Debug, e compile de novo se o código mudou desde a última compilação. Consulte
[Depuração](debugging.md#if-a-breakpoint-is-not-hit).

## Um arquivo não tem sugestões ou cores {#no-suggestions-or-no-colors-in-a-file}

A linguagem de um arquivo é reconhecida pela extensão. Verifique isso primeiro. Uma solução no Modo Restrito tem somente cores
básicas. Consulte [Fontes, cores e temas](appearance.md) e [IntelliSense de HTML](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Se o problema continuar {#still-stuck}

Abra uma issue no [GitHub](https://github.com/lextudio/OpenDevelop/issues). Diga qual versão você usa, conforme **Ajuda > Sobre**,
qual sistema operacional e o que você fez. Perguntas e ideias também são bem-vindas ali.
