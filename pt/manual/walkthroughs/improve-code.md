<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Ler e melhorar código

Oriente-se no código, mude o nome de um método em todo o lado e deixe o editor alterar código por si.

Este é o guia passo a passo **Ler e melhorar código** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Criar um programa {#create}

Crie um programa de consola em C# e substitua o texto de Program.cs por estas linhas:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Ir para a definição {#definition}

Mantenha Ctrl premida e clique em Sum na linha que começa por Console. O cursor vai para o método. Ctrl+Enter faz o mesmo.

Depois marque este passo como concluído.

## 3. Descobrir onde algo é utilizado {#references}

Ponha o cursor em items e prima F12. O painel "Resultados da pesquisa" lista todas as utilizações na solução. Um duplo clique leva-o até lá.

Depois marque este passo como concluído.

## 4. Mudar o nome de um método {#rename}

Ponha o cursor em Sum, prima Ctrl+R e introduza Total. A chamada também muda, em todos os ficheiros da solução.

Depois marque este passo como concluído.

## 5. Utilizar a lâmpada {#bulb}

Ponha o cursor em foreach. Aparece uma lâmpada; clique nela para ver o que o editor pode alterar por si, por exemplo transformar o ciclo num ciclo for. Ctrl+Z anula a alteração.

Depois marque este passo como concluído.

## 6. Arrumar o código {#format}

Retire alguns espaços no início das linhas e prima Ctrl+Shift+I. O editor volta a pô-los. "Ferramentas > Opções > Editor de texto > Comportamento" permite fazê-lo sempre que guardar.

Depois marque este passo como concluído.

## Saber mais {#read-more}

- [Editing code](../../../manual/editor.md)
