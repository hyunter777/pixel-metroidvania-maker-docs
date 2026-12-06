# Adding an ability

A new ability is a code change: one value in the `Ability` enum, the relic that grants it, the gate it opens and the move itself. This page lists every place in the code that knows the five shipped abilities, in the order to change them.

## What you need

- A code editor and basic C# knowledge.
- The five shipped abilities as models: Dash, Double Jump (Air relic), Wall Jump (Claw relic), Down Slam (Strike relic) and Spirit Bolt (Bolt relic).
- A gate tile and a relic sprite for the new ability, at 16 pixels per tile.

## Where it is

| File | What it holds |
| --- | --- |
| `Runtime/Data/WorldData.cs` | The `Ability` and `EntityKind` enums. |
| `Runtime/Data/Abilities.cs` | The ability list, relic kinds, names and save ids. |
| `Runtime/Data/ArtSet.cs`, `Editor/KitArt.cs` | Sprite slots and the importer that fills them. |
| `Runtime/Game/RoomView.cs` | `RoomView.GateSprite`: the closed-gate tile for each ability. |
| `Runtime/Game/Player.cs` | The moves and the gate breaking. |
| `Runtime/Game/GameSkills.cs` | The Spirit Bolt in flight (`SpiritShot`), which breaks rune seals. |
| `Runtime/Game/MetroidvaniaGame.cs` | Relic spawning in `LoadRoom`, the unlock message in `OnRelic`, gate lights. |
| `Editor/Studio.cs`, `Editor/StudioRoom.cs`, `Editor/StudioMap.cs`, `Editor/StudioMenus.cs` | Brush, palette group, gate cycle and colour, play test choices. |

## Rules that keep old data working

- Worlds store abilities and object kinds as numbers. Append new values at the end of `Ability` and `EntityKind`. Never insert one in the middle or reorder them.
- Save files store owned abilities by name (for example `"Dash"`). Never rename an existing ability.

## Workflow

1. In `Runtime/Data/WorldData.cs`, append the ability to `Ability` and its relic to the end of `EntityKind`:

    ```csharp
    public enum Ability { None = 0, Dash = 1, DoubleJump = 2, WallJump = 3, Slam = 4, Bolt = 5, Glide = 6 }
    // EntityKind: ..., HeartVessel, BoltRelic, SwordShard, ManaVessel, EndingAltar, GlideRelic }
    ```

2. In `Runtime/Data/Abilities.cs`, add it to `All`, and add a `case` to `RelicAbility`, `RelicFor`, `Label` and `RelicIdBase`:

    ```csharp
    case EntityKind.GlideRelic: return Ability.Glide;   // RelicAbility
    case Ability.Glide: return EntityKind.GlideRelic;   // RelicFor
    case Ability.Glide: return "Glide";                 // Label
    case Ability.Glide: return "relic_glide";           // RelicIdBase
    ```

3. Give it art. Add a gate sprite and a relic sprite field to `ArtSet` (`Runtime/Data/ArtSet.cs`), fill them in `KitArt.Rebuild` (`Editor/KitArt.cs`), add the ability to `RoomView.GateSprite` and to `ArtSet.RelicSprite`. Without these, the gate shows the Dash barrier and the relic shows the Dash relic.
4. Teach the Studio about it:
    - Add a brush to the `Brushes` table in `Editor/Studio.cs`, with a label such as `"Glide relic"`, `entity = true`, the new kind and a colour.
    - Add that label to the `"Relics"` group of `PaletteGroups` in `Editor/StudioRoom.cs`, so it shows on the Room page.
    - Add a step to the gate cycle in `ClickLink` (`Editor/StudioMap.cs`) and the ability's colour to `GateColors` in the same file. Every gate ability needs an entry in `GateColors`. The cycle ends with the shortcut door steps; put the new gate before them. The Strike gate step shows how to offer a gate only in floor and ceiling doorways, and the Rune gate step only in side doorways.
    - Add its short name to `GateLabel` in `Editor/Studio.cs`, and its sprite to `EntitySprite`.
    - Add it to `TestOrder` and `TestNames` in `Editor/StudioMenus.cs`, so the Play Test page can give it.
5. Teach the hero the move in `Runtime/Game/Player.cs`. Check `Has(Ability.Glide)` where the move starts. To break the gate, call `game.BreakGate(gate)` when the move meets a gate of this ability: the dash and the slam break their gate on contact during the move, `TouchSeals` breaks wind and thorn seals when a hero who owns the ability touches them, and a flying `SpiritShot` breaks a rune seal it meets.
6. In `Runtime/Game/MetroidvaniaGame.cs`:
    - Add the relic kind to the relic `case`s in `LoadRoom`, so the relic appears in its room.
    - Add a `case` to the unlock message switch in `OnRelic`. Without it the pickup shows the Dash message.
    - Optionally give the gate and the relic their own light colour in `RefreshGateLights` and `RelicColor`.
7. Run **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set** so the new sprites land in `ArtSet.asset`.

`WorldCheck` reads `Abilities.All` and the route check reads `Abilities.RelicAbility`, so their rules (a gate without its relic, a relic locked behind its own gate, two relics of one ability) cover the new ability without more code. The Studio names a new relic `relic_` plus the ability's name in lower case (`RoomTemplates.BaseName`), for example `relic_glide_room3`.

## Figure

![Diagram of ability, relic and gate](../../assets/extend-ability.png)
How an ability, the relic that grants it and the gate it opens connect.

## Check your result

1. The project compiles with no errors in the Console.
2. In the Studio, the Room page's **Relics** group shows the new brush; place the relic in a room.
3. On the Map page, the **Link / Gate** tool cycles a doorway to the new gate, in its own colour.
4. The Check page shows no problem for the new gate, and the route line lists the new ability.
5. **▶ Play from Start**: take the relic, see the unlock message, and break the gate with the new move.

## Related pages

- [Abilities and gates](../world/abilities-and-gates.md)
- [Map page](../studio/map.md)
- [Problems list](../reference/problems.md)
- [Replacing the art](art.md)
- [Save data](save-data.md)
