# Testes de unidade

O painel **Testes de unidade** encontra os testes na sua solução, executa-os e mostra quais passaram. Ele fica à esquerda, ao lado do painel **Projetos**. Se não estiver visível, abra-o pelo menu **Exibir**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Testar seu código](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Usar o Microsoft.Testing.Platform {#microsoft-testing-platform}

O painel executa os testes por meio do [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro), o executor de testes que está incorporado ao próprio projeto de teste. O executor VSTest, mais antigo, não é suportado. Isso tem uma consequência para os modelos de projeto: os modelos **xUnit Test Project**, **MSTest Test Project** e **NUnit Test Project** do SDK do .NET 10 criam projetos VSTest. O painel lista os testes deles a partir do código-fonte, mas não consegue executá-los e informa isso, com um link para esta seção.

### Um projeto novo {#a-new-project}

Os modelos de SDKs do .NET mais novos podem oferecer o executor certo como uma opção na janela Novo Projeto, como uma escolha de xUnit v3 ou uma opção de executor de testes para MSTest e NUnit. Escolha-o ali. Os modelos do .NET 10 não têm essa opção para xUnit e NUnit, portanto altere o arquivo de projeto depois de criá-lo.

### Um projeto VSTest existente {#an-existing-vstest-project}

Altere o arquivo de projeto da seguinte forma e defina `OutputType` como `Exe` nos três casos:

- **xUnit:** referencie `xunit.v3` em vez de `xunit` e defina `UseMicrosoftTestingPlatformRunner` como `true`. Remova as referências `Microsoft.NET.Test.Sdk` e `xunit.runner.visualstudio`.
- **MSTest:** defina `EnableMSTestRunner` como `true`.
- **NUnit:** defina `EnableNUnitRunner` como `true`.

Depois compile a solução. O painel reconhece o projeto após a compilação.

No OpenDevelop 6.0.0 e anteriores, o painel não vê a alteração até que você feche a solução e a abra novamente.

## Executar testes {#run-tests}

![O painel Testes de unidade após uma execução bem-sucedida](../../manual/images/unit-tests.png)

Compile a solução primeiro, porque o painel lista os testes da última compilação. Depois use o menu **Análise > Teste**:

| Para fazer isto | Comando |
|---|---|
| Executar todos os testes da solução | **Análise > Teste > Executar todos os testes** |
| Executar os testes de um projeto | **Análise > Teste > Executar os testes no projeto corrente** |
| Parar uma execução | **Análise > Teste > Parar testes** |

Os mesmos comandos estão na barra de ferramentas do painel. Para executar apenas alguns testes, clique com o botão direito em um projeto, uma classe ou um teste no painel e escolha **Executar testes**.

Um círculo verde é um teste que passou e um vermelho é um teste que falhou. A linha na parte inferior do painel os conta. O painel **Saída**, na categoria **Testes de unidade**, tem o texto da execução, com uma linha para cada teste.

## Depurar um teste {#debug-a-test}

Clique com o botão direito em um teste no painel e escolha **Executar com depurador**. O depurador para nos pontos de interrupção que você definiu, como faz com um programa, e na linha do teste em que uma asserção falha. Consulte [Depuração](debugging.md).

## Ir para um teste {#go-to-a-test}

Clique com o botão direito em um teste no painel e escolha **Ir para definição** para abrir o código-fonte dele.

## Opções {#options}

**Ferramentas > Opções > Ferramentas > Testes de unidade** tem as opções do painel.
