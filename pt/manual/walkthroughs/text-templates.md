<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Gerar código com um modelo

Deixe um modelo T4 escrever código que seria aborrecido escrever à mão.

Este é o guia passo a passo **Gerar código com um modelo** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um programa {#create}

Escolha "Ficheiro > Novo > Solução". Na janela, escolha "Console App", introduza um nome e crie a solução.

## 2. Escrever o modelo {#template}

Clique com o botão direito no projeto, no painel "Projetos", e escolha "Adicionar > Novo item". Escolha "Text Template (.tt)", dê-lhe o nome Planets.tt e substitua o texto do ficheiro por estas linhas:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

O texto entre \<# e #> é código C# que é executado. Tudo o resto vai para o resultado.

Guarde o ficheiro e depois marque este passo como concluído.

## 3. Executar o modelo {#process}

O comando executa todos os modelos da solução e escreve Planets.cs ao lado de Planets.tt. Guardar o modelo faz o mesmo.

Botão no IDE: **Processar modelos T4**

## 4. Utilizar o código gerado {#use}

Substitua o texto de Program.cs por esta linha e prima F5. O programa mostra Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Adicione um planeta ao modelo e guarde-o, e a classe também passa a tê-lo. Nunca altere Planets.cs à mão.

## Saber mais {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
