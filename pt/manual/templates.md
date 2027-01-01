# Tipos de projeto e linguagens

**Ficheiro > Novo > Solução** abre a janela Novo projeto. Os respetivos modelos vêm do SDK .NET selecionado em **Ferramentas > Opções > Geral > SDK .NET**, pelo que a lista é a que o `dotnet new list` mostra para esse SDK. Os modelos que adicionar com `dotnet new install` também aparecem.

A janela tem dois passos: primeiro escolhe um modelo, depois dá um nome e configura o projeto. Esta página descreve a janela do OpenDevelop 6.0 em macOS. As versões mais antigas tinham uma única página.

## Passo 1: escolher um modelo {#step-1-choose-a-template}

![O primeiro passo da janela Novo projeto, com a pesquisa restringida a Console App](../../manual/images/new-project.png)

Cada modelo é apresentado com o respetivo ícone, a descrição e uma linha com as linguagens e etiquetas, como `C# · F# · VB · Common · Console`. A linha abaixo da lista diz quantos modelos são mostrados.

- **Caixa de pesquisa.** Escreva parte de um nome, um nome curto, uma descrição ou uma etiqueta, como `console` ou `blazor`. A caixa mostra o atalho Ctrl+E, que não experimentei. Com `console`, a linha dizia "1 de 238 modelo(s) correspondem." Quando o IDE é executado noutra língua, os modelos do SDK têm nomes nessa língua, se o SDK os tiver. A caixa não encontra então o nome em inglês, mas continua a encontrar o nome curto, como `console`, `classlib`, `xunit` ou `webapi`.
- **Lado esquerdo.** **Tipo de projeto** restringe a lista a um grupo: **Consola**, **Ambiente de trabalho**, **Web**, **Dispositivos móveis**, **Biblioteca**, **Teste**, **Nuvem e serviços**, **AI** ou **Outros**. **Plataforma** restringe-a aos modelos para **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** ou **Tizen**. **Todos os tipos de projeto** mostra tudo; na compilação utilizada para esta página eram 55 entradas. Depois de ter criado um projeto, uma entrada **Recentes** no topo apresenta os modelos que utilizou. A janela também memoriza o grupo que escolheu por último.
- **Caixa de linguagem.** A caixa junto ao campo de pesquisa filtra por linguagem. Começa em **Todas as linguagens**. Não pude verificar que opções oferece, porque a ferramenta de teste não consegue ler a lista aberta.

Selecione um modelo e escolha **Seguinte**.

## Passo 2: configurar o projeto {#step-2-set-up-the-project}

![O segundo passo da janela Novo projeto para Console App](../../manual/images/new-project-configure.png)

O título indica o modelo e a respetiva linguagem, por exemplo "Configure o novo projeto: Console App (C#)".

1. Introduza o **Nome do projeto** e verifique a **Localização**, especialmente da primeira vez. O **Nome da solução** segue o nome do projeto, a menos que o altere. A linha no fundo, **Create in**, mostra a pasta que será criada.
2. Deixe **Criar diretório para a solução** assinalado para colocar o ficheiro de solução numa pasta própria.
3. **Linguagem** mostra a linguagem do modelo, com a versão do .NET, como `C# (.NET 10)`.
4. Defina as **Opções do modelo**, se precisar. São as opções do próprio modelo. A Console App, por exemplo, oferece **Framework**, **Target framework override**, **Versão da linguagem**, **Skip restore**, **Do not use top-level statements** e **Enable native AOT publish**. **Opções adicionais do modelo (avançadas)** aceita quaisquer outras opções, tal como as escreveria após `dotnet new`.
5. Escolha **Criar**. Com o nome do projeto vazio, o botão fica desativado. **Anterior** regressa ao primeiro passo.

Quando escolhi **Criar**, o OpenDevelop escreveu `HelloWorld.slnx` e a pasta do projeto. Antes de abrir a solução, perguntou se confio na pasta; consulte [O seu primeiro projeto](first-project.md#open-a-project-you-already-have).

## Projetos que não são .NET {#folder-projects}

A partir da versão 6.0.1, Novo Projeto também pode criar um projeto que uma solução não pode conter, como um do Lazarus. O próprio OpenDevelop não tem um modelo assim; vem de uma extensão ou é um que adicionou com `dotnet new install`.

Com um modelo assim, o OpenDevelop não grava nenhuma solução e oculta os campos da solução. O novo projeto abre como pasta, tal como em [Abrir uma pasta](projects.md#open-a-folder). Deixe **Criar diretório para o projeto** selecionado para colocar o projeto numa pasta com o seu nome; sem a seleção, os ficheiros vão diretamente para a localização. Estes modelos não são listados quando adiciona um projeto a uma solução aberta.

Se escrever um modelo assim, coloque a etiqueta `"opens": "folder"` no respetivo `template.json`.

## Que modelo para que tarefa {#which-template-for-which-job}

| Pretende | Procure |
|---|---|
| Um programa de linha de comandos | **Console App** |
| Uma biblioteca para partilhar código | **Biblioteca de classes** |
| Uma aplicação de ambiente de trabalho Windows | **Aplicação WPF** ou **Windows Forms App**; consulte [Frameworks de interface](../ui-framework/README.md) |
| Uma aplicação WPF para Windows, macOS e Linux | **WPF Application (OpenAvalon)**. Experimentado em macOS: compila, arranca com F5 e abre no designer |
| Um site ou serviço Web | Modelos **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Testes | Projetos de teste **xUnit**, **MSTest** ou **NUnit**; consulte [Testes de unidade](unit-testing.md) |
| Uma aplicação para telemóvel ou multiplataforma | **.NET MAUI**, **Avalonia**, **Uno Platform** |

A partir da 6.0.1, no macOS e no Linux os modelos de WPF e Windows Forms da Microsoft ficam no fim da lista, estão marcados como **Apenas Windows** e indicam o modelo do OpenAvalon que funciona em todo o lado. Quando cria aí um projeto desses, o OpenDevelop pergunta se deve adicionar `EnableWindowsTargeting`, de que o projeto precisa para ser compilado fora do Windows. **Cancelar** volta à janela.

Os designers para WPF e Windows Forms são descritos em [Designers visuais](designers.md).
