<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# O seu primeiro programa WPF

Desenhe uma janela, faça um botão funcionar e depure-o.

Este é o guia passo a passo **O seu primeiro programa WPF** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Criar um projeto WPF {#create}

Escolha uma aplicação WPF, introduza um nome e crie a solução. "OpenAvalon WPF Application" funciona em Windows, macOS e Linux.

Botão no IDE: **Nova solução**

## 2. Desenhar a janela {#design}

Abra MainWindow.xaml. Arraste um Button do painel "Caixa de ferramentas" para a janela e altere o seu Content no painel "Propriedades".

## 3. Fazer o botão funcionar {#code}

Faça duplo clique no botão no designer. O editor abre a rotina Click. Escreva nela esta linha:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Executar o programa {#run}

Prima F5 e clique no seu botão na janela que se abre.

Botão no IDE: **Iniciar depuração**

## 5. Parar num ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com MessageBox.Show para definir um ponto de interrupção. Prima F5 e clique outra vez no botão: o programa para nessa linha. F5 continua, F10 vai para a linha seguinte.

## Saber mais {#read-more}

- [Designers visuais](../designers.md)
- [Visual Basic e F# com WPF e Windows Forms](../vb-fsharp-desktop.md)
- [O seu primeiro programa OpenAvalon](../../ui-framework/first-program.md)
