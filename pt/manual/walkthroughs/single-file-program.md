<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# C# num único ficheiro

Escreva, execute e depure um programa sem projeto.

Este é o guia passo a passo **C# num único ficheiro** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar o ficheiro {#create}

Escolha "C# File-Based App" e guarde o ficheiro como hello.cs numa pasta vazia.

Botão no IDE: **Novo ficheiro**

## 2. Escrever o programa {#write}

Substitua o texto do ficheiro por estas linhas e guarde-o:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Executar {#run}

Clique com o botão direito no editor e escolha "Executar aplicação baseada em ficheiro", ou use este botão. A saída fica no painel "Terminal".

Botão no IDE: **Executar aplicação baseada em ficheiro**

## 4. Parar num ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com Console.WriteLine para definir um ponto de interrupção e depois inicie o depurador com este botão. Quando o programa parar, veja i e name no painel "Variáveis locais" (Ver > Depurar > Variáveis locais). F10 avança para a linha seguinte, F5 continua.

Botão no IDE: **Depurar aplicação baseada em ficheiro**

## 5. Dar-lhe um argumento {#arguments}

Escolha Depurar > Definições de arranque da aplicação baseada em ficheiro. No ficheiro que se abre, defina os argumentos, guarde-o e volte a executar o programa:

```json
"commandLineArgs": "Ada"
```

## 6. Usar um pacote NuGet {#package}

Coloque estas duas linhas no início de hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Acrescente esta linha no fim e volte a executar o programa:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Transformá-lo num projeto {#convert}

Quando o programa já não couber num só ficheiro, este botão escreve um projeto numa pasta ao lado. O seu ficheiro fica como está.

Botão no IDE: **Converter aplicação baseada em ficheiro em projeto**

## Saber mais {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projetos e soluções](../projects.md#file-based-apps)
