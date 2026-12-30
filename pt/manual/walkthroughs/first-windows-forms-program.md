<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# O seu primeiro programa Windows Forms

Desenhe uma janela, faça um botão funcionar e depure-o.

Este é o guia passo a passo **O seu primeiro programa Windows Forms** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Criar um projeto Windows Forms {#create}

Escolha uma aplicação Windows Forms, introduza um nome e crie a solução. "OpenAvalon Windows Forms App" funciona em Windows, macOS e Linux.

Botão no IDE: **Nova solução**

## 2. Desenhar a janela {#design}

Abra Form1.cs. Arraste um Button do painel "Caixa de ferramentas" para o formulário e altere o seu Text no painel "Propriedades".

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

Prima F5 e clique no seu botão na janela que se abre.

Botão no IDE: **Iniciar depuração**

## 4. Parar num ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com MessageBox.Show para definir um ponto de interrupção. Prima F5 e clique outra vez no botão: o programa para nessa linha. F5 continua, F10 vai para a linha seguinte.

## Saber mais {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
