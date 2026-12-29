<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Gerar código com um modelo

Deixe um modelo T4 escrever código que seria cansativo escrever à mão.

Este é o guia passo a passo **Gerar código com um modelo** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um programa {#create}

Escolha "Arquivo > Novo > Solução". Na janela, escolha "Aplicativo do Console" (Console App), digite um nome e crie a solução.

## 2. Escrever o modelo {#template}

Clique com o botão direito no projeto, no painel "Projetos", e escolha "Adicionar > Novo Item". Escolha "Text Template (.tt)", dê a ele o nome Planets.tt e substitua o texto do arquivo por estas linhas:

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

O texto entre \<# e #> é código C# que é executado. Todo o resto vai para o resultado.

Salve o arquivo e depois marque esta etapa como concluída.

## 3. Executar o modelo {#process}

O comando executa todos os modelos da solução e grava Planets.cs ao lado de Planets.tt. Salvar o modelo faz o mesmo.

Botão no IDE: **Processar Modelos T4**

## 4. Usar o código gerado {#use}

Substitua o texto de Program.cs por esta linha e pressione F5. O programa mostra Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Adicione um planeta ao modelo e salve-o, e a classe também passa a tê-lo. Nunca altere Planets.cs à mão.

## Saiba mais {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
