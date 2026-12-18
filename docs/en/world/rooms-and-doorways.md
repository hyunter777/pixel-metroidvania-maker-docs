# Rooms and doorways

A world is a grid of screen-sized cells. This page gives the sizes of screens and rooms, shows where the game opens a doorway between two rooms, lists the tile kinds and gives the hero's jump reach for laying out a room.

## What you need

- A world open in the Studio (`Tools > Pixel Metroidvania Maker > Studio`). The sample world is `Assets/PixelMetroidvania/Data/SampleWorld.asset`.
- At least two rooms on the Map page, to link them.

## Where it is

- Rooms are added, moved, linked and deleted on the [Map](../studio/map.md) page. Room size, name and biome are in the side panel.
- Tiles and objects are placed on the [Room](../studio/room.md) page.
- The data lives in the `WorldData` asset: a list of rooms (`RoomData`) and a list of doorways (`LinkData`).

## Screens and cells

| Item | Value |
|---|---|
| One screen (one cell of the map) | 40 tiles wide, 23 tiles tall (`WorldData.CellW`, `WorldData.CellH`) |
| One tile | 16 pixels |
| Game camera | 640x360 pixels, so 40 x 22.5 tiles of one screen are in view |
| Room width | 1 to 16 screens (side panel **Width**) |
| Room height | 1 to 6 screens (side panel **Height**) |
| Largest room | 16x6 screens: 640 x 138 tiles |
| Tile position inside a room | x counts from the left edge, y counts up from the bottom row |

A room covers a block of cells. Two rooms never share a cell: the Studio refuses a resize or move that runs into another room and shows "Another room is in the way".

### What a new room holds

A room made by **Add Room** without a template has a one-tile outer wall, a two-tile floor, a one-tile ceiling, back wall behind every open tile and two torches. Its id is `room` plus a number (for example `room26`) and its name is `Room` plus a number. Rooms made from a template take the template's tiles and objects instead; see [Room templates](../studio/templates.md).

### Long and outdoor rooms

- The view scrolls through the whole room, so one room of 16 screens is a level the hero runs through without a fade.
- Two rooms of the same biome are joined: at the doorway the view slides from one room into the other in about half a second, with both rooms in sight. The hero keeps walking in slow motion and the enemies wait. A doorway into another biome fades. Turn **Join rooms** off on the [Settings](../studio/settings.md) page to fade at every doorway.
- **Open air** in the side panel makes a room an outdoor room: the back wall goes, and so does a ceiling up to four tiles thick. Floors, ledges, pillars and objects stay. The room's top edge still stops the hero.
- A boss in a long room sleeps until the hero is about a screen and a half away.

### Resizing, moving and deleting

| Action | What happens to doorways and objects |
|---|---|
| Grow a room | Tiles stay where they are, anchored at the bottom-left corner. An outdoor room (open along the top) grows outdoors, any other room gets back wall and a ceiling. Doorways between the room's own cells are removed. |
| Shrink a room | As above, and objects outside the new size are removed. The Studio says how many; `Ctrl+Z` brings them back. |
| Move rooms | Doorways between rooms that move together move along. Doorways to rooms left behind are removed. |
| Delete rooms | Every doorway that touches a deleted room is removed. A world keeps at least one room. |

## Doorways

A doorway (`LinkData`) joins two neighbouring cells that belong to two different rooms. It is either a side doorway (cells side by side) or a floor/ceiling doorway (cells stacked). The game opens the wall for you when the room loads; the room's own tiles stay as you made them, and the Studio's **Game tiles** preview shows the opening.

| Doorway | Where the opening is | Size |
|---|---|---|
| Side doorway | The last two columns of the left cell and the first two columns of the right cell, from the third tile row of that screen upward (rows 2 to 5, counted from the bottom of the screen) | 4 tiles tall, 2 tiles deep in each room |
| Floor/ceiling doorway | Columns 18 to 21 of the screen: the top two rows of the lower cell and the bottom two rows of the upper cell | 4 tiles wide, 2 tiles deep in each room |

Rules the game applies when it opens a doorway:

