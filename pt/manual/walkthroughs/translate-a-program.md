<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Traduzir um programa

Guarde os textos de um programa num ficheiro próprio e traduza-os no Tradutor.

Este é o guia passo a passo **Traduzir um programa** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um programa {#create}

Escolha "Ficheiro > Novo > Solução". Na janela, escolha "Console App", introduza um nome e crie a solução.

## 2. Pôr os textos num ficheiro {#texts}

Clique com o botão direito no projeto, escolha "Adicionar > Novo item" e crie um ficheiro de recursos vazio com o nome Text.resx. Abra-o como texto e adicione estas linhas acima de \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Depois marque este passo como concluído.

## 3. Adicionar uma língua {#language}

Crie um segundo ficheiro de recursos vazio com o nome Text.fr.resx. As letras antes de .resx indicam a língua; fr é o francês.

Depois marque este passo como concluído.

## 4. Traduzir {#translate}

Abra Text.fr.resx e escolha o separador "Tradutor". Greeting aparece na lista como "Por traduzir". Selecione-o, escreva a tradução e guarde o ficheiro:

```text
Bonjour, {0} !
```

Se deixar de fora a parte entre chavetas, o Tradutor assinala um problema.

Depois marque este passo como concluído.

## 5. Utilizar a tradução {#run}

Substitua o texto de Program.cs (Program.vb) por estas linhas e prima F5. O programa cumprimenta em francês:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Sem a linha com CurrentUICulture, um programa segue a língua do sistema.

## 6. Continuar a aprender {#more}

Um projeto de tradução mostra os textos de muitos ficheiros numa só lista, mantém os termos iguais e regista quem reviu um texto.

[Abrir o manual](../../../manual/translation-projects.md)

## Saber mais {#read-more}

- [Translate .resx files](../../../manual/translator.md)
