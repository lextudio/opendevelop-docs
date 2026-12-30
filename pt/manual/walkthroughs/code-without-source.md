<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Ver código sem ter o código-fonte

Leia como funciona uma biblioteca e entre nela com o depurador.

Este é o guia passo a passo **Ver código sem ter o código-fonte** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um programa {#create}

Crie um programa de consola e substitua o texto de Program.cs (Program.vb) por estas linhas:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Abrir o código de uma biblioteca {#open}

Mantenha Ctrl premida e clique em Join. O OpenDevelop volta a converter em C# a biblioteca compilada do .NET e abre o método. O separador tem um cadeado: pode ler este código, mas não alterá-lo. A biblioteca é grande, por isso a primeira vez demora um pouco.

Depois marque este passo como concluído.

## 3. Explorar a biblioteca {#browse}

O painel "Projetos" mostra a biblioteca como um projeto só de leitura, com os seus espaços de nomes e tipos. "Ir para a definição" e "Localizar referências" funcionam nela como no seu próprio código. Clique com o botão direito num método e escolha "Mostrar IL" para ver o que o computador executa.

Depois marque este passo como concluído.

## 4. Permitir entrar em bibliotecas {#justmycode}

Abra "Ferramentas > Opções > Depuração" e desative "Utilizar a funcionalidade 'Apenas o meu código' na execução passo a passo". Esta opção mantém o depurador no seu próprio código, por isso volte a ativá-la no fim.

Depois marque este passo como concluído.

## 5. Entrar na biblioteca {#step}

Clique na margem à esquerda da linha com Join para definir um ponto de interrupção e prima F5. Quando o programa parar, F11 entra na biblioteca e Shift+F11 volta a sair. A primeira entrada numa biblioteca pode demorar um minuto ou mais.

## 6. Abrir qualquer ficheiro .NET {#assembly}

Escolha um .dll, um .exe ou um pacote NuGet. Não é preciso uma solução. "Guardar como projeto C#", no menu de contexto, escreve todo o código numa pasta.

Botão no IDE: **Abrir uma assemblagem**

## Saber mais {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Depuração](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
