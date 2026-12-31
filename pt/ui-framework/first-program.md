# O seu primeiro programa OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Esta página cria uma pequena janela e executa-a. Os passos são os mesmos em Windows, macOS e Linux.

Precisa do OpenDevelop 6.0.0 ou mais recente e do SDK .NET 10 ou posterior; consulte [Instalar o OpenDevelop](../manual/installation.md). Os pacotes vêm do nuget.org, pelo que não há mais nada a configurar. [OpenAvalon](openavalon.md) diz o que é a framework.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [O seu primeiro programa WPF](../manual/walkthroughs/first-wpf-program.md), [Mostrar dados numa janela WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Criar o projeto {#create-the-project}

1. Escolha **Ficheiro > Novo > Solução**.
2. Escreva `openavalon` na caixa de pesquisa e selecione a **Aplicação WPF** em C# do OpenAvalon.
3. Introduza o nome de projeto `HelloWpf` e escolha uma localização.
4. Defina a opção **Framework** para a versão do .NET que tem.
5. Escolha **Criar**.

## Utilizar antes um projeto Microsoft WPF {#switch-to-librewpf}

O outro modelo **Aplicação WPF** cria um projeto para o WPF da Microsoft, que só funciona em Windows. Uma linha muda isso: clique com o botão direito no projeto no painel **Projetos**, escolha **Editar ficheiro de projeto** e altere a primeira linha de `<Project Sdk="Microsoft.NET.Sdk">` para:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

O número depois da barra é a versão. O [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) apresenta versões mais recentes. [Migrar um programa](migrating.md) tem mais sobre isto.

## Adicionar algum texto {#add-some-text}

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

1. Escolha **Compilar > Compilar solução**. A primeira compilação transfere os pacotes, o que pode demorar alguns minutos.
2. Selecione o separador **Design** de `MainWindow.xaml`. Mostra a janela com o seu texto:

   ![A vista de design mostra a janela com o respetivo texto](../../ui-framework/images/first-program.png)

3. Escolha **Depurar > Executar sem depurador**. A janela abre-se.

Até à primeira compilação, o editor pode assinalar tipos WPF e outros nomes como erros. A compilação transfere os pacotes e cria o código em falta, e depois as marcas desaparecem.

## Próximos passos {#next-steps}

- [Migrar um programa que já tenha](migrating.md).
- [Editar código](../manual/editor.md) e [Depuração](../manual/debugging.md) funcionam como em qualquer outro projeto.

Experimentei um projeto deste modelo numa versão de teste da 6.0.0 em macOS com Apple silicon e .NET 11, através da automação do IDE: abriu-se no designer e arrancou. Criei o projeto na linha de comandos, não na janela de diálogo. Com o OpenAvalon 12.0.0-preview.242 apenas o compilei em macOS. Em Windows, um projeto novo foi compilado e arrancado com a 12.0.0-preview.225. Não experimentei o Linux.
