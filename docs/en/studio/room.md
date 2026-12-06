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
| Brush groups | **Terrain**, **Objects**, **Enemies**, **Bosses**, **Relics**; the brushes of the open group show below |

## Brushes

| Group | Brushes |
|---|---|
| Terrain | Air, Rock, Ledge, Spikes, Back wall, Secret wall |
| Objects | Start, Save, Torch, Heart, Sword shard, Mana vessel, Ending altar |
| Enemies | Crawler, Flyer, Brute, Spitter, Shield |
| Bosses | Boss (Gate Warden), Boss 2 (Cinder Harrier) |
| Relics | Dash relic, Air relic, Claw relic, Strike relic, Bolt relic |

Every brush is listed with its meaning in [Tiles and objects](../reference/tiles-and-objects.md).

With **Game tiles** on, a secret wall shows as rock with its cracks plain and a violet tint, so you see it while you build. In the game the cracks are faint. See [Secrets, shortcuts and the ending](../world/secrets-and-ending.md).

## Mouse

| Move | What it does |
|---|---|
| Left drag | Places the brush; terrain follows the mouse in a line with no gaps |
| Right drag | Erases with any tool. Erasing an object removes the object first |
| Click an object | Picks it; drag it to move it. A rock tile or another object refuses the move |
| Wheel | Zooms around the mouse (12.5% to 400%) |
| Middle drag, or `Space` + drag | Scrolls the room |

Objects go one per click. Placing an object on rock or on a secret wall turns that tile into back wall so the object has room to stand.

## Object properties

When an object is picked, the side panel shows it:

| Field | What it does |
|---|---|
| X / Y | Tiles from the left and up from the bottom of the room |
| **Save id** | For save stones, relics, heart vessels, sword shards, mana vessels and bosses: the name the save uses to remember that it was taken or beaten |
| **Delete object** | Removes it (or press `Delete`) |
| **Unpick** | Clears the pick |

Save ids are made when the object is placed, for example `save_room3`, `relic_dash_room5` or `shard_room7`. Renaming the room later keeps the id, so existing saves keep working.

## Workflow

1. Open a room (double-click it on the Map page).
2. Choose **Terrain > Rock** and drag to build walls and floors; choose **Ledge** for one-way platforms.
3. Choose **Objects > Save** and click just above the floor to place a save stone.
4. Choose an enemy and click where it starts.
5. Click an object to pick it and drag it to a better spot.

## Figure

![The Room page with the game tile preview and a picked save stone.](../../assets/studio-room.png)

The Room page with **Game tiles** on and an object picked.

## Check your result

The Check page lists no object buried in rock and no object outside the room.

## Related pages

- [Tiles and objects](../reference/tiles-and-objects.md)
- [Enemies and bosses](../world/enemies-and-bosses.md)
- [Save stones, hearts and relics](../world/pickups.md)
- [Secrets, shortcuts and the ending](../world/secrets-and-ending.md)
- [Keys and mouse](keys.md)
