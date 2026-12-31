# Seu primeiro programa OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Esta página cria uma pequena janela e a executa. Os passos são os mesmos no Windows, no macOS e no Linux.

Você precisa do OpenDevelop 6.0.0 ou mais recente e do SDK do .NET 10 ou de um posterior; consulte [Instalar o OpenDevelop](../manual/installation.md). Os pacotes vêm do nuget.org, portanto não há mais nada a configurar. [OpenAvalon](openavalon.md) diz o que é o framework.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Seu primeiro programa WPF](../manual/walkthroughs/first-wpf-program.md), [Mostrar dados em uma janela WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Criar o projeto {#create-the-project}

1. Escolha **Arquivo > Novo > Solução**.
2. Digite `openavalon` na caixa de pesquisa e selecione o **WPF Application** em C# do OpenAvalon.
3. Informe o nome do projeto `HelloWpf` e escolha um local.
4. Defina a opção **Framework** como a versão do .NET que você tem.
5. Escolha **Criar**.

## Usar um projeto Microsoft WPF {#switch-to-librewpf}

O outro modelo **WPF Application** cria um projeto para o WPF da Microsoft, que é executado somente no Windows. Uma linha muda isso: clique com o botão direito no projeto no painel **Projetos**, escolha **Editar Arquivo de Projeto** e altere a primeira linha de `<Project Sdk="Microsoft.NET.Sdk">` para:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

O número depois da barra é a versão. O [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) lista as mais novas. [Migrar um programa](migrating.md) tem mais sobre isso.

## Adicionar texto {#add-some-text}

Abra `MainWindow.xaml` e substitua as últimas linhas, a partir de `Title`, por estas:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Compilar e executar {#build-and-run}

1. Escolha **Compilar > Compilar Solução**. A primeira compilação baixa os pacotes, o que pode levar alguns minutos.
2. Selecione a guia **Design** de `MainWindow.xaml`. Ela mostra a janela com o seu texto:

   ![A exibição de design mostra a janela com o texto](../../ui-framework/images/first-program.png)

3. Escolha **Depurar > Executar sem depuração**. A janela abre.

Até a primeira compilação, o editor pode marcar tipos do WPF e outros nomes como erros. A compilação baixa os pacotes e cria o código que falta, e então as marcas desaparecem.

## Próximos passos {#next-steps}

- [Migre um programa que você já tem](migrating.md).
- [Editar código](../manual/editor.md) e [Depuração](../manual/debugging.md) funcionam como em qualquer outro projeto.

Testei um projeto desse modelo em uma versão de teste da 6.0.0 no macOS com Apple silicon e .NET 11, por meio da automação do IDE: ele abriu no designer e iniciou. Criei o projeto na linha de comando, não na caixa de diálogo. Com o OpenAvalon 12.0.0-preview.242, apenas o compilei no macOS. No Windows, um projeto novo foi compilado e iniciado com o 12.0.0-preview.225. Não testei o Linux.
