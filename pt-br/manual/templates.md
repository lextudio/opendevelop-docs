# Tipos de projeto e linguagens

**Arquivo > Novo > Solução** abre a janela Novo Projeto. Os modelos dela vêm do SDK do .NET selecionado em **Ferramentas > Opções > Geral > .NET SDK**, portanto a lista é a que `dotnet new list` mostra para esse SDK. Os modelos que você adiciona com `dotnet new install` também aparecem.

A janela tem duas etapas: primeiro você escolhe um modelo, depois nomeia e configura o projeto. Esta página descreve a janela do OpenDevelop 6.0 no macOS. Versões mais antigas tinham uma única página.

## Etapa 1: escolher um modelo {#step-1-choose-a-template}

![A primeira etapa da janela Novo Projeto, com a pesquisa restrita a Console App](../../manual/images/new-project.png)

Cada modelo é listado com o ícone, a descrição e uma linha com as linguagens e tags, como `C# · F# · VB · Common · Console`. A linha abaixo da lista diz quantos modelos são mostrados.

- **Caixa de pesquisa.** Digite parte de um nome, um nome curto, uma descrição ou uma tag, como `console` ou `blazor`. A caixa mostra o atalho Ctrl+E, que não testei. Com `console`, a linha dizia "1 of 238 template(s) match." Quando o IDE é executado em outro idioma, os modelos do SDK têm nomes nesse idioma, se o SDK os tiver. A caixa então não encontra o nome em inglês, mas ainda encontra o nome curto, como `console`, `classlib`, `xunit` ou `webapi`.
- **Lado esquerdo.** **Tipo de projeto** restringe a lista a um grupo: **Console**, **Desktop**, **Web**, **Celular**, **Biblioteca**, **Teste**, **Nuvem e serviços**, **AI** ou **Outros**. **Plataforma** a restringe aos modelos para **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** ou **Tizen**. **Todos os tipos de projeto** mostra tudo; no build usado nesta página, eram 55 entradas. Depois que você cria um projeto, uma entrada **Recentes** no topo lista os modelos que você usou. A janela também lembra o grupo que você escolheu por último.
- **Caixa de linguagem.** A caixa ao lado do campo de pesquisa filtra por linguagem. Ela começa em **Todas as linguagens**. Não pude verificar quais opções ela oferece, porque a ferramenta de teste não consegue ler a lista aberta.

Selecione um modelo e escolha **Avançar**.

## Etapa 2: configurar o projeto {#step-2-set-up-the-project}

![A segunda etapa da janela Novo Projeto para Console App](../../manual/images/new-project-configure.png)

O título nomeia o modelo e a linguagem, por exemplo "Configure seu novo projeto: Console App (C#)".

1. Informe o **Nome do projeto** e verifique o **Local**, principalmente na primeira vez. O **Nome da solução** segue o nome do projeto, a menos que você o altere. A linha na parte inferior, **Criar em**, mostra a pasta que será criada.
2. Deixe **Criar diretório para a solução** selecionado para colocar o arquivo da solução em uma pasta própria.
3. **Linguagem** mostra a linguagem do modelo, com a versão do .NET, como `C# (.NET 10)`.
4. Defina as **Opções do modelo** se precisar. Elas são as opções do próprio modelo. O Console App, por exemplo, oferece **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** e **Enable native AOT publish**. **Opções adicionais do modelo (avançado)** aceita quaisquer outras opções como você as digitaria depois de `dotnet new`.
5. Escolha **Criar**. Com o nome do projeto vazio, o botão fica desabilitado. **Voltar** retorna à primeira etapa.

Quando escolhi **Criar**, o OpenDevelop gravou `HelloWorld.slnx` e a pasta do projeto. Antes de abrir a solução, ele perguntou se eu confio na pasta; consulte [Seu primeiro projeto](first-project.md#open-a-project-you-already-have).

## Projetos que não são do .NET {#folder-projects}

A partir da versão 6.0.1, Novo Projeto também pode criar um projeto que uma solução não comporta, como um do Lazarus. O próprio OpenDevelop não tem um modelo assim; ele vem de uma extensão ou é um que você adicionou com `dotnet new install`.

Com um modelo assim, o OpenDevelop não grava nenhuma solução e oculta os campos da solução. O novo projeto é aberto como pasta, como em [Abrir uma pasta](projects.md#open-a-folder). Deixe **Criar diretório para o projeto** marcado para colocar o projeto em uma pasta com o nome dele; sem a marcação, os arquivos vão direto para o local. Esses modelos não são listados quando você adiciona um projeto a uma solução aberta.

Se você escrever um modelo assim, coloque a marca `"opens": "folder"` no `template.json` dele.

## Qual modelo para qual trabalho {#which-template-for-which-job}

| Você quer | Procure |
|---|---|
| Um programa de linha de comando | **Console App** |
| Uma biblioteca para compartilhar código | **Class Library** |
| Um aplicativo de desktop do Windows | **WPF Application** ou **Windows Forms App**; consulte [Frameworks de interface](../ui-framework/README.md) |
| Um aplicativo WPF para Windows, macOS e Linux | **WPF Application (OpenAvalon)**. Testado no macOS: compila, inicia com F5 e abre no designer |
| Um site ou serviço web | Modelos **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Testes | Projetos de teste **xUnit**, **MSTest** ou **NUnit**; consulte [Testes de unidade](unit-testing.md) |
| Um aplicativo para telefone ou multiplataforma | **.NET MAUI**, **Avalonia**, **Uno Platform** |

A partir da 6.0.1, no macOS e no Linux os modelos de WPF e Windows Forms da Microsoft ficam no fim da lista, são marcados como **Somente Windows** e indicam o modelo do OpenAvalon que funciona em qualquer lugar. Quando você cria um projeto desses neles, o OpenDevelop pergunta se deve adicionar `EnableWindowsTargeting`, de que o projeto precisa para ser compilado fora do Windows. **Cancelar** volta para a janela.

Os designers do WPF e do Windows Forms são descritos em [Designers visuais](designers.md).
