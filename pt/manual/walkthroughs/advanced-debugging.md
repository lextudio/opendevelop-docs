<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Depuração avançada

Condições, pontos de registo, exceções, threads, Hot Reload e mais.

Este é o guia passo a passo **Depuração avançada** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Preparar um programa {#prepare}

Crie um programa de consola em C# e substitua o texto de Program.cs por estas linhas:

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

## 2. Parar só quando importa {#condition}

Clique na margem à esquerda da linha com total += Square(i) para definir um ponto de interrupção e depois clique nele com o botão direito. Escolha "Condicional", introduza i == 50 e prima F5. O programa para apenas na 50.ª volta.

## 3. Examinar e alterar valores {#inspect}

Coloque o cursor em total e prima Shift+F9. A "Inspeção rápida" mostra o valor e também avalia expressões como total / i. No painel "Variáveis locais" (Ver > Depurar > Variáveis locais) pode dar outro valor a i; o programa continua com ele.

## 4. Avançar para onde quiser {#step}

F11 entra em Square, Shift+F11 volta a sair, F10 passa por cima de uma chamada. Clique com o botão direito numa linha e escolha "Executar até ao cursor" para lá ir de imediato, ou "Definir a próxima instrução" para continuar a partir daí sem executar as linhas intermédias.

## 5. Escrever na saída em vez de parar {#log}

Clique com o botão direito no ponto de interrupção, apague a condição, escolha "Registo" e introduza este texto:

```text
{i}: {total}
```

Prima F5. O programa não para e o painel "Saída" mostra os valores de cada volta.

## 6. Parar nas exceções {#exceptions}

O depurador para numa exceção que ninguém trata e mostra um cartão com o tipo e a mensagem. Para parar também nas tratadas, ative "Pausar nas exceções tratadas" em Ferramentas > Opções > Depuração. "Escolher exceções" seleciona quais.

## 7. Ver threads e tarefas {#threads}

Com um programa em pausa, Ver > Depurar tem painéis para isto: "Pilhas paralelas" desenha as chamadas de todos os threads numa só imagem, "Tarefas" lista o trabalho assíncrono ainda não terminado e "Threads" permite mudar para um thread ou congelá-lo.

## 8. Alterar código em execução {#hot-reload}

Pare o programa e substitua as linhas acima de Square por estas:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Prima F5. Depois altere n \* n para n + n e escolha Depurar > Aplicar alterações do Hot Reload. O programa em execução escreve o novo resultado.

## 9. Depurar um programa já em execução {#attach}

Depurar > Anexar ao processo liga-se a um programa .NET em execução, e "Desanexar" deixa-o continuar. Depurar > Guardar despejo como conserva num ficheiro o estado de um programa em pausa, que "Depurar despejo de memória" abre mais tarde.

## 10. Continuar {#more}

O manual descreve todas as janelas e comandos do depurador.

[Abrir o manual](../debugging.md)
