<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Usar um pacote NuGet

Encontre uma biblioteca escrita por outras pessoas, adicione-a ao seu programa e utilize-a.

Este é o guia passo a passo **Usar um pacote NuGet** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Criar um programa {#create}

Escolha "Ficheiro > Novo > Solução". Na janela, escolha "Console App", introduza um nome e crie a solução.

## 2. Adicionar um pacote {#add}

Procure Humanizer.Core no separador "Disponíveis" e selecione a linha "Humanizer Locale (en)". O lado direito mostra o ID Humanizer.Core, quem escreveu o pacote e a respetiva licença. Escolha "Adicionar" na linha.

Botão no IDE: **Gerir pacotes**

## 3. Ver o que mudou {#look}

Clique com o botão direito no projeto e escolha "Editar ficheiro de projeto". Uma linha com PackageReference indica o pacote e a versão. Todas as pessoas que compilam o projeto recebem o mesmo pacote.

Depois marque este passo como concluído.

## 4. Utilizar o pacote {#use}

Substitua o texto de Program.cs (Program.vb) por estas linhas:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Depois marque este passo como concluído.

## 5. Executar o programa {#run}

Prima F5. O programa mostra "3 hours ago" e "5 cases".

## 6. Manter o pacote atualizado {#update}

"Gerir pacotes" lista os pacotes do projeto no separador "Instalados", onde pode remover um deles. O separador "Atualizações" mostra versões mais recentes.

Depois marque este passo como concluído.

## Saber mais {#read-more}

- [NuGet packages](../../../manual/packages.md)
