# Check

The Check page tells you whether the world is ready to play: what a full run finds, the order a new game finds the abilities in, and every problem with a click that takes you to it.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Check** (key `4`), or click the status line at the bottom of the window. The side panel shows the same problems list on the other pages.

## What a full run finds

A table of rooms, relics, hearts and bosses with their count, the points each one is worth and their share of the 100% a save shows.

| Kind | Points each |
|---|---|
| Room | 1 |
| Heart vessel | 2 |
| Relic | 3 |
| Boss | 4 |

The line under the table says what one of each is worth in this world. A save reads 100% only when everything is found.

## Route

The order a new game finds the abilities in, walking only through rooms it can already reach, for example `25/25 rooms, 4 abilities: Dash > DoubleJump > WallJump > Slam`. Fewer reachable rooms than rooms in the world means a doorway is missing or a relic is locked behind its own gate.

## Problems

The list is rebuilt after every change. A red icon is an error: something is broken. A yellow icon is a warning: the world plays, but a rule of thumb is broken.

Click a problem to go to it:

- A problem about an object opens its room on the Room page and picks the object.
- A problem about a doorway shows the doorway on the Map page.
- A problem about a room opens that room.

The place blinks with a yellow outline for about two seconds. Problems about the whole world (for example no save stone) are grey and have nowhere to go.

Every message and its fix is listed in [Problems list](../reference/problems.md).

## Workflow

1. Open **Check**.
2. Click the first problem and fix it on the page that opens.
3. Repeat until the list reads `Problems: none — ready to play.`

## Figure

![The Check page with the completion table, the route and the problems list.](../../assets/studio-check.png)

The Check page of the sample world.

## Check your result

The page shows `Problems: none — ready to play.` and the route reaches every room.

## Related pages

- [Problems list](../reference/problems.md)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Save stones, hearts and relics](../world/pickups.md)
