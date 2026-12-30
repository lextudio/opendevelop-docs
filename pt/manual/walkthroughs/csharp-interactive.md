<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Experimentar logo o C#

Execute linhas soltas de C# sem projeto e envie código de um ficheiro.

Este é o guia passo a passo **Experimentar logo o C#** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Abrir o C# Interactive {#open}

O C# Interactive abre-se no painel "Terminal" e executa cada linha à medida que a introduz.

Botão no IDE: **C# Interactive**

## 2. Ver valores {#values}

Introduza estas linhas e prima Enter depois de cada uma:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

A segunda linha mostra 55. Sem ponto e vírgula no fim, o C# Interactive mostra o valor da linha.

Depois marque este passo como concluído.

## 3. Escrever uma função {#function}

Introduza estas linhas. Uma entrada incompleta continua na linha seguinte:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

A última linha mostra "cba". O que definir fica disponível para as linhas seguintes.

Depois marque este passo como concluído.

## 4. Enviar código de um ficheiro {#send}

Abra um ficheiro C#, selecione algumas linhas e prima Alt+Enter. O C# Interactive executa-as. Ele não conhece os outros ficheiros do projeto nem os pacotes dele.

Depois marque este passo como concluído.

## 5. Conhecer os comandos {#commands}

\#help lista os comandos, #reset esquece tudo, Tab completa um nome, Alt+Up traz de volta uma entrada anterior e Ctrl+C interrompe o código que demora demasiado.

Depois marque este passo como concluído.

## Saber mais {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
