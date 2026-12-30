<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# A sua primeira página web

Escreva um pequeno servidor web e abra a sua página no navegador.

Este é o guia passo a passo **A sua primeira página web** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um projeto web {#create}

Escolha "ASP.NET Core Empty", introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Escrever a página {#write}

Abra Program.cs no painel "Projetos". Substitua a linha com app.MapGet por esta:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Executar o programa {#run}

Prima F5. O servidor web inicia e a sua página abre-se no navegador.

Botão no IDE: **Iniciar depuração**

## 4. Adicionar um segundo endereço {#address}

Pare o programa com Shift+F5 e adicione esta linha acima de app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Prima F5 outra vez e acrescente /time ao endereço no navegador. Sempre que carregar a página, ela mostra a nova hora. Depois marque este passo como concluído.

## Saber mais {#read-more}

- [Web projects](../../../manual/web-projects.md)
