# Testes de unidade

O painel **Testes de unidade** encontra os testes na sua solução, executa-os e mostra quais passaram. Está à esquerda, junto ao painel **Projetos**. Se não estiver visível, abra-o no menu **Ver**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Testar o seu código](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Utilizar o Microsoft.Testing.Platform {#microsoft-testing-platform}

O painel executa os testes através do [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), o executor de testes incorporado no próprio projeto de teste. O executor VSTest mais antigo não é suportado. Isso tem uma consequência para os modelos de projeto: os modelos **xUnit Test Project**, **MSTest Test Project** e **NUnit Test Project** do SDK .NET 10 criam projetos VSTest. O painel apresenta os respetivos testes a partir do código-fonte, mas não os consegue executar e indica-o, com uma ligação para esta secção.

### Um projeto novo {#a-new-project}

Os modelos de SDK .NET mais recentes podem oferecer o executor correto como opção na janela Novo projeto, como uma opção xUnit v3 ou uma opção de executor de testes para MSTest e NUnit. Escolha-a aí. Os modelos do .NET 10 não têm essa opção para xUnit e NUnit, por isso altere o ficheiro de projeto depois de criar o projeto.

### Um projeto VSTest existente {#an-existing-vstest-project}

Altere o ficheiro de projeto da forma seguinte e defina `OutputType` como `Exe` nos três casos:

- **xUnit:** referencie `xunit.v3` em vez de `xunit` e defina `UseMicrosoftTestingPlatformRunner` como `true`. Remova as referências a `Microsoft.NET.Test.Sdk` e `xunit.runner.visualstudio`.
- **MSTest:** defina `EnableMSTestRunner` como `true`.
- **NUnit:** defina `EnableNUnitRunner` como `true`.

Depois compile a solução. O painel deteta o projeto após a compilação.

No OpenDevelop 6.0.0 e versões anteriores, o painel não vê a alteração até fechar a solução e abri-la novamente.

## Executar testes {#run-tests}

![O painel Testes de unidade após uma execução bem-sucedida](../../manual/images/unit-tests.png)

Compile primeiro a solução, porque o painel apresenta os testes da última compilação. Depois utilize o menu **Análise > Teste**:

| Para fazer isto | Comando |
|---|---|
| Executar todos os testes da solução | **Análise > Teste > Executar todos os testes** |
| Executar os testes de um projeto | **Análise > Teste > Executar os testes do projeto atual** |
| Parar uma execução | **Análise > Teste > Parar testes** |

Os mesmos comandos estão na barra de ferramentas do painel. Para executar apenas alguns testes, clique com o botão direito num projeto, classe ou teste no painel e escolha **Executar testes**.

Um círculo verde é um teste que passou e um vermelho um teste que falhou. A linha no fundo do painel conta-os. O painel **Saída**, na respetiva categoria **Testes de unidade**, tem o texto da execução, com uma linha por cada teste.

## Depurar um teste {#debug-a-test}

Clique com o botão direito num teste no painel e escolha **Executar com o depurador**. O depurador para nos pontos de interrupção que definiu, como num programa, e na linha do teste onde uma asserção falha. Consulte [Depuração](debugging.md).

## Ir para um teste {#go-to-a-test}

Clique com o botão direito num teste no painel e escolha **Ir para a definição** para abrir o respetivo código-fonte.

## Opções {#options}

**Ferramentas > Opções > Ferramentas > Testes de unidade** tem as opções do painel.
