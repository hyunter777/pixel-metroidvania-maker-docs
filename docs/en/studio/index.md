# Studio overview

The Studio is the one window where you build a world: rooms on a map, the tiles and objects inside them, enemies and bosses, checks and play tests. It reads and writes one `WorldData` asset and needs no code.

## What you need

- The kit imported and the sample game running (see [Installation](../getting-started/installation.md)).

## Where it is

Open **Tools > Pixel Metroidvania Maker > Studio**. The window opens on the last world you edited, or on the sample world `Assets/PixelMetroidvania/Data/SampleWorld.asset`.

## The five areas

| Area | Where | What it holds |
|---|---|---|
| Top bar | Top row | The world field, the status badge, **New World**, **Undo**, **Redo**, **Keys**, **Side Panel**, **▶ Play Test Room** and **▶ Play from Start** |
| Left menu | Left column | Eleven pages in five groups: WORLD (**Map**, **Room**), CONTENT (**Enemies**, **People**, **Gear**, **Biomes**, **Sounds**), MODES (**Run**), TEST (**Check**, **Play Test**), SYSTEM (**Settings**). The number beside a page counts the rooms, the enemy kinds placed, the people, the gear pieces, the run templates or the problems |
| Centre | Middle | The page you picked |
| Side panel | Right column, on the Map and Room pages | The picked object, then the picked room: name, size, biome, music, **Run template**, start room, delete, **Save as Template** and **Open air** |
| Problems panel | Bottom row | The problem count, the rooms, relics, hearts, upgrades, bosses and gear of the world, the route a new game takes, and one line per problem. Click a line to go to the problem |

Keys `1` to `9`, `0` and `-` open the pages in this order: Map, Room, Enemies, Check, Play Test, Settings, Gear, Run, Biomes, Sounds, People. Hover a page in the left menu to read its key.

## Top bar

| Item | What it does |
|---|---|
| World field | The world being edited. Drop another `WorldData` asset here to switch worlds |
| Status badge | **Ready** in green, `n warnings` in orange or `n errors` in red. Click it to show or hide the problems panel |
| **New World** | Asks for a file name and folder (by default `Assets/PixelMetroidvania/Data`), then makes a world with one room called Entrance and a Player Start |
| **Undo** / **Redo** | The same as `Ctrl+Z` and `Ctrl+Y`. Every room, tile, object and doorway change is one undo step; dragging a group of rooms is one step |
| **▶ Play Test Room** | Plays the picked room with the abilities, hearts and spawn point set on the [Play Test](play-test.md) page. Key `P` |
| **▶ Play from Start** | Plays a new game exactly as a player gets it: start room, no abilities, normal hearts |
| **Keys** | Shows the keys and mouse moves of the current page (see [Keys and mouse](keys.md)) |
| **Side Panel** | Shows or hides the right column. The button shows only on the Map and Room pages |

## Workflow

1. Open the Studio and press **New World**, or keep the sample world.
2. Add and arrange rooms on the [Map](map.md) page, starting from [room templates](templates.md).
3. Shape each room on the [Room](room.md) page: tiles, save stones, relics, enemies, bosses.
4. Link rooms and set gates with the **Link / Gate** tool on the Map page.
5. Add [people](people.md) who talk and give requests, if your world tells a story.
6. Read the [Check](check.md) page until it says the world is ready to play.
7. Press **▶ Play from Start** to play the world as a player does.

## Figure

![The Studio window with the top bar, left menu, Map page, side panel and problems panel.](../../assets/studio-overview.png)

The Studio on the Map page of the sample world.

## Check your result

The problems panel ends with `Route: n/n rooms`: every room of the world is reachable from the start room.

## Related pages

- [Map](map.md)
- [Room](room.md)
- [Keys and mouse](keys.md)
- [First world in ten minutes](../getting-started/first-world.md)
