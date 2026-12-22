# Save stones, hearts and relics

Save stones, heart vessels, sword shards, mana vessels and relics are the objects the hero uses or collects. Enemies leave orbs, and the Ending Altar closes the game. This page explains what each one does in the game, how the save remembers them, and how they count toward the completion percentage.

## What you need

- A world open in the Studio with at least one room.
- For relics: a plan of which gate each relic opens. See [Abilities and gates](abilities-and-gates.md).

## Where it is

- On the [Room](../studio/room.md) page: palette group **Objects** (Start, Save, Torch, Heart, Sword shard, Mana vessel, Ending altar) and palette group **Relics** (Dash relic, Air relic, Claw relic, Strike relic, Bolt relic).
- A picked object shows its **Save id** in the side panel.
- The completion table is on the [Check](../studio/check.md) page.
- Code: `Assets/PixelMetroidvania/Runtime/Data/Completion.cs` and `Assets/PixelMetroidvania/Runtime/Game/MetroidvaniaGame.cs`.

## Save stone

| Item | Behaviour |
|---|---|
| Use | Stand on the ground next to the stone. `UP  SAVE` appears; press Up (with no Left or Right held) or Confirm. |
| Save | Writes the game to the current slot: room, position, abilities, hearts, mana, opened gates, pickups taken and rooms visited. |
| Heal | Refills every heart. The mana stays as it is. The message `SAVED` / `HEALTH RESTORED` appears. |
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
| Kinds | Dash relic, Air relic, Claw relic, Strike relic, Bolt relic. See [Abilities and gates](abilities-and-gates.md). |
| Map | The map screen marks relics still out there (RELIC). The Studio map marks rooms with a relic with `◆`. |

## Sword shards and mana vessels

| Item | Behaviour |
|---|---|
| Use | Walk into it. |
| Sword shard | Sword damage +1 for every sword hit. The message `SWORD SHARD` / `SWORD DAMAGE UP  - n PER HIT` appears. |
| Mana vessel | Two more mana pips, and the mana is filled. The message `MANA VESSEL` / `MAX MANA UP  - MANA FILLED` appears. |

Numbers and tuning are in [Skills, mana and upgrades](skills-and-upgrades.md#sword-shards-and-mana-vessels).

## Mana and health orbs

Beaten enemies leave orbs. They fly to the hero within 3.5 tiles and are gone after 9 seconds. A mana orb gives 1 mana; a health orb gives 1 heart back. Orbs are not saved and do not count toward completion. See [Skills, mana and upgrades](skills-and-upgrades.md#enemy-drops).

## Ending Altar

| Item | Behaviour |
|---|---|
| Use | Stand on the ground in front of it. `UP  END THE JOURNEY` appears; press Up (with no Left or Right held) or Confirm. |
| Effect | Saves the game at the altar, marks the slot as cleared and shows the ending screen. |
| Save id | None. |

See [Secrets, shortcuts and the ending](secrets-and-ending.md#ending-altar).

## How the save remembers them

Every relic, heart vessel, sword shard, mana vessel, save stone and boss gets a save id the moment it is placed with the palette. The save file lists the ids of relics and upgrades taken and of bosses beaten, so each one is collected once.

| Object | Save id made by the Studio |
|---|---|
| Save stone | `save_<room id>` |
| Dash relic | `relic_dash_<room id>` |
| Air relic | `relic_doublejump_<room id>` |
| Claw relic | `relic_walljump_<room id>` |
| Strike relic | `relic_slam_<room id>` |
| Bolt relic | `relic_bolt_<room id>` |
| Heart vessel | `heart_<room id>` |
| Sword shard | `shard_<room id>` |
| Mana vessel | `vessel_<room id>` |
| Boss, Boss 2 | `boss_<room id>` |

- A second object of the same kind in one room gets `_2`, then `_3`.
- Renaming a room does not change the ids, so existing saves keep working.
- Any unique id works. The sample world uses short ids such as `relic_dash`, `heart_ivy` and `boss_warden`.
- A relic, heart vessel, sword shard or mana vessel counts in the save file from the next save stone on. If the hero falls before saving, it is back in its place. A beaten boss is written to the save at once.

## Completion

The completion percentage on the slot list, the map screen and the Check page weighs each thing found.

| Found | Points each (`Completion`) |
|---|---|
| Room visited (any of its screens) | 1 (`RoomWeight`) |
| Relic | 3 (`RelicWeight`) |
| Heart vessel | 2 (`HeartWeight`) |
| Sword shard or mana vessel | 2 (`UpgradeWeight`) |
| Boss beaten | 4 (`BossWeight`) |
| Chest that holds a piece of gear | 3 (`GearWeight`) |

The percentage is the points found divided by the points in the world, rounded down. It reads 100% only when everything is found; until then it stops at 99%.

The sample world holds 40 rooms, 5 relics, 5 heart vessels, 4 upgrades (2 sword shards, 2 mana vessels), 3 bosses and 4 gear chests: 40 + 15 + 10 + 8 + 12 + 12 = 97 points. One relic there is worth about 3.1%.

The map screen shows the same numbers as one line, for example `53%  ROOMS 25/40  RELICS 3/5  HEARTS 2/5  UPGRADES 2/4  GEAR 2/4  BOSSES 1/3`. A kind the world does not hold is left out of the line.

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

- The Check page counts every relic, heart vessel, upgrade and boss you placed.
- The Problems list shows no `has no id` error and no `There is no save point.` warning.
- In a play test, the save stone shows `SAVED`, and each pickup shows its message.

## Related pages

- [Room](../studio/room.md)
- [Check](../studio/check.md)
- [Abilities and gates](abilities-and-gates.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
- [Skills, mana and upgrades](skills-and-upgrades.md)
- [Secrets, shortcuts and the ending](secrets-and-ending.md)
- [Save data](../extending/save-data.md)
- [Tiles and objects](../reference/tiles-and-objects.md)
