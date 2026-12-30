<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Aprender Visual Basic

Escreva um pequeno programa, observe-o a trabalhar e dê uma janela ao seguinte.

Este é o guia passo a passo **Aprender Visual Basic** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Criar um programa de consola {#create}

Escolha "Console App", defina a linguagem como VB, introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Escrever as primeiras linhas {#write}

Abra Program.vb no painel "Projetos" e substitua o texto por estas linhas:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Executar o programa {#run}

Prima F5. O programa pergunta o seu nome no painel "Terminal". Clique aí, escreva o seu nome e prima Enter.

Botão no IDE: **Iniciar depuração**

## 4. Repetir algo {#loop}

Adicione um ciclo acima de End Sub e prima F5 outra vez:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Mude o 3 para outro número e veja o que acontece. Depois marque este passo como concluído.

## 5. Observar o programa a trabalhar {#breakpoint}

Clique na margem à esquerda da linha do ciclo para definir um ponto de interrupção e prima F5. O programa para aí. Aponte para i ou name para ver o valor e prima F5 para continuar.

## 6. Criar um programa com uma janela {#window}

Pare o programa com Shift+F5. Depois crie outra solução: escolha "OpenAvalon Windows Forms App" e a linguagem VB. Funciona em Windows, macOS e Linux.

Botão no IDE: **Nova solução**

## 7. Fazer um botão funcionar {#button}

Abra Form1.vb e arraste um Button do painel "Caixa de Ferramentas" para o formulário. Faça duplo clique nele: o editor abre o método que responde ao clique. Escreva esta linha acima de End Sub, prima F5 e clique no seu botão:

```vb
        MessageBox.Show("Hello!")
```

## 8. Continuar a aprender {#more}

O manual diz mais sobre o Visual Basic com WPF e Windows Forms.

[Abrir o manual](../../../manual/vb-fsharp-desktop.md)

## Saber mais {#read-more}

- [O seu primeiro projeto](../first-project.md)
