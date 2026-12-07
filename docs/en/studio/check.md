# Check

The Check page tells you whether the world is ready to play: what a full run finds, the order a new game finds the abilities in, the secrets and the ending, and every problem with a click that takes you to it.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Check** (key `4`). The problems panel at the bottom of the window shows the same problems list on every page.

The route runs across the top of the page. The other four cards sit two by two on a wide window and one under another on a narrow one.

## What a full run finds

A table of rooms, relics, hearts, upgrades, bosses and gear chests with their count, the points each one is worth and their share of the 100% a save shows.

| Kind | Points each |
|---|---|
| Room | 1 |
| Heart vessel | 2 |
| Upgrade (sword shard or mana vessel) | 2 |
| Relic | 3 |
| Boss | 4 |
| Chest with gear | 3 |

The line over the table says what one of each is worth in this world. A save reads 100% only when everything is found.

## Route

The order a new game finds the abilities in, walking only through rooms it can already reach, for example `30/30 rooms, 5 abilities: Dash > DoubleJump > WallJump > Slam > Bolt`. Fewer reachable rooms than rooms in the world means a doorway is missing or a relic is locked behind its own gate.

## Secrets, shortcuts and the ending

| Row | What it shows |
|---|---|
| **Secret walls** | How many secret walls the world holds |
| **Shortcut doors** | How many doorways hold a shortcut door |
| **Rune seals** | How many doorways only the Spirit Bolt opens |
| **Sword shards** | How many are placed; hover to read the damage each adds |
| **Mana vessels** | How many are placed; hover to read the mana each adds |
| **Ending altar** | `reachable` when a new game walks to it, `NOT reachable` when no route from the start leads to it, `none` when the world has no altar |

With a reachable altar, a line over the table reminds you that the check only tests whether the altar is reachable. To make it the last stop, place it behind the bosses or the last gate. See [Secrets, shortcuts and the ending](../world/secrets-and-ending.md).

## Gear and gold

| Row | What it shows |
|---|---|
| **Gear** | Pieces in the world's gear list |
| **In chests** / **For sale** | Pieces a chest holds / a merchant sells |
| **Never found** | Pieces no chest holds and no merchant sells (the starting weapon aside) |
| **Shops** | Gold to buy everything the merchants sell |
| **One pass** | Gold from beating every enemy once and opening every gold chest |

A line under the table compares the two. Enemies come back when a room is entered again, so the shops can ask for more than one pass pays. A world without a gear list shows one line instead. See [Gear](gear.md).

## Problems

The list is rebuilt after every change. A red line is an error: something is broken. An orange line is a warning: the world plays, but a rule of thumb is broken.

Click a problem to go to it:

- A problem about an object opens its room on the Room page and picks the object.
- A problem about a doorway shows the doorway on the Map page.
- A problem about a room opens that room.

The place blinks with a yellow outline for about two seconds. Problems about the whole world (for example no save stone) have nowhere to go.

Every message and its fix is listed in [Problems list](../reference/problems.md).

## Workflow

1. Open **Check**.
2. Click the first problem and fix it on the page that opens.
3. Repeat until the list reads `No problems: ready to play.`

## Figure

![The Check page with the completion table, the route and the problems list.](../../assets/studio-check.png)

The Check page of the sample world.

## Check your result

The page shows `No problems: ready to play.` and the route reaches every room.

## Related pages

- [Problems list](../reference/problems.md)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Save stones, hearts and relics](../world/pickups.md)
- [Secrets, shortcuts and the ending](../world/secrets-and-ending.md)
