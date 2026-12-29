<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Seu primeiro programa de console

Escreva um jogo de adivinhar um número, jogue e olhe por dentro.

Este é o guia passo a passo **Seu primeiro programa de console** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Criar um programa de console {#create}

Escolha "Aplicativo do Console" (Console App), digite um nome e crie a solução.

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

Pressione F5. O programa pede um número no painel "Terminal". Clique lá, digite um número e pressione Enter, até acertar.

Botão no IDE: **Iniciar depuração**

## 4. Parar em um ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com int.TryParse para definir um ponto de interrupção e pressione F5. O programa para nessa linha. Aponte para secret e você saberá o número antes de adivinhar. F5 continua, F10 vai para a próxima linha.

## Saiba mais {#read-more}

- [Seu primeiro projeto](../first-project.md)
- [Depuração](../debugging.md)
