# Tiles and objects

Every room is made of tiles and objects. This page lists each tile character with its Studio brush, and each object kind with its palette name, what it does in the game and its save id.

## What you need

- A world open in the Studio, or the world asset open as text to read its tile rows.

## Where it is

- The palette is on the [Room](../studio/room.md) page, in groups: Terrain, Objects, Enemies, Bosses, Devices, Built, Story and Relics.
- In the world asset, each room stores its tiles as text rows (`RoomData.rows`, top row first) and its objects as a list (`RoomData.entities`) with a kind, a tile position (`x` from the left, `y` up from the bottom) and an id.
- Code: `Assets/PixelMetroidvania/Runtime/Data/WorldData.cs` (the `EntityKind` enum and `RoomData`).

## Tiles

Palette group **Terrain**.

| Character | Brush | Collision | In the game |
|---|---|---|---|
| `.` | Air | None | Empty space; the background shows through. |
| `#` | Rock | Solid | Solid block. The edge and corner pieces follow the neighbouring rock. Objects on rock get a `buried in rock` warning. |
| `=` | Ledge | One-way | Platform the hero jumps up through and stands on. Down + Jump drops through it. |
| `^` | Spikes | Hazard | Touching it costs one heart and puts the hero back on the last safe ground. |
| `w` | Back wall | None | Wall tile behind the room, for depth. |
| `x` | Secret wall | Solid | Looks like rock with faint cracks on faces open to air. Breaks after 3 sword hits and becomes air; the save keeps it broken. Objects on it get a `buried in rock` warning. See [Secrets, shortcuts and the ending](../world/secrets-and-ending.md). |

Palette group **Built**. See [Built paths and structures](../world/built-paths.md).

| Character | Brush | Collision | In the game |
|---|---|---|---|
| `b` | Masonry | Solid | Stone base. In a biome without masonry pieces it looks like rock. |
| `_` | Walkway | One-way | Wooden floor on posts. In a biome without walkway pieces it looks like a ledge. |
| `r` | Roof | One-way | Tiled roof to stand on, with eaves under it. In a biome without roof pieces it looks like a ledge. |

Erasing a tile (right drag) leaves back wall inside the room, and air on the outer wall, the two floor rows and the top row. In an outdoor room (open along the top) it leaves air everywhere. The Box tool (R, or Shift+drag) fills a box with a Terrain brush.

## Objects

The number is the value stored in the world asset; the list only grows at the end, so saved worlds keep their meaning.

| No. | Object kind | Palette name (group) | What it does | Save id made by the Studio |
|---|---|---|---|---|
| 0 | `PlayerStart` | Start (Objects) | Where a new game begins. One per world: placing it removes the old one and makes its room the start room. | None |
| 1 | `SavePoint` | Save (Objects) | Save stone: Up or Confirm next to it saves the game and refills the hearts; the hero respawns here after a fall. | `save_<room id>` |
| 2 | `DashRelic` | Dash relic (Relics) | Grants the dash; opens Dash gates. | `relic_dash_<room id>` |
| 3 | `Crawler` | Crawler (Enemies) | Walks along the floor and turns at walls and ledges. 3 hits. | None |
| 4 | `Flyer` | Flyer (Enemies) | Hovers and drifts toward the hero when close. 2 hits. | None |
| 5 | `Brute` | Brute (Enemies) | Patrols, then charges when the hero is level with it. 6 hits. | None |
| 6 | `Warden` | Boss (Bosses) | The Gate Warden: hammer slams, floor shockwaves and leaps. Seals the room while the fight lasts. 30 hits. | `boss_<room id>` |
| 7 | `Torch` | Torch (Objects) | Light and a looping crackle near it. No collision. | None |
| 8 | `DoubleJumpRelic` | Air relic (Relics) | Grants the double jump; opens Air gates. | `relic_doublejump_<room id>` |
| 9 | `WallJumpRelic` | Claw relic (Relics) | Grants the wall jump; opens Claw gates. | `relic_walljump_<room id>` |
| 10 | `SlamRelic` | Strike relic (Relics) | Grants the down slam; opens Strike gates. | `relic_slam_<room id>` |
| 11 | `Spitter` | Spitter (Enemies) | Stands still and spits a bolt along a clear line; a sword hit sends the bolt back. 3 hits. | None |
| 12 | `ShieldKnight` | Shield (Enemies) | Blocks hits from the side it faces and answers with a shield bash. 6 hits. | None |
| 13 | `Harrier` | Boss 2 (Bosses) | The Cinder Harrier: hovers, dives, throws bolt volleys and sweeps in its second phase. Seals the room while the fight lasts. 20 hits. | `boss_<room id>` |
| 14 | `HeartVessel` | Heart (Objects) | One more heart, and every heart refilled. | `heart_<room id>` |
| 15 | `BoltRelic` | Bolt relic (Relics) | Grants the Spirit Bolt and fills the mana; opens Rune gates. | `relic_bolt_<room id>` |
| 16 | `SwordShard` | Sword shard (Objects) | Sword damage +1. | `shard_<room id>` |
| 17 | `ManaVessel` | Mana vessel (Objects) | Two more mana pips, and the mana filled. | `vessel_<room id>` |
| 18 | `EndingAltar` | Ending altar (Objects) | Up or Confirm in front of it saves the game and shows the ending screen. | None |
| 19 | `Merchant` | Merchant (Objects) | Up in front of it opens the shop; sells its stock list. Shown only in a world with a gear list. | None |
| 20 | `Chest` | Chest (Objects) | Any strike opens it; gives its piece of gear, or 20 gold when it holds none. Stays open in the save. | `chest_<room id>` |

