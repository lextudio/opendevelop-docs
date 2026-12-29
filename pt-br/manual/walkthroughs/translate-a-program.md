<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Traduzir um programa

Mantenha os textos de um programa em um arquivo próprio e traduza-os no Tradutor.

Este é o guia passo a passo **Traduzir um programa** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um programa {#create}

Escolha "Arquivo > Novo > Solução". Na janela, escolha "Aplicativo do Console" (Console App), digite um nome e crie a solução.

## 2. Colocar os textos em um arquivo {#texts}

Clique com o botão direito no projeto, escolha "Adicionar > Novo Item" e crie um arquivo de recursos vazio chamado Text.resx. Abra-o como texto e adicione estas linhas acima de \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Depois marque esta etapa como concluída.

## 3. Adicionar um idioma {#language}

Crie um segundo arquivo de recursos vazio chamado Text.fr.resx. As letras antes de .resx indicam o idioma; fr é francês.

Depois marque esta etapa como concluída.

## 4. Traduzir {#translate}

Abra Text.fr.resx e escolha a guia "Tradutor". Greeting aparece na lista como "Não traduzido". Selecione-o, escreva a tradução e salve o arquivo:

```text
Bonjour, {0} !
```

Se você deixar de fora a parte entre chaves, o Tradutor aponta um problema.

Depois marque esta etapa como concluída.

## 5. Usar a tradução {#run}

Substitua o texto de Program.cs (Program.vb) por estas linhas e pressione F5. O programa cumprimenta em francês:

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

Sem a linha com CurrentUICulture, um programa segue o idioma do sistema.

## 6. Continuar aprendendo {#more}

Um projeto de tradução mostra os textos de muitos arquivos em uma única lista, mantém os termos iguais e registra quem revisou um texto.

[Abrir o manual](../../../manual/translation-projects.md)

## Saiba mais {#read-more}

- [Translate .resx files](../../../manual/translator.md)
