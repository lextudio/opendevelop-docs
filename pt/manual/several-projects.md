# Vários projetos numa solução

Um programa real é muitas vezes mais do que um projeto: uma aplicação e uma biblioteca de classes que ela utiliza. Esta página compila exatamente isso e executa-o. Para os outros comandos do painel **Projetos**, consulte [Projetos e soluções](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Trabalhar com vários projetos](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Comece pela aplicação {#start-with-the-app}

Crie uma **Console App** chamada `App` como em [O seu primeiro projeto](first-project.md). A respetiva solução é `App.slnx`.

## Adicionar uma biblioteca de classes {#add-a-class-library}

Clique com o botão direito na solução no painel **Projetos** e escolha **Adicionar > Novo projeto** para adicionar um segundo projeto, por exemplo uma **Biblioteca de classes** chamada `Lib`. **Adicionar > Projeto existente** adiciona um projeto que já está em disco. Para esta página, a biblioteca foi criada fora do IDE e adicionada a `App.slnx`; o passo **Novo projeto** não foi executado.

Dê uma classe à biblioteca:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

A biblioteca tem de ter como destino a mesma versão do .NET da aplicação ou uma mais antiga. Se tiver como destino uma mais recente, a compilação para com `NU1201: Project Lib is not compatible with net10.0`. Altere `TargetFramework` no ficheiro de projeto da biblioteca para a versão da aplicação. O modelo de aplicação de consola oferece o .NET 10 se o respetivo runtime estiver instalado, e o modelo Biblioteca de classes pode oferecer o .NET 11, por isso verifique.

## Adicionar a referência {#add-the-reference}

1. Clique com o botão direito no projeto `App` e escolha **Adicionar referência**, ou selecione-o e escolha **Projeto > Adicionar referência**.
2. Na janela **Adicionar referência - App**, o separador **Projetos** apresenta os outros projetos da solução. Assinale a caixa de verificação de `Lib`.
3. Escolha **Adicionar**.

`App.csproj` tem agora uma linha `<ProjectReference Include="../Lib/Lib.csproj" />`. O separador **Procurar** adiciona antes uma assemblagem do disco. Se a solução não tiver outro projeto, o separador **Projetos** indica-o.

## Utilizá-la e executar {#use-it-and-run}

Substitua o código de `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Escolha **Compilar > Compilar solução**. A compilação cria primeiro `Lib` e depois `App`, porque `App` faz referência a ela. Execute `App` com **Depurar > Executar sem depurador**. O programa escreve `Hello, OpenDevelop!`.

## Que projeto arranca {#which-project-starts}

Executar e depurar arrancam o projeto de arranque, aqui `App`. Uma biblioteca não pode arrancar. Para mudar o projeto de arranque, ou arrancar vários programas juntos, consulte [O projeto de arranque](projects.md#the-startup-project).