- Under a side doorway, rows 0 and 1 of the screen become solid, so the two-tile floor continues through the opening.
- A Ledge tile inside a floor/ceiling opening stays, so the hero lands on it when coming up.
- A hero who leaves a room upward gets a push that carries them onto the floor above the opening.
- Outside the room, everything is solid rock except the open doorways.
- A gated doorway is filled with its gate until the hero opens it. See [Abilities and gates](abilities-and-gates.md).
- During a boss fight every open doorway of the room is sealed. See [Enemies and bosses](enemies-and-bosses.md).

Keep the three tiles inside each opening (hero height) free of rock, spikes and objects. **Add Room** looks for such a clear spot when it links a new room to its neighbour, and shows a notice when the opening leads into rock.

## Tile kinds

| Character | Studio brush | In the game |
|---|---|---|
| `.` | Air | Empty space with no back wall behind it. |
| `#` | Rock | Solid block. Edge and corner pieces follow the neighbouring rock. |
| `=` | Ledge | One-way platform: the hero jumps up through it and stands on it. Down + Jump drops through. |
| `^` | Spikes | Hazard: touching it costs one heart and puts the hero back on the last safe ground. |
| `w` | Back wall | Wall behind the room. No collision. |
| `x` | Secret wall | Solid like rock until three sword hits break it. See [Secrets, shortcuts and the ending](secrets-and-ending.md). |
| `b`, `_`, `r` | Masonry, Walkway, Roof | Solid, one-way, one-way: the built tiles. See [Built paths and structures](built-paths.md). |

The full list with object kinds is in [Tiles and objects](../reference/tiles-and-objects.md).

## Jump reach for layout

These numbers come from the default `Assets/PixelMetroidvania/Data/FeelSettings.asset` (run 10 tiles per second, jump height 5.6 tiles, time to the top 0.46 seconds). They are rounded; test a tight jump with **▶ Play Test Room**.

| Move | Reach |
|---|---|
| Hero body | About 0.7 tiles wide and 2.15 tiles tall: a passage needs 3 open tiles of height |
| Full jump (hold Jump) | Rises about 5.6 tiles: the hero lands on a ledge 5 tiles above the floor |
| Short jump (tap Jump) | Lower; releasing Jump early keeps 42% of the upward speed |
| Running jump over a flat gap | About 9 tiles; a gap of 7 tiles leaves room for error |
| Double jump (Air relic) | The second jump rises about 4.4 tiles more: a ledge 9 tiles above the floor is in reach |
| Dash (Dash relic) | 27 tiles per second for 0.16 seconds: about 4 tiles with no fall; once on the ground and once in the air |
| Wall jump (Claw relic) | Slides down a wall at up to 4.5 tiles per second; the jump kicks off at 12 tiles per second sideways |
| Down slam (Strike relic) | Plunges at 32 tiles per second; hits every enemy within 2.6 tiles of the landing |

## Workflow

1. Open the Studio and go to the **Map** page.
2. Pick the **Add Room** tool and click an empty cell next to an existing room. The new room is linked to its neighbour with a plain doorway.
3. With the room selected, set **Width** and **Height** in the side panel.
4. Pick the **Link / Gate** tool and click the border between two rooms to add a doorway where you want one.
5. Double-click the room (or open the **Room** page) and place floors and ledges so the hero can reach each doorway, using the jump reach table.
6. Keep three tiles inside each opening free of rock, spikes and objects.

## Figure

![Bell Tower, a two-screen room, on the Map page and the Room page](../../assets/world-doorways.png)
Bell Tower, a room two screens high, on the Map page (left) and the Room page (right). Its doorways sit on the left and right sides of both screens.

## Check your result

- The **Check** page lists no doorway warnings ("A doorway leads to an empty cell", "A doorway sits inside room").
- The route line counts every room, for example `34/34 rooms` in the sample world.
- **▶ Play Test Room** lets the hero walk through each doorway of the room.

## Related pages

- [Map](../studio/map.md)
- [Room](../studio/room.md)
- [Room templates](../studio/templates.md)
- [Abilities and gates](abilities-and-gates.md)
- [Hero feel](../extending/feel.md)
- [Tiles and objects](../reference/tiles-and-objects.md)
