# Resolução de problemas

Encontre o sintoma e siga a ligação. Cada entrada descreve algo que acontece no OpenDevelop tal como é hoje.

## A compilação não arranca ou falha logo {#the-build-does-not-start-or-it-fails-at-once}

- **A solução está em Modo restrito.** Uma solução em que o OpenDevelop não confia pode ser lida e editada, mas não compilada, executada, depurada nem testada. Escolha **Ferramentas > Confiança na área de trabalho** para confiar na respetiva pasta. Consulte [O seu primeiro projeto](first-project.md#open-a-project-you-already-have).
- **O projeto precisa de um .NET mais recente.** A compilação utiliza o SDK selecionado em **Ferramentas > Opções > Geral > .NET SDK**. Se o projeto tiver como destino uma versão do .NET que este SDK não suporta, selecione outro SDK, ou escolha **Adicionar caminho personalizado** para um que esteja numa pasta. Consulte [Instalar o OpenDevelop](installation.md#choose-the-net-sdk) e [Compilação](building.md).
- **O ficheiro de projeto é antigo.** O OpenDevelop só suporta projetos do estilo SDK. Consulte [como reconhecer e converter um projeto antigo](projects.md#sdk-style).

## A compilação para com MSB3086 e al.exe {#al-exe}

No Windows, com o [MSBuild do Visual Studio](installation.md#build-tools), um projeto com recursos num segundo idioma, como `Strings.de.resx`, pode parar com `MSB3086: Task could not find al.exe`. A ferramenta `al.exe` faz parte das ferramentas do SDK do .NET Framework. O mesmo acontece com o MSBuild fora do OpenDevelop. Faça uma destas coisas:

- Instale as ferramentas do SDK do .NET Framework com o Visual Studio Installer.
- Acrescente isto ao ficheiro de projeto. O SDK .NET passa a escrever esses ficheiros por si, sem o `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## A primeira compilação demora muito {#the-first-build-takes-a-long-time}

A primeira compilação de um projeto transfere os respetivos pacotes NuGet, o que pode demorar alguns minutos. Um projeto que utiliza o OpenAvalon transfere-o também. As compilações seguintes são rápidas. Consulte [Compilação](building.md#packages).

## O editor marca erros que a compilação não tem {#the-editor-marks-errors-that-the-build-does-not-have}

Antes da primeira compilação, o editor pode marcar tipos e outros nomes que ainda não encontra. A compilação transfere os pacotes e cria o código em falta, e então as marcas desaparecem. Compile a solução. Consulte [O seu primeiro programa OpenAvalon](../ui-framework/first-program.md).

## A vista de design está vazia ou diz que não pode desenhar {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Um programa que nunca foi compilado não tem nada para mostrar.** Compile primeiro a solução. Consulte [Designers visuais](designers.md).
- **Em macOS e Linux, não é possível desenhar um programa que utiliza o WPF da Microsoft.** A vista de design indica-o. Mude o projeto para o OpenAvalon. Consulte [Migrar um programa WPF ou Windows Forms](../ui-framework/migrating.md).
- **O projeto utiliza um OpenAvalon mais recente do que o IDE.** A vista de design pede-lhe então que atualize o OpenDevelop. Compilar e executar o programa continua a funcionar. Consulte [Atualizações](installation.md#updates).
- **Um formulário Windows mostra caixas em vez dos seus controlos.** Num computador lento, o primeiro formulário que abre depois do arranque do IDE pode ficar apenas em contornos, num projeto que utiliza o OpenAvalon. O designer desenha o formulário por si só quando a respetiva imagem está pronta. O seu código não é afetado.

## Uma caixa de mensagem fica no ecrã em Linux {#message-box-stays}

Com X11, uma caixa de mensagem sobre uma caixa de diálogo pode continuar visível depois de escolher **OK**, até se abrir a janela seguinte. Já não faz nada e nada se perde. É uma limitação conhecida do OpenDevelop 6.0.1.

## As janelas cintilam ou ficam pretas no Linux com Wayland {#wayland}

A partir da versão 6.0.1, as janelas são apresentadas de uma nova forma no Wayland, testada apenas no GNOME com os controladores Mesa. Se as janelas cintilarem, ficarem pretas ou deixarem de ser atualizadas, inicie o OpenDevelop assim e [indique-nos](https://github.com/lextudio/OpenDevelop/issues) o seu controlador e ambiente de trabalho:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Com o Wayland, o botão **Árvore visual dinâmica** do distintivo de Recarregamento Dinâmico não traz o OpenDevelop para a frente. Mude para a respetiva janela.

## Um menu ou uma tecla comporta-se de forma estranha no GNOME {#gnome}

- Um menu aberto continua aberto após um clique no ambiente de trabalho. Prima Escape para o fechar.
- O próprio GNOME utiliza Ctrl+Alt+F10. Para **Forçar execução até ao cursor**, escolha outra tecla em **Ferramentas > Opções > Geral > Teclado**.

## O painel Testes de unidade não mostra testes ou não os consegue executar {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

O painel só executa testes através da Microsoft.Testing.Platform. Um projeto criado a partir do modelo xUnit, MSTest ou NUnit do .NET 10 utiliza o executor VSTest, mais antigo. Consulte [Utilizar a Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Um ponto de interrupção nunca é atingido {#a-breakpoint-is-never-hit}

Compile a configuração Debug, e compile de novo se o código tiver mudado desde a última compilação. Consulte [Depuração](debugging.md#if-a-breakpoint-is-not-hit).

## Sem sugestões ou sem cores num ficheiro {#no-suggestions-or-no-colors-in-a-file}

A linguagem de um ficheiro é reconhecida pela extensão. Verifique-a primeiro. Uma solução em Modo restrito só tem coloração básica. Consulte [Tipos de letra, cores e temas](appearance.md) e [IntelliSense de HTML](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## O problema continua {#still-stuck}

Abra uma issue no [GitHub](https://github.com/lextudio/OpenDevelop/issues). Indique que versão utiliza, que encontra em **Ajuda > Acerca de**, que sistema operativo, e o que fez. As perguntas e as ideias também são bem-vindas aí.
