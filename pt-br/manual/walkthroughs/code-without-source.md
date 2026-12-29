<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Ver código sem ter o código-fonte

Leia como uma biblioteca funciona e entre nela com o depurador.

Este é o guia passo a passo **Ver código sem ter o código-fonte** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um programa {#create}

Crie um programa de console e substitua o texto de Program.cs (Program.vb) por estas linhas:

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

Segure Ctrl e clique em Join. O OpenDevelop converte a biblioteca compilada do .NET de volta para C# e abre o método. A guia tem um cadeado: você pode ler esse código, mas não alterá-lo. A biblioteca é grande, por isso a primeira vez demora um pouco.

Depois marque esta etapa como concluída.

## 3. Explorar a biblioteca {#browse}

O painel "Projetos" mostra a biblioteca como um projeto somente leitura, com seus namespaces e tipos. "Ir para definição" e "Achar referências" funcionam nela como no seu próprio código. Clique com o botão direito em um método e escolha "Mostrar IL" para ver o que o computador executa.

Depois marque esta etapa como concluída.

## 4. Permitir a entrada em bibliotecas {#justmycode}

Abra "Ferramentas > Opções > Depuração" e desative "Usar o recurso 'Just My Code' para passo a passo". Essa opção mantém o depurador no seu próprio código, por isso ative-a de novo no final.

Depois marque esta etapa como concluída.

## 5. Entrar na biblioteca {#step}

Clique na margem à esquerda da linha com Join para definir um ponto de interrupção e pressione F5. Quando o programa parar, F11 entra na biblioteca e Shift+F11 sai dela. A primeira entrada em uma biblioteca pode demorar um minuto ou mais.

## 6. Abrir qualquer arquivo .NET {#assembly}

Escolha um .dll, um .exe ou um pacote NuGet. Não é preciso ter uma solução. "Salvar como projeto C#", no menu de contexto, grava todo o código em uma pasta.

Botão no IDE: **Abrir um assembly**

## Saiba mais {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Depuração](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
