<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Sua primeira página web

Escreva um pequeno servidor web e abra a página dele no navegador.

Este é o guia passo a passo **Sua primeira página web** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um projeto web {#create}

Escolha "ASP.NET Core Empty", digite um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Escrever a página {#write}

Abra Program.cs no painel "Projetos". Substitua a linha com app.MapGet por esta:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Executar o programa {#run}

Pressione F5. O servidor web inicia e sua página se abre no navegador.

Botão no IDE: **Iniciar depuração**

## 4. Adicionar um segundo endereço {#address}

Pare o programa com Shift+F5 e adicione esta linha acima de app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Pressione F5 de novo e acrescente /time ao endereço no navegador. Cada vez que você carrega a página, ela mostra a nova hora. Depois marque esta etapa como concluída.

## Saiba mais {#read-more}

- [Web projects](../../../manual/web-projects.md)
