<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Testar C# na hora

Execute linhas avulsas de C# sem um projeto e envie código de um arquivo.

Este é o guia passo a passo **Testar C# na hora** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Abrir o C# Interactive {#open}

O C# Interactive abre no painel "Terminal" e executa cada linha assim que você a digita.

Botão no IDE: **C# Interactive**

## 2. Ver valores {#values}

Digite estas linhas e pressione Enter depois de cada uma:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

A segunda linha mostra 55. Sem ponto e vírgula no final, o C# Interactive mostra o valor da linha.

Depois marque esta etapa como concluída.

## 3. Escrever uma função {#function}

Digite estas linhas. Uma entrada incompleta continua na linha seguinte:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

A última linha mostra "cba". O que você define continua disponível para as próximas linhas.

Depois marque esta etapa como concluída.

## 4. Enviar código de um arquivo {#send}

Abra um arquivo C#, selecione algumas linhas e pressione Alt+Enter. O C# Interactive as executa. Ele não conhece os outros arquivos do projeto nem os pacotes dele.

Depois marque esta etapa como concluída.

## 5. Conhecer os comandos {#commands}

\#help lista os comandos, #reset esquece tudo, Tab completa um nome, Alt+Up traz de volta uma entrada anterior e Ctrl+C interrompe um código que demora demais.

Depois marque esta etapa como concluída.

## Saiba mais {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
