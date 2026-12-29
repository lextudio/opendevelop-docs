<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Aprender Visual Basic

Escreva um pequeno programa, observe-o em ação e dê uma janela ao próximo.

Este é o guia passo a passo **Aprender Visual Basic** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Criar um programa de console {#create}

Escolha "Aplicativo do Console" (Console App), defina a linguagem como VB, digite um nome e crie a solução.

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

Pressione F5. O programa pergunta seu nome no painel "Terminal". Clique lá, digite seu nome e pressione Enter.

Botão no IDE: **Iniciar depuração**

## 4. Repetir algo {#loop}

Adicione um laço acima de End Sub e pressione F5 de novo:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Troque o 3 por outro número e veja o que acontece. Depois marque esta etapa como concluída.

## 5. Observar o programa em ação {#breakpoint}

Clique na margem à esquerda da linha do laço para definir um ponto de interrupção e pressione F5. O programa para ali. Aponte para i ou name para ver o valor e pressione F5 para continuar.

## 6. Criar um programa com uma janela {#window}

Pare o programa com Shift+F5. Depois crie outra solução: escolha "OpenAvalon Windows Forms App" e a linguagem VB. Funciona no Windows, macOS e Linux.

Botão no IDE: **Nova solução**

## 7. Fazer um botão funcionar {#button}

Abra Form1.vb e arraste um Button do painel "Caixa de Ferramentas" para o formulário. Clique duas vezes nele: o editor abre o método que responde ao clique. Escreva esta linha acima de End Sub, pressione F5 e clique no seu botão:

```vb
        MessageBox.Show("Hello!")
```

## 8. Continuar aprendendo {#more}

O manual traz mais informações sobre o Visual Basic com WPF e Windows Forms.

[Abrir o manual](../../../manual/vb-fsharp-desktop.md)

## Saiba mais {#read-more}

- [Seu primeiro projeto](../first-project.md)
