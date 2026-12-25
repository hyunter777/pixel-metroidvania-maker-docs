# Map

The Map page shows the whole world as a grid of screens. Here you add rooms, move them, link them with doorways, choose which ability opens each doorway, and set shortcut doors.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Map** (key `1`).

## The grid

One cell is one screen of the game: 40 tiles across and 23 tiles down. A room covers 1 to 4 cells across and 1 to 3 cells down.

| Mark | Meaning |
|---|---|
| `▶` before the name | The start room |
| `S` | The room has a save stone |
| `◆` | The room has a relic |
| `☠` | The room has a boss |
| Gold outline | A picked room |
| Red outline | A room with an error |
| Small square on a border | A doorway; its colour shows the gate (legend at the bottom: Doorway, Dash gate, Air gate, Claw gate, Strike gate, Rune gate, Shortcut) |
| Bright bar on a shortcut marker | The side the shortcut door opens from |

Each room shows a small picture of its tiles. When a room is too small for its name, hover over it to read the whole name.

## Zoom and scroll

| Control | What it does |
|---|---|
| Mouse wheel | Zooms in and out around the mouse (25% to 400%) |
| Middle drag, or `Space` + drag | Scrolls the map |
| **−** / **+** | Zoom out and in |
| **Fit** or `F` | Shows the whole world |

## Tools

| Tool | What a click does |
|---|---|
| **Select / Move** | Click a room to pick it. `Shift` + click adds or removes a room from the picked group. Drag on empty space to pick every room inside the box. Drag a picked room to move the whole group. Double-click a room to open it on the Room page |
| **Add Room** | Shows the [template list](templates.md) on the left. Click an empty cell to place the picked template there |
| **Link / Gate** | Click near the border between two rooms. Each click moves that doorway one step: doorway, Dash gate, Air gate, Claw gate, then Strike gate (floor and ceiling doorways) or Rune gate (side doorways), shortcut door opening from the left or the room below, shortcut door opening from the right or the room above, no doorway |

The line next to the tools repeats what the current tool does. After each click with **Link / Gate**, a short note names the new state, for example `Rune gate` or `Shortcut door (opens from the left)`. Hover over a doorway marker to read the same name.

## Moving and deleting rooms

- A dragged group moves together. Doorways between rooms of the group move with them; doorways to rooms left behind are removed.
- A room never lands on another room. When the way is blocked, the group slides along the free direction, across or up and down.
- `Delete` or `Backspace` deletes the picked rooms and every doorway that touches them. A world keeps at least one room; the start room moves to a room that is left.
- One drag is one undo step.

## The side panel for a room

| Field | What it does |
|---|---|
| **Name** | The name on the map and in the slot list of the title screen |
| **Width** / **Height** | Screens across (1 to 16) and down (1 to 6). A drag counts when you let go, a typed number when you press `Enter`. A size that overlaps another room is refused |
| **Biome** | **Keep**, **Cave**, **Ruins**, **Forest** or a biome of your own: tiles, backgrounds, light and music (see [Biomes](../world/biomes.md)) |
| **Music** | A track for this room alone, for a village or a shrine. Empty: the music of the biome |
| **Run template** | [Run mode](../world/run-mode.md) can copy this room to make its floors (also on the [Run](run.md) page) |
| **Make start room** | A new game starts in this room |
| **Delete room** | Deletes the room and its doorways |
| **Save as Template** | Keeps the room as a [room template](templates.md) |
| **Open air** | Makes an outdoor room: takes away the back wall and the ceiling, so the biome's sky shows |

With several rooms picked, the panel shows their count, **Delete n rooms** and **Pick only** for the room clicked last.

## Workflow

1. Choose **Add Room**, pick a template and click an empty cell next to a room.
2. Choose **Select / Move** and drag the new room where you want it.
3. Choose **Link / Gate** and click the border between two rooms until the gate or shortcut door you want shows.
4. Press `F` to see the whole world.

## Figure

![The Map page with three rooms picked and doorway marks on their borders.](../../assets/studio-map.png)

The Map page with a group of rooms picked.

## Check your result

The Check page and the problems panel show `Route:` with every room reachable.

## Related pages

- [Room templates](templates.md)
- [Rooms and doorways](../world/rooms-and-doorways.md)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Secrets, shortcuts and the ending](../world/secrets-and-ending.md)
- [Keys and mouse](keys.md)
