<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Use um pacote NuGet

Encontre uma biblioteca escrita por outras pessoas, adicione-a ao seu programa e use-a.

Este é o guia passo a passo **Use um pacote NuGet** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Criar um programa {#create}

Escolha "Arquivo > Novo > Solução". Na janela, escolha "Aplicativo do Console" (Console App), digite um nome e crie a solução.

## 2. Adicionar um pacote {#add}

Pesquise Humanizer.Core na guia "Disponíveis" e selecione a linha "Humanizer Locale (en)". O lado direito mostra a ID Humanizer.Core, quem escreveu o pacote e a licença dele. Escolha "Adicionar" na linha.

Botão no IDE: **Gerenciar Pacotes**

## 3. Ver o que mudou {#look}

Clique com o botão direito no projeto e escolha "Editar Arquivo de Projeto". Uma linha com PackageReference indica o pacote e a versão. Todos que compilam o projeto recebem o mesmo pacote.

Depois marque esta etapa como concluída.

## 4. Usar o pacote {#use}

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

Depois marque esta etapa como concluída.

## 5. Executar o programa {#run}

Pressione F5. O programa mostra "3 hours ago" e "5 cases".

## 6. Manter o pacote atualizado {#update}

"Gerenciar Pacotes" lista os pacotes do projeto na guia "Instalados", onde você pode remover um deles. A guia "Atualizações" mostra versões mais novas.

Depois marque esta etapa como concluída.

## Saiba mais {#read-more}

- [NuGet packages](../../../manual/packages.md)
