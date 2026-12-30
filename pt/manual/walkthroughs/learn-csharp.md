<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Aprender C#

Escreva um pequeno programa, execute-o e observe-o passo a passo.

Este é o guia passo a passo **Aprender C#** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Criar um programa de consola {#create}

Escolha "Console App", introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Escrever as primeiras linhas {#write}

Abra Program.cs no painel "Projetos" e substitua o texto por estas linhas:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Executar o programa {#run}

Prima F5. O programa pergunta o seu nome no painel "Terminal". Clique aí, escreva o seu nome e prima Enter.

Botão no IDE: **Iniciar depuração**

## 4. Repetir algo {#loop}

Adicione um ciclo no fim e prima F5 outra vez:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Mude o 3 para outro número e veja o que acontece. Depois marque este passo como concluído.

## 5. Observar o programa a trabalhar {#breakpoint}

Clique na margem à esquerda da linha do ciclo para definir um ponto de interrupção e prima F5. O programa para aí. Aponte para i ou name para ver o valor e prima F5 para continuar.

## 6. Continuar a aprender {#more}

A apresentação do C# da Microsoft explica a linguagem passo a passo. Pode experimentar os exemplos neste projeto.

[Abrir a apresentação do C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Saber mais {#read-more}

- [O seu primeiro projeto](../first-project.md)
- [Depuração](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
