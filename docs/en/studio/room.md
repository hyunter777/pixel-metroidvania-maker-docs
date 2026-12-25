# Room

The Room page shows the picked room at full size. Here you place tiles, secret walls, save stones, upgrades, relics, enemies, bosses and the Ending Altar, and move or delete them.

## What you need

- A room picked on the [Map](map.md) page (double-click a room to open it here).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Room** (key `2`).

## The bar above the room

| Item | What it does |
|---|---|
| **Game tiles** / **Colours** | Shows the room with the tiles the game uses, or each tile as a flat colour |
| **−** / **+** / **Fit** | Zoom out, zoom in, show the whole room (`F`) |
| **Paint (B)** | Left drag places the brush. Click an object to pick it |
| **Erase (E)** | Left drag erases |
| **Box (R)** | Drag a box to fill it with a terrain brush. `Shift` + drag does the same with any tool; a box with the right button or the Erase tool clears it |
| Brush groups | **Terrain**, **Objects**, **Enemies**, **Bosses**, **Devices**, **Built**, **Story**, **Relics**, and a group for [your own objects](../extending/own-objects.md); the brushes of the open group show below |

## Brushes

| Group | Brushes |
|---|---|
| Terrain | Air, Rock, Ledge, Spikes, Back wall, Secret wall |
| Objects | Start, Save, Torch, Heart, Sword shard, Mana vessel, Ending altar, Chest, Merchant |
| Enemies | Crawler, Flyer, Brute, Spitter, Shield, Archer, Wisp, Leaper, Samurai, Spear monk, Raider, then the [enemies you made](own-enemies.md) |
| Bosses | Boss (Gate Warden), Boss 2 (Cinder Harrier), Boss 3 (Banner Captain) |
| Devices | Key, Locked door, Lever, Iron door, Moving platform, Crumbling platform. See [Keys, levers, platforms and fast travel](../world/devices.md) |
| Built | Masonry, Walkway, Roof, Structure. With Structure open, **Piece** and **In front of the hero** above the canvas set what the next click places. See [Built paths and structures](../world/built-paths.md) |
| Story | Person, Sign, Request item. **Who** and **Request** above the canvas set what the next click places. See [People and requests](../world/people-and-requests.md) |
| Relics | Dash relic, Air relic, Claw relic, Strike relic, Bolt relic |

Every brush is listed with its meaning in [Tiles and objects](../reference/tiles-and-objects.md).

With **Game tiles** on, a secret wall shows as rock with its cracks plain and a violet tint, so you see it while you build. In the game the cracks are faint. See [Secrets, shortcuts and the ending](../world/secrets-and-ending.md).

## Mouse

| Move | What it does |
|---|---|
| Left drag | Places the brush; terrain follows the mouse in a line with no gaps |
| Right drag | Erases with any tool. Erasing an object removes the object first |
| Click an object | Picks it; drag it to move it. A rock tile or another object refuses the move |
| Wheel | Zooms around the mouse (5% to 400%) |
| Middle drag, or `Space` + drag | Scrolls the room |

Objects go one per click. Placing an object on rock or on a secret wall turns that tile into back wall (air in an outdoor room) so the object has room to stand.

## Object properties

When an object is picked, the side panel shows it:

| Field | What it does |
|---|---|
| X / Y | Tiles from the left and up from the bottom of the room |
| **Relic** | For relics: the ability it gives. Changing it gives the relic a new save id |
| **Save id** | For save stones, relics, heart vessels, sword shards, mana vessels, chests and bosses: the name the save uses to remember that it was taken, opened or beaten |
| **Elite** | Enemies only: makes it an elite (ember-gold rim, tougher, more gold). The line under it shows the gold it drops. On the room an elite has a gold outline |
| **Holds** | Chests only: a piece of gear from the world's gear list, or **Gold**. A warning shows when another chest holds the same piece |
| **Sells** | Merchants only: the stock in shop order with prices, ▲ ▼ to reorder, ✕ to take out, **Add to the shop…** and the total. Without a gear list the merchant stays away in the game |
| **Who** | People only: the person who stands here. **Open on the People page** shows their lines |
| **Text** | Signs only: what the sign says. Each line is a page |
| **Request** | Request items only: the request the item belongs to |
| **Fighter** | Enemies of your own only: which one stands here. **Edit this fighter** opens it on the Enemies page |
| **Delete object** | Removes it (or press `Delete`) |
| **Unpick** | Clears the pick |

Save ids are made when the object is placed, for example `save_room3`, `relic_dash_room5`, `shard_room7` or `chest_room2`. Renaming the room later keeps the id, so existing saves keep working.

A placed structure shows its picture with a thin frame at its tile; click the frame to pick it.

## Workflow

1. Open a room (double-click it on the Map page).
2. Choose **Terrain > Rock** and drag to build walls and floors; choose **Ledge** for one-way platforms.
3. Choose **Objects > Save** and click just above the floor to place a save stone.
4. Choose an enemy and click where it starts.
5. Click an object to pick it and drag it to a better spot.

## Figure

![The Room page with the game tile preview of the Lantern Village and the Shrine Keeper picked.](../../assets/studio-room.png)

The Room page with **Game tiles** on, the **Story** group open and a person picked.

## Check your result

The Check page lists no object buried in rock and no object outside the room.

## Related pages

- [Tiles and objects](../reference/tiles-and-objects.md)
- [Enemies and bosses](../world/enemies-and-bosses.md)
- [Save stones, hearts and relics](../world/pickups.md)
- [Secrets, shortcuts and the ending](../world/secrets-and-ending.md)
- [Keys and mouse](keys.md)
