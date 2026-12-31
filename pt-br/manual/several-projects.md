# Vários projetos em uma solução

Um programa real muitas vezes tem mais de um projeto: um aplicativo e uma biblioteca de classes que ele usa. Esta página cria exatamente isso e o executa. Para os outros comandos do painel **Projetos**, consulte [Projetos e soluções](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Trabalhar com vários projetos](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Começar com o aplicativo {#start-with-the-app}

Crie um **Console App** chamado `App` como em [Seu primeiro projeto](first-project.md). A solução dele é `App.slnx`.

## Adicionar uma biblioteca de classes {#add-a-class-library}

Clique com o botão direito na solução no painel **Projetos** e escolha **Adicionar > Novo Projeto...** para adicionar um segundo projeto, por exemplo uma **Class Library** chamada `Lib`. **Adicionar > Projeto Existente...** adiciona um projeto que já está no disco. Para esta página, a biblioteca foi criada fora do IDE e adicionada a `App.slnx`; a etapa **Novo Projeto** não foi executada.

Dê uma classe à biblioteca:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

A biblioteca precisa ter como destino a mesma versão do .NET que o aplicativo ou uma mais antiga. Se tiver como destino uma mais nova, a compilação para com `NU1201: Project Lib is not compatible with net10.0`. Altere `TargetFramework` no arquivo de projeto da biblioteca para a versão do aplicativo. O modelo de aplicativo de console oferece o .NET 10 se o runtime dele estiver instalado, e o modelo Class Library pode oferecer o .NET 11, portanto verifique.

## Adicionar a referência {#add-the-reference}

1. Clique com o botão direito no projeto `App` e escolha **Adicionar Referência**, ou selecione-o e escolha **Projeto > Adicionar Referência**.
2. Na janela **Adicionar Referência - App**, a guia **Projetos** lista os outros projetos da solução. Marque a caixa de seleção de `Lib`.
3. Escolha **Adicionar**.

`App.csproj` agora tem uma linha `<ProjectReference Include="../Lib/Lib.csproj" />`. A guia **Procurar**, em vez disso, adiciona um assembly do disco. Se a solução não tiver outro projeto, a guia **Projetos** informa isso.

## Usá-la e executar {#use-it-and-run}

Substitua o código de `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Escolha **Compilar > Compilar Solução**. A compilação cria primeiro `Lib` e depois `App`, porque `App` faz referência a ela. Execute `App` com **Depurar > Executar sem depuração**. O programa imprime `Hello, OpenDevelop!`.

## Qual projeto inicia {#which-project-starts}

A execução e a depuração iniciam o projeto de inicialização, aqui `App`. Uma biblioteca não pode ser iniciada. Para alterar o projeto de inicialização, ou para iniciar vários programas juntos, consulte [O projeto de inicialização](projects.md#the-startup-project).
