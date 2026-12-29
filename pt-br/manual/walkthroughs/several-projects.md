<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Trabalhar com vários projetos

Coloque código em uma biblioteca própria e use-a no seu programa.

Este é o guia passo a passo **Trabalhar com vários projetos** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um programa {#create}

Escolha "Aplicativo do Console" (Console App), digite um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Adicionar uma biblioteca de classes {#library}

Clique com o botão direito na solução, no painel "Projetos", e escolha "Adicionar > Novo Projeto". Escolha "Biblioteca de Classes" (Class Library) e dê a ela o nome Greetings. A versão do .NET da biblioteca não pode ser mais nova que a do programa.

Depois marque esta etapa como concluída.

## 3. Escrever uma classe na biblioteca {#class}

Abra o arquivo Class1.cs (Class1.vb) de Greetings e substitua o texto por estas linhas:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public torna a classe visível para outros projetos.

Depois marque esta etapa como concluída.

## 4. Adicionar uma referência {#reference}

Clique com o botão direito no projeto do seu programa e escolha "Adicionar Referência". Na guia "Projetos", marque a caixa de seleção de Greetings e escolha "Adicionar".

Depois marque esta etapa como concluída.

## 5. Usar a biblioteca {#use}

Substitua o texto de Program.cs (Program.vb) por estas linhas:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Depois marque esta etapa como concluída.

## 6. Executar o programa {#run}

Pressione F5. O OpenDevelop compila Greetings primeiro, porque o programa faz referência a esse projeto, e depois inicia o programa. Para iniciar outro projeto, clique nele com o botão direito e escolha "Definir como projeto de inicialização".

Botão no IDE: **Iniciar depuração**

## Saiba mais {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projetos e soluções](../projects.md)
