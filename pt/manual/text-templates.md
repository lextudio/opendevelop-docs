# Modelos de texto (T4)

Um modelo T4 é um ficheiro com a extensão `.tt` que escreve outro ficheiro: uma classe, uma lista de constantes, um ficheiro de texto. O suplemento **Text Templating** executa esses modelos no OpenDevelop. Execute todos os modelos da solução com **Ferramentas > Processar modelos T4**

Estes passos foram experimentados em macOS (Apple silicon) com um projeto Console App numa versão de teste da 6.0.0. Não experimentei a 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Gerar código com um modelo](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Configurar um modelo {#set-up-a-template}

O comando só executa modelos cujo item de projeto indique um gerador. Para obter um modelo assim, clique com o botão direito no projeto no painel **Projetos**, escolha **Adicionar > Novo item** e selecione **Text Template (.tt)**. O OpenDevelop escreve então o gerador no ficheiro de projeto. Segundo o código do programa, **Adicionar > Novo ficheiro** não o faz. Não experimentei nenhum dos dois.

Escrevi eu próprio as linhas, tal como o Visual Studio as escreve:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Sem o elemento `Generator`, o comando ignora o modelo, e o painel **Saída** indica que este não tem ferramenta personalizada. Os geradores são `TextTemplatingFileGenerator`, que executa o modelo, e `TextTemplatingFilePreprocessor`, que escreve uma classe (ver abaixo).

No teste, os ficheiros `.tt` e `.ttinclude` não eram apresentados no painel Projetos, por isso abra-os com **Ficheiro > Abrir**.

A partir da versão 6.0.1, `$(TargetDir)` e `$(TargetPath)` num modelo apontam para a saída de compilação do projeto.

## Executar um modelo {#run-a-template}

O modelo `Hello.tt` era:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Compilei o projeto uma vez e depois escolhi **Ferramentas > Processar modelos T4** O ficheiro `Hello.txt` apareceu junto ao modelo com as linhas `Line 1`, `Line 2` e `Line 3`. O texto de registo que o OpenDevelop escreve na sua consola não tinha erros. O ficheiro de saída começa com uma marca de ordem de bytes.

Notas do teste:

- O ficheiro de saída recebe a extensão da diretiva `output`. Um modelo sem essa diretiva escreveu um ficheiro `.cs`, a extensão dos ficheiros de código do projeto C#.
- Quando o modelo escreveu um ficheiro `.cs`, o OpenDevelop adicionou-o ao ficheiro de projeto como um item `Compile` com `DependentUpon` o modelo e `AutoGen` definido como `True`, e o ficheiro apareceu no painel Projetos.
- Um ficheiro `.ttinclude` foi lido com `<#@ include file="Common.ttinclude" #>`, e um bloco de funcionalidade de classe (`<#+ ... #>`) nele funcionou: um valor do ficheiro incluído apareceu na saída.
- O texto `$(ProjectName)` dentro do corpo do modelo foi escrito tal como está. Segundo o código do programa, os marcadores de projeto e solução como `$(ProjectDir)` são substituídos nos caminhos das diretivas; apenas experimentei o caso do texto.

## Guardar um modelo {#saving-a-template}

Abri `Hello.tt`, alterei `v1` para `v2` e guardei o ficheiro. `Hello.txt` continha então `v2` sem eu executar o comando novamente.

## Gerar uma classe que funciona em tempo de execução {#generate-a-class-that-runs-at-run-time}

Com o gerador `TextTemplatingFilePreprocessor`, a saída não é o texto, mas sim uma classe C#. Para um modelo `Pre.tt`, escreveu `Pre.cs` com o espaço de nomes `T4Demo` e uma classe `Pre`, com um método `TransformText()` e uma classe base `PreBase`. Não compilei um programa que a chame.

## Erros num modelo {#errors-in-a-template}

Um modelo com um erro de sintaxe (`<# int x = ; #>` na linha 2) não escreve nenhum ficheiro de saída. Guardar o modelo colocou uma entrada na **Lista de erros**: "Invalid expression term ';'", com o ficheiro `Broken.tt`, linha 2 e coluna 10. A categoria **Ferramenta personalizada** do painel **Saída** tinha a mesma mensagem, após a linha "Custom tool 'TextTemplatingFileGenerator' failed for" e o caminho do modelo.

Quando o erro estava num ficheiro incluído (`<#@ include file="Common.ttinclude" #>`), a entrada indicava `Common.ttinclude` e a linha nesse ficheiro. Depois de corrigir o erro e guardar novamente o modelo, a entrada desapareceu e o ficheiro de saída foi escrito.

## Não experimentado {#not-tried}

- Windows e Linux.
- O modelo **Text Template (.tt)** da janela Novo item e os comandos do botão direito do painel Projetos para um modelo.
- Modelos em Visual Basic e as diretivas `assembly` e `parameter`.
- Um modelo num projeto que não seja uma Console App.
