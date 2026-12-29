<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Seu primeiro programa WPF

Desenhe uma janela, faça um botão funcionar e depure-o.

Este é o guia passo a passo **Seu primeiro programa WPF** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Criar um projeto WPF {#create}

Escolha um aplicativo WPF, digite um nome e crie a solução. "OpenAvalon WPF Application" funciona no Windows, macOS e Linux.

Botão no IDE: **Nova solução**

## 2. Desenhar a janela {#design}

Abra MainWindow.xaml. Arraste um Button do painel "Caixa de Ferramentas" para a janela e altere seu Content no painel "Propriedades".

## 3. Fazer o botão funcionar {#code}

Clique duas vezes no botão no designer. O editor abre o manipulador Click. Escreva nele esta linha:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Executar o programa {#run}

Pressione F5 e clique no seu botão na janela que se abre.

Botão no IDE: **Iniciar depuração**

## 5. Parar em um ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com MessageBox.Show para definir um ponto de interrupção. Pressione F5 e clique no botão de novo: o programa para nessa linha. F5 continua, F10 vai para a próxima linha.

## Saiba mais {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
