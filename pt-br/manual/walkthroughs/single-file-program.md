<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# C# em um único arquivo

Escreva, execute e depure um programa sem projeto.

Este é o guia passo a passo **C# em um único arquivo** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Crie o arquivo {#create}

Escolha "C# File-Based App" e salve o arquivo como hello.cs em uma pasta vazia.

Botão no IDE: **Novo arquivo**

## 2. Escreva o programa {#write}

Substitua o texto do arquivo por estas linhas e salve-o:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Execute {#run}

Clique com o botão direito no editor e escolha "Executar Aplicativo Baseado em Arquivo", ou use este botão. A saída fica no painel "Terminal".

Botão no IDE: **Executar Aplicativo Baseado em Arquivo**

## 4. Pare em um ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com Console.WriteLine para definir um ponto de interrupção e depois inicie o depurador com este botão. Quando o programa parar, veja i e name no painel "Variáveis Locais" (Visualizar > Depurar > Variáveis Locais). F10 vai para a próxima linha, F5 continua.

Botão no IDE: **Depurar Aplicativo Baseado em Arquivo**

## 5. Passe um argumento {#arguments}

Escolha Depurar > Configurações de Inicialização do Aplicativo Baseado em Arquivo. No arquivo que se abre, defina os argumentos, salve-o e execute o programa novamente:

```json
"commandLineArgs": "Ada"
```

## 6. Use um pacote NuGet {#package}

Coloque estas duas linhas no início de hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Adicione esta linha no final e execute o programa novamente:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Transforme-o em um projeto {#convert}

Quando o programa não couber mais em um só arquivo, este botão grava um projeto em uma pasta ao lado. Seu arquivo permanece como está.

Botão no IDE: **Converter Aplicativo Baseado em Arquivo em Projeto**

## Saiba mais {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projetos e soluções](../projects.md#file-based-apps)
