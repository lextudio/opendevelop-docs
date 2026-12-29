<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Depuração avançada

Condições, pontos de log, exceções, threads, Hot Reload e mais.

Este é o guia passo a passo **Depuração avançada** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Prepare um programa {#prepare}

Crie um programa de console em C# e substitua o texto de Program.cs por estas linhas:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Pare só quando importa {#condition}

Clique na margem à esquerda da linha com total += Square(i) para definir um ponto de interrupção e depois clique nele com o botão direito. Escolha "Condicional", digite i == 50 e pressione F5. O programa para apenas na 50ª volta.

## 3. Examine e altere valores {#inspect}

Coloque o cursor em total e pressione Shift+F9. A "Inspeção Rápida" mostra o valor e também avalia expressões como total / i. No painel "Variáveis Locais" (Visualizar > Depurar > Variáveis Locais) você pode dar outro valor a i; o programa continua com ele.

## 4. Avance para onde quiser {#step}

F11 entra em Square, Shift+F11 sai dele, F10 passa por cima de uma chamada. Clique com o botão direito em uma linha e escolha "Executar até o cursor" para ir direto até lá, ou "Definir a próxima instrução" para continuar dali sem executar as linhas intermediárias.

## 5. Escreva na saída em vez de parar {#log}

Clique com o botão direito no ponto de interrupção, apague a condição, escolha "Log" e digite este texto:

```text
{i}: {total}
```

Pressione F5. O programa não para, e o painel "Saída" mostra os valores de cada volta.

## 6. Pare nas exceções {#exceptions}

O depurador para em uma exceção que ninguém trata e mostra um cartão com o tipo e a mensagem. Para parar também nas tratadas, ative "Pausar nas exceções gerenciadas" em Ferramentas > Opções > Depuração. "Escolher exceções" seleciona quais.

## 7. Veja threads e tarefas {#threads}

Com um programa em pausa, Visualizar > Depurar tem painéis para isso: "Pilhas paralelas" desenha as chamadas de todos os threads em uma só imagem, "Tarefas" lista o trabalho assíncrono ainda não concluído e "Threads" permite mudar para um thread ou congelá-lo.

## 8. Altere o código em execução {#hot-reload}

Pare o programa e substitua as linhas acima de Square por estas:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Pressione F5. Depois mude n \* n para n + n e escolha Depurar > Aplicar Alterações do Hot Reload. O programa em execução imprime o novo resultado.

## 9. Depure um programa que já está em execução {#attach}

Depurar > Anexar ao Processo conecta-se a um programa .NET em execução, e "Desanexar" deixa-o continuar. Depurar > Salvar despejo como guarda em um arquivo o estado de um programa em pausa, que "Depurar despejo de memória" abre depois.

## 10. Continue {#more}

O manual descreve todas as janelas e comandos do depurador.

[Abrir o manual](../debugging.md)
