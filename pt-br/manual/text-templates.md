# Modelos de texto (T4)

Um modelo T4 é um arquivo com a extensão `.tt` que escreve outro arquivo: uma classe, uma lista de constantes, um arquivo de texto. O suplemento **Text Templating** executa esses modelos no OpenDevelop. Execute todos os modelos da solução com **Ferramentas > Processar Modelos T4...**

Esses passos foram testados no macOS (Apple silicon) com um projeto Console App em uma versão de teste da 6.0.0. Não testei a 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Gerar código com um modelo](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Configurar um modelo {#set-up-a-template}

O comando só executa modelos cujo item de projeto nomeia um gerador. Para obter um modelo assim, clique com o botão direito no projeto no painel **Projetos**, escolha **Adicionar > Novo Item** e selecione **Text Template (.tt)**. O OpenDevelop então grava o gerador no arquivo de projeto. Segundo o código do programa, **Adicionar > Novo Arquivo** não o faz. Não testei nenhum dos dois.

Escrevi as linhas eu mesmo, como o Visual Studio as escreve:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Sem o elemento `Generator`, o comando ignora o modelo, e o painel **Saída** informa que ele não tem ferramenta personalizada. Os geradores são `TextTemplatingFileGenerator`, que executa o modelo, e `TextTemplatingFilePreprocessor`, que escreve uma classe (veja abaixo).

No teste, os arquivos `.tt` e `.ttinclude` não foram listados no painel Projetos, portanto abra-os com **Arquivo > Abrir**.

A partir da versão 6.0.1, `$(TargetDir)` e `$(TargetPath)` em um modelo apontam para a saída de compilação do projeto.

## Executar um modelo {#run-a-template}

O modelo `Hello.tt` era:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Compilei o projeto uma vez e depois escolhi **Ferramentas > Processar Modelos T4...** O arquivo `Hello.txt` apareceu ao lado do modelo com as linhas `Line 1`, `Line 2` e `Line 3`. O texto de log que o OpenDevelop escreve no console não tinha erros. O arquivo de saída começa com uma marca de ordem de byte.

Observações do teste:

- O arquivo de saída toma a extensão da diretiva `output`. Um modelo sem essa diretiva escreveu um arquivo `.cs`, a extensão de arquivo de código do projeto C#.
- Quando o modelo escreveu um arquivo `.cs`, o OpenDevelop o adicionou ao arquivo de projeto como um item `Compile` com `DependentUpon` o modelo e `AutoGen` definido como `True`, e o arquivo apareceu no painel Projetos.
- Um arquivo `.ttinclude` foi lido com `<#@ include file="Common.ttinclude" #>`, e um bloco de recursos de classe (`<#+ ... #>`) nele funcionou: um valor do arquivo de inclusão apareceu na saída.
- O texto `$(ProjectName)` dentro do corpo do modelo foi escrito como está. Segundo o código do programa, os marcadores de projeto e solução como `$(ProjectDir)` são substituídos nos caminhos das diretivas; testei apenas o caso do texto.

## Salvar um modelo {#saving-a-template}

Abri `Hello.tt`, mudei `v1` para `v2` e salvei o arquivo. `Hello.txt` passou então a conter `v2` sem que eu executasse o comando novamente.

## Gerar uma classe que é executada em tempo de execução {#generate-a-class-that-runs-at-run-time}

Com o gerador `TextTemplatingFilePreprocessor`, a saída não é o texto, mas uma classe C#. Para um modelo `Pre.tt`, ele escreveu `Pre.cs` com o namespace `T4Demo` e uma classe `Pre`, com um método `TransformText()` e uma classe base `PreBase`. Não compilei um programa que a chame.

## Erros em um modelo {#errors-in-a-template}

Um modelo com um erro de sintaxe (`<# int x = ; #>` na linha 2) não grava nenhum arquivo de saída. Salvar o modelo colocou uma entrada na **Lista de Erros**: "Invalid expression term ';'", com o arquivo `Broken.tt`, linha 2 e coluna 10. A categoria **Ferramenta Personalizada** do painel **Saída** tinha a mesma mensagem, depois da linha "Custom tool 'TextTemplatingFileGenerator' failed for" e do caminho do modelo.

Quando o erro estava em um arquivo incluído (`<#@ include file="Common.ttinclude" #>`), a entrada nomeava `Common.ttinclude` e a linha nesse arquivo. Depois que corrigi o erro e salvei o modelo novamente, a entrada sumiu e o arquivo de saída foi gravado.

## Não testado {#not-tried}

- Windows e Linux.
- O modelo **Text Template (.tt)** da janela Novo Item e os comandos do botão direito do painel Projetos para um modelo.
- Modelos em Visual Basic e as diretivas `assembly` e `parameter`.
- Um modelo em um projeto que não seja um Console App.
