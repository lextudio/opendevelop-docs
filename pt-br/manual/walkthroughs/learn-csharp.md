<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Aprender C#

Escreva um pequeno programa, execute-o e observe-o passo a passo.

Este é o guia passo a passo **Aprender C#** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Criar um programa de console {#create}

Escolha "Aplicativo do Console" (Console App), digite um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Escrever as primeiras linhas {#write}

Abra Program.cs no painel "Projetos" e substitua o texto por estas linhas:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Executar o programa {#run}

Pressione F5. O programa pergunta seu nome no painel "Terminal". Clique lá, digite seu nome e pressione Enter.

Botão no IDE: **Iniciar depuração**

## 4. Repetir algo {#loop}

Adicione um laço no final e pressione F5 de novo:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Troque o 3 por outro número e veja o que acontece. Depois marque esta etapa como concluída.

## 5. Observar o programa em ação {#breakpoint}

Clique na margem à esquerda da linha do laço para definir um ponto de interrupção e pressione F5. O programa para ali. Aponte para i ou name para ver o valor e pressione F5 para continuar.

## 6. Continuar aprendendo {#more}

O tour do C# da Microsoft explica a linguagem passo a passo. Você pode testar os exemplos neste projeto.

[Abrir o tour do C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Saiba mais {#read-more}

- [Seu primeiro projeto](../first-project.md)
- [Depuração](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
