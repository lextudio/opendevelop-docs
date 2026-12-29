<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Ler e melhorar código

Encontre-se no código, renomeie um método em todos os lugares e deixe o editor alterar código para você.

Este é o guia passo a passo **Ler e melhorar código** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Criar um programa {#create}

Crie um programa de console em C# e substitua o texto de Program.cs por estas linhas:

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

Segure Ctrl e clique em Sum na linha que começa com Console. O cursor vai para o método. Ctrl+Enter faz o mesmo.

Depois marque esta etapa como concluída.

## 3. Descobrir onde algo é usado {#references}

Coloque o cursor em items e pressione F12. O painel "Resultados da Pesquisa" lista todos os usos na solução. Um clique duplo leva você até lá.

Depois marque esta etapa como concluída.

## 4. Renomear um método {#rename}

Coloque o cursor em Sum, pressione Ctrl+R e digite Total. A chamada também muda, em todos os arquivos da solução.

Depois marque esta etapa como concluída.

## 5. Usar a lâmpada {#bulb}

Coloque o cursor em foreach. Aparece uma lâmpada; clique nela para ver o que o editor pode alterar para você, como transformar o laço em um laço for. Ctrl+Z desfaz a alteração.

Depois marque esta etapa como concluída.

## 6. Arrumar o código {#format}

Remova alguns espaços no início das linhas e pressione Ctrl+Shift+I. O editor os coloca de volta. "Ferramentas > Opções > Editor de Texto > Comportamento" permite fazer isso sempre que você salvar.

Depois marque esta etapa como concluída.

## Saiba mais {#read-more}

- [Editing code](../../../manual/editor.md)
