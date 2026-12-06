# Secrets, shortcuts and the ending

Secret walls hide rewards, shortcut doors open a faster way back, and the Ending Altar closes the game. This page explains how each one works in the game, how you place it in the Studio and how the save remembers it.

## What you need

- A world open in the Studio with linked rooms. See [Rooms and doorways](rooms-and-doorways.md).
- For a shortcut door in a floor: the down slam (Strike relic) somewhere before it. See [Abilities and gates](abilities-and-gates.md).

## Where it is

- Secret walls: [Room](../studio/room.md) page, palette group **Terrain**, brush **Secret wall**.
- Shortcut doors: [Map](../studio/map.md) page, **Link / Gate** tool.
- Ending Altar: Room page, palette group **Objects**, brush **Ending altar**.
- Ending text and credits: [Settings](../studio/settings.md) page.
- Counts and the ending check: [Check](../studio/check.md) page, table **Secrets, shortcuts and the ending**.
- Code: `Assets/PixelMetroidvania/Runtime/Game/GameSkills.cs` and `Assets/PixelMetroidvania/Runtime/Game/RoomGrid.cs`.

## Secret walls

A secret wall is the tile `x`. In the game it looks and acts like rock until the hero breaks it.

| Item | Behaviour |
|---|---|
| Look | Rock tiles with faint cracks. A crack shows only on a tile face that is open to air, the face the hero sees and strikes. |
| One wall | Touching `x` tiles (left, right, up or down) form one wall and break together. |
| Breaking | Strike it with the sword. It breaks on the third hit (**Secret Wall Hits** in `FeelSettings`, 3). Each hit makes the cracks plainer. |
| Up slash | Up + Attack strikes a secret wall in the ceiling. |
| Under the feet | The sword never strikes the floor the hero stands on. A down slam that lands on a secret wall in the floor breaks it at once. |
| When it breaks | Dust and rubble, and the message `A HIDDEN WAY`. The tiles become air. |
| Save | A broken wall is written to the slot at once, so it stays open even if the hero falls before the next save stone. |

On the Room page, a secret wall shows its cracks plainly with a violet tint, so you find it while you build.

The save stores a broken wall as the room id and the wall's lowest tile, for example `gate:6,14`. When a change moves the wall's lowest tile, the key changes too, and a save that broke the old wall sees the new wall shut.

## Shortcut doors

A shortcut door sits in a doorway. It is shut from both sides until the hero strikes it from the side it opens from. After that it is open both ways for good.

| Doorway | Opens from | How the hero opens it |
|---|---|---|
| Side doorway | The left room or the right room | A sword swing beside the door. |
| Floor or ceiling doorway, opening from below | The room below | An up slash under the door in the ceiling. |
| Floor or ceiling doorway, opening from above | The room above | A down slam that lands on the door in the floor, from the air. |

- A strike from the wrong side does not open it. A clang sounds, and the first time the message `IT WILL NOT BUDGE` / `IT OPENS FROM THE OTHER SIDE` appears.
- When it opens, the message `SHORTCUT OPENED` appears.
- An opened door is written to the slot at once. The save lists it in `openedGates` as `door_` plus the doorway key, for example `door_8_0_Right`.
- A doorway with both an ability gate and a shortcut door shows the gate first. The door appears only once the gate is open.

### Setting a shortcut door

On the Map page, choose **Link / Gate** and click the border between two rooms. After the gates, the cycle reaches the shortcut door: first the door that opens from the left (or from the room below), then the door that opens from the right (or from the room above), then no doorway.

On the map, a shortcut door is a gold marker with a two-way arrow (⇄) and a bright bar on the side it opens from. Hover over it to read, for example, `Shortcut door (opens from the left)`.

The route check follows a shortcut door only from the side it opens from. A room that is reached only through the shut side of a door gets the warning `Room '...' has no doorway path from the start room.`

## Ending Altar

The Ending Altar ends the game. A world needs one; without it the Check page warns `There is no Ending Altar, so the game has no ending.`

| Item | Behaviour |
|---|---|
| Use | Stand on the ground in front of it. `UP  END THE JOURNEY` appears; press Up (with no Left or Right held, and without Attack) or Confirm. Holding Up, an up slash or walking past it does nothing. |
| Save | The game saves the slot at the altar and marks it as cleared. The first clear keeps its play time. |
| Ending screen | The world title, the ending text line by line, `TIME`, `COMPLETION` with the percentage, the counts found (rooms, relics, hearts, upgrades, bosses) and the credits. |
| Leaving | After 2.5 seconds `PRESS ENTER` blinks. Confirm, Attack, Jump or Pause returns to the title screen. |
| Slot list | The slot row ends with `CLEAR`. Loading the slot puts the hero three steps short of the altar, facing it. |

The ending text and the credits come from the **Ending text** and **Credits** fields on the Settings page, one line per line. The game shows them in capitals. An empty ending text shows `THE JOURNEY IS COMPLETE`; empty credits show none. Credits taller than the screen scroll up slowly.

The altar has no save id. The Check page tells whether a new game reaches it: **Ending altar** reads `reachable`, `NOT reachable` or `none`. The check only tests that the altar is reachable, so place it behind the bosses or the last gate to make it the last stop.

## Design tips

- Put a reward behind every secret wall, so a player who finds one is paid for it.
- Leave one face of each secret wall open to a room, so its cracks show.
- Build secret walls into side walls and ceilings. A secret wall in a floor needs the down slam, so place it after the Strike relic on the route.
- Use a shortcut door to link a far room back to a save stone the player already knows. Make it open from the far side.
- A floor door that opens from above needs the down slam. Place it after the Strike relic on the route.
- Place the Ending Altar past every boss, in a room of its own.

## Workflow

1. On the **Room** page, choose **Terrain > Secret wall** and drag a few tiles across a niche. Place a **Heart** or **Sword shard** behind it.
2. On the **Map** page, choose **Link / Gate** and click a border until the marker shows the shortcut door you want.
3. On the **Room** page, choose **Objects > Ending altar** and click a tile just above the floor of the last room.
4. On the **Settings** page, type the **Ending text** and the **Credits**.
5. Open the **Check** page and read the table **Secrets, shortcuts and the ending**.
6. Press **▶ Play from Start** and play to the altar.

## Check your result

- The Check page counts your secret walls and shortcut doors, and **Ending altar** reads `reachable`.
- In a play test, the secret wall breaks on the third sword hit and the shortcut door opens only from its own side.
- After the ending screen, the slot list shows `CLEAR` for the slot.

## Related pages

- [Skills, mana and upgrades](skills-and-upgrades.md)
- [Abilities and gates](abilities-and-gates.md)
- [Map](../studio/map.md)
- [Check](../studio/check.md)
- [Settings](../studio/settings.md)
- [Tiles and objects](../reference/tiles-and-objects.md)
