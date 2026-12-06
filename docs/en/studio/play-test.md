# Play Test

The Play Test page sets what the hero has when you test one room: abilities, hearts and where the hero appears. A test never touches the player's three save slots.

## What you need

- A world open in the [Studio](index.md) and a room picked.

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Play Test** (key `5`). The two play buttons are also on the top bar, and `P` starts **▶ Play Test Room** from any page.

## Settings

| Setting | What it does |
|---|---|
| Abilities the hero has | Dash, Double jump, Wall jump, Down strike, Spirit bolt. **All** and **None** set every box |
| Hearts | **The normal number** (from the hero feel settings), or any number from 1 to 10 |
| Where the hero appears | **At the room's Player Start (or its save stone)** or **At the room's save stone (or its Player Start)**. A room with neither puts the hero on open floor near the middle, or by the wall away from a boss |

The box **▶ Play Test Room will start:** sums up the room, abilities, hearts and spawn point.

## The two buttons

| Button | What it starts |
|---|---|
| **▶ Play Test Room** | The picked room with the settings above |
| **▶ Play from Start** | A new game exactly as a player gets it: the start room, no abilities, normal hearts. When the world has errors, a dialog asks whether to play anyway |

Both buttons save the world asset, open `Assets/PixelMetroidvania/Scenes/SampleGame.unity` (asking to save changes to the open scene first) and enter Play Mode. The test uses a scratch save slot (slot 9), so the player's slots stay as they are. Press `Escape` in the game for the pause menu; stop Play Mode in Unity to return.

## Workflow

1. Pick a room behind a Claw gate on the Map page.
2. Open **Play Test**, tick Dash, Double jump and Wall jump.
3. Set Hearts to 1 to see how hard the room is.
4. Press **▶ Play Test Room**.

## Figure

![The Play Test page with abilities, hearts and the spawn choice.](../../assets/studio-playtest.png)

The Play Test page with the summary of the next test.

## Check your result

The game starts in the picked room with the abilities and hearts shown in the summary.

## Related pages

- [Studio overview](index.md)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
