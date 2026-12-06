# Save stones, hearts and relics

Save stones, heart vessels and relics are the objects the hero uses or collects. This page explains what each one does in the game, how the save remembers them, and how they count toward the completion percentage.

## What you need

- A world open in the Studio with at least one room.
- For relics: a plan of which gate each relic opens. See [Abilities and gates](abilities-and-gates.md).

## Where it is

- On the [Room](../studio/room.md) page: palette group **Objects** (Start, Save, Torch, Heart) and palette group **Relics** (Dash relic, Air relic, Claw relic, Strike relic).
- A picked object shows its **Save id** in the side panel.
- The completion table is on the [Check](../studio/check.md) page.
- Code: `Assets/PixelMetroidvania/Runtime/Data/Completion.cs` and `Assets/PixelMetroidvania/Runtime/Game/MetroidvaniaGame.cs`.

## Save stone

| Item | Behaviour |
|---|---|
| Use | Stand on the ground next to the stone. `UP  SAVE` appears; press Up (with no Left or Right held) or Confirm. |
| Save | Writes the game to the current slot: room, position, abilities, hearts, opened gates, pickups taken and rooms visited. |
| Heal | Refills every heart. The message `SAVED` / `HEALTH RESTORED` appears. |
| Respawn | When the hero falls, the game loads the last save and the hero appears at that stone (`YOU FELL` / `BACK AT THE LAST SAVE STONE`). |
| Music | A room with a save stone plays the quiet save-room music (`Assets/PixelMetroidvania/Audio/Music/saveroom.ogg`). |
| Map | The map screen marks rooms with a save stone (SAVE). The Studio map marks them with `S`. |
| Play test | The **Play Test** page can start the hero at the room's save stone. |

A world without any save stone gets the warning `There is no save point.`

## Heart vessel

| Item | Behaviour |
|---|---|
| Use | Walk into it. |
| Effect | One more heart, and every heart refilled. The message `HEART VESSEL` / `MAX HEALTH UP` appears. |
| Starting hearts | 5 (`maxHealth` in `Assets/PixelMetroidvania/Data/FeelSettings.asset`). |
| Map | The map screen marks heart vessels still out there (HEART). |

## Relics

| Item | Behaviour |
|---|---|
| Use | Walk into it. |
| Effect | Grants one ability and shows its message, for example `DASH UNLOCKED`. |
| Kinds | Dash relic, Air relic, Claw relic, Strike relic. See [Abilities and gates](abilities-and-gates.md). |
| Map | The map screen marks relics still out there (RELIC). The Studio map marks rooms with a relic with `◆`. |

## How the save remembers them

Every relic, heart vessel, save stone and boss gets a save id the moment it is placed with the palette. The save file lists the ids of relics and heart vessels taken and of bosses beaten, so each one is collected once.

| Object | Save id made by the Studio |
|---|---|
| Save stone | `save_<room id>` |
| Dash relic | `relic_dash_<room id>` |
| Air relic | `relic_doublejump_<room id>` |
| Claw relic | `relic_walljump_<room id>` |
| Strike relic | `relic_slam_<room id>` |
| Heart vessel | `heart_<room id>` |
| Boss, Boss 2 | `boss_<room id>` |

- A second object of the same kind in one room gets `_2`, then `_3`.
- Renaming a room does not change the ids, so existing saves keep working.
- Any unique id works. The sample world uses short ids such as `relic_dash`, `heart_ivy` and `boss_warden`.
- A relic or heart vessel counts in the save file from the next save stone on. If the hero falls before saving, it is back in its place. A beaten boss is written to the save at once.

## Completion

The completion percentage on the slot list, the map screen and the Check page weighs each thing found.

| Found | Points each (`Completion`) |
|---|---|
| Room visited (any of its screens) | 1 (`RoomWeight`) |
| Relic | 3 (`RelicWeight`) |
| Heart vessel | 2 (`HeartWeight`) |
| Boss beaten | 4 (`BossWeight`) |

The percentage is the points found divided by the points in the world, rounded down. It reads 100% only when everything is found; until then it stops at 99%.

The sample world holds 25 rooms, 4 relics, 3 heart vessels and 2 bosses: 25 + 12 + 6 + 8 = 51 points. One relic there is worth about 5.9%.

The map screen shows the same numbers as one line, for example `73%  ROOMS 18/25  RELICS 2/4  HEARTS 1/3  BOSSES 1/2`. A kind the world does not hold is left out of the line.

## Workflow

1. Open the **Room** page and select a room.
2. Pick **Save** in the **Objects** group and click the tile just above the floor. The stone stands on that tile.
3. Pick **Heart** and click a tile the hero reaches with some effort.
4. Pick a relic in the **Relics** group and click a tile in front of the gate it opens.
5. Click a placed object to pick it and read its **Save id** in the side panel.
6. Open the **Check** page and read the completion table.

## Figure

![A save stone, a heart vessel and a relic in the game](../../assets/world-pickups.png)
A save stone, a heart vessel and a relic in the game.

## Check your result

- The Check page counts every relic, heart vessel and boss you placed.
- The Problems list shows no `has no id` error and no `There is no save point.` warning.
- In a play test, the save stone shows `SAVED`, and each pickup shows its message.

## Related pages

- [Room](../studio/room.md)
- [Check](../studio/check.md)
- [Abilities and gates](abilities-and-gates.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
- [Save data](../extending/save-data.md)
- [Tiles and objects](../reference/tiles-and-objects.md)
