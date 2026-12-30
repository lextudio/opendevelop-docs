<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Trabalhar com vários projetos

Ponha código numa biblioteca própria e utilize-o no seu programa.

Este é o guia passo a passo **Trabalhar com vários projetos** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um programa {#create}

Escolha "Console App", introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Adicionar uma biblioteca de classes {#library}

Clique com o botão direito na solução, no painel "Projetos", e escolha "Adicionar > Novo projeto". Escolha "Class Library" e dê-lhe o nome Greetings. A versão do .NET da biblioteca não pode ser mais recente do que a do programa.

Depois marque este passo como concluído.

## 3. Escrever uma classe na biblioteca {#class}

Abra o ficheiro Class1.cs (Class1.vb) de Greetings e substitua o texto por estas linhas:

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

Depois marque este passo como concluído.

## 4. Adicionar uma referência {#reference}

Clique com o botão direito no projeto do seu programa e escolha "Adicionar referência". No separador "Projetos", selecione a caixa de verificação de Greetings e escolha "Adicionar".

Depois marque este passo como concluído.

## 5. Utilizar a biblioteca {#use}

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

Depois marque este passo como concluído.

## 6. Executar o programa {#run}

Prima F5. O OpenDevelop compila primeiro Greetings, porque o programa faz referência a esse projeto, e depois inicia o programa. Para iniciar outro projeto, clique nele com o botão direito e escolha "Indique como Projeto de Arranque".

Botão no IDE: **Iniciar depuração**

## Saber mais {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projetos e soluções](../projects.md)