| No. | Object kind | Palette name (group) | What it does | Save id made by the Studio |
|---|---|---|---|---|
| 32 | `Samurai` | Samurai (Enemies) | Duels at sword's length: a cut, two cuts or an overhead. 7 hits. | None |
| 33 | `SpearMonk` | Spear monk (Enemies) | Keeps its distance, thrusts and sweeps, and leaps back after two hits. 5 hits. | None |
| 34 | `AxeRaider` | Raider (Enemies) | Runs in; its big blows go on when it is hit. 8 hits. | None |
| 35 | `Captain` | Boss 3 (Bosses) | The Banner Captain: cuts, dashes and an overhead with floor waves. Seals the room while the fight lasts. 40 hits. | `boss_<room id>` |
| 36 | `Person` | Person (Story) | Someone from the People page: talks, trades and gives requests. Up in front of them. | None; the save keeps the person's own id |
| 37 | `Sign` | Sign (Story) | Up in front of it reads its text, one page per line. | None |
| 38 | `RequestItem` | Request item (Story) | An item a Bring request asks for. Walking into it takes it. | `request_item_<room id>` |
| 39 | `OwnFighter` | The name you gave it (Enemies) | An enemy you made from a kit fighter. See [Making your own enemies](../studio/own-enemies.md). | None |

The **Structure** object (Built group, number 31) is a picture of the room's biome: a hall, a gate, a bridge arch. Its **Piece** names the picture and **In front** draws it in front of the hero. It has no collision and no save id, and it stands on rock as well as in air. See [Built paths and structures](../world/built-paths.md).

Save id rules:

- The Studio gives the id the moment the object is placed. A second object of the same id in the world gets `_2`, then `_3`.
- Renaming a room does not change the ids.
- Any unique id works; the sample world uses short ids such as `save_gate`, `relic_air` and `boss_harrier`.
- The save file lists relics, heart vessels, sword shards and mana vessels taken, chests opened and bosses beaten by these ids. Save stone ids are used by the route check.
- An object without an id is known to the game as `<room id>_<index>`, its place in the room's object list. Relics, heart vessels, sword shards, mana vessels and bosses without an id get an error on the Check page.

## Placing rules

- Objects are placed one per click, never by dragging.
- One object per tile. Placing an object on a tile that holds one replaces it.
- An object placed on rock or on a secret wall turns that tile into back wall, so the object has room.
- An object stands on its tile: place ground objects on the tile just above the floor.
- Click a placed object with the Paint tool to pick it; drag it to move it, or press Delete to remove it.

## Workflow

1. Open the **Room** page and select a room.
2. Pick a group and a brush.
3. Left drag to place tiles, or click once to place an object.
4. Click an object to pick it and read its **X**, **Y** and **Save id** in the side panel.

## Figure

![The palette groups on the Room page](../../assets/ref-objects.png)
The palette groups on the Room page.

## Check your result

- Each object shows its palette name above it on the Room page.
- Relics, heart vessels, sword shards, mana vessels, save stones and bosses show a **Save id** when picked.
- The Check page shows no `has no id` error and no `buried in rock` warning.

## Related pages

- [Room](../studio/room.md)
- [Built paths and structures](../world/built-paths.md)
- [Rooms and doorways](../world/rooms-and-doorways.md)
- [Save stones, hearts and relics](../world/pickups.md)
- [Enemies and bosses](../world/enemies-and-bosses.md)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Problems list](problems.md)
