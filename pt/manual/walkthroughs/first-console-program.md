<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# O seu primeiro programa de consola

Escreva um jogo de adivinhar um número, jogue e veja-o por dentro.

Este é o guia passo a passo **O seu primeiro programa de consola** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Criar um programa de consola {#create}

Escolha "Console App", introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Escrever o jogo {#write}

Abra Program.cs no painel "Projetos" e substitua o texto por estas linhas:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Um número de 1 a 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Pequeno demais" : guess > secret ? "Grande demais" : "Certo!");
}
```

## 3. Executar o programa {#run}

Prima F5. O programa pede um número no painel "Terminal". Clique aí, escreva um número e prima Enter, até acertar.

Botão no IDE: **Iniciar depuração**

## 4. Parar num ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com int.TryParse para definir um ponto de interrupção e prima F5. O programa para nessa linha. Aponte para secret e saberá o número antes de adivinhar. F5 continua, F10 vai para a linha seguinte.

## Saber mais {#read-more}

- [O seu primeiro projeto](../first-project.md)
- [Depuração](../debugging.md)
