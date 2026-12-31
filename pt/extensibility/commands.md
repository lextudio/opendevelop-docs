# Comandos

Um comando é algo que o utilizador pode executar a partir de um menu, de uma barra de ferramentas ou do teclado. Derive de `Command`, marque a classe com `[Contribution]` e descreva-a em `CommandConfiguration`.

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

O código completo está no exemplo [InsertGuid](../../extensibility/samples/InsertGuid).

## Onde aparece um comando {#where-a-command-appears}

`CommandPlacement.KnownPlacements` apresenta os menus, menus de contexto e barras de ferramentas do IDE. Um comando pode ter várias colocações.

| Para | Utilize |
|---|---|
| Ordenar os seus comandos dentro de um menu | `Order`, e `SeparatorBefore` para uma linha por cima |
| Colocar um comando junto a um dos itens do IDE | `InsertBefore` ou `InsertAfter`, com o id desse item |
| Utilizar uma ordem diferente numa só colocação | `placement.WithPriority(...)` ou `placement.WithInsertPosition(...)` |
| Criar um submenu | `CommandPlacement.Submenu(...)`, ou uma `MenuConfiguration` com os respetivos filhos |

## Aspeto {#how-it-looks}

- `Icon` aceita um de `ImageMoniker.KnownValues`, ou o nome de um recurso de imagem do IDE.
- `IconSettings` escolhe entre o ícone sozinho e o ícone com o texto.
- `TooltipText` é a descrição.

## Atalhos {#shortcuts}

Um `CommandShortcut` é uma tecla com modificadores, ou duas em sequência para um acorde como `Ctrl+K, Ctrl+C`. As teclas têm os nomes da enumeração `Key` do WPF: `G`, `F8`, `D1`, `OemPlus`. Os atalhos são apenas predefinições. Os utilizadores alteram-nos em **Ferramentas > Opções > Geral > Teclado**.

Defina o `ActivationConstraint` de um atalho quando a tecla só deve executar o comando em alguns sítios. Enquanto a restrição não se verificar, outros comandos podem utilizar a tecla. Um atalho escolhido pelo utilizador funciona sempre.

## Quando está disponível {#when-it-is-available}

Utilize `EnabledWhen` e `VisibleWhen` para condições que o IDE consegue avaliar por si próprio; [Como funcionam as extensões](concepts.md#5-constraints-are-data) descreve-as. Se só o seu código souber a resposta, chame `SetEnabledState` ou `SetVisibilityState`. Ambos sobrepõem a restrição até passar `null`.

Defina `DisableDuringExecution` para ignorar o comando enquanto ainda está a ser executado.

## O que o utilizador estava a ver {#what-the-user-was-looking-at}

O `IClientContext` descreve o momento em que o utilizador executou o comando:

| Chamada | Resultado |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | O documento ativo |
| `context.GetSelectedPathAsync(...)` | O item em que se clicou, como um ficheiro no Explorador de soluções |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | O texto, a seleção e o cursor do editor ativo |

Todas devolvem `null` se não existir tal coisa, por isso verifique-o.

## Outros tipos de comandos {#other-kinds-of-commands}

- **Caixa de verificação:** derive de `ToggleCommand` e defina `IsChecked`.
- **Em cada arranque:** defina `RunAtStartup`. Faz com que o IDE arranque o seu processo de todas as vezes, por isso utilize-o com moderação.
- **Uma lista conhecida apenas em tempo de execução:** consulte `DynamicCommandAnchor`.

A [referência](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) tem os pormenores.
