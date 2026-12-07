# Room templates

A room template is a ready-made room: its size, tiles and objects. The **Add Room** tool on the Map page places a copy of the picked template, so a corridor, a climb or a boss arena takes one click.

## What you need

- A world open on the [Map](map.md) page.

## Where it is

Map page, tool **Add Room**. The template list opens on the left of the map. Templates are `RoomTemplate` assets; the six that ship with the kit are in `Assets/PixelMetroidvania/Data/RoomTemplates`. Any `RoomTemplate` asset in the project shows up in the list.

## The six templates

| Template | Size | What is in it |
|---|---|---|
| Empty Room | 1 × 1 | Floor, walls and two torches |
| Corridor | 2 × 1 | One-way ledges at two heights and one Crawler |
| Shaft | 1 × 2 | One-way ledges four tiles apart, taking turns left and right, so the hero climbs straight up |
| Save Room | 1 × 1 | A save stone on a low step between two torches |
| Relic Room | 1 × 1 | A Dash relic on a stone pedestal; pick it on the Room page and choose another in **Relic** in the side panel |
| Boss Room | 2 × 1 | The Gate Warden with side ledges and a middle bridge |

Each row of the list shows a small picture, the size, and marks: `☠` boss, `S` save stone, `◆` relic. The picked template's description shows under the list.

## Placing a template

1. On the Map page choose **Add Room**.
2. Click a template in the list.
3. Move the mouse over the map. An outline shows where the room goes: its bottom-left screen sits on the cell under the mouse. Green means it fits; red means another room is in the way.
4. Click. The room appears and is picked.

The new room gets its own id, the biome set on the [Settings](settings.md) page, and fresh save ids for its save stones, relics, hearts and bosses. A Player Start in a template is left out: a world has one start. If a neighbouring room touches the new one, a plain doorway joins them at a spot that is open on both sides. `Ctrl+Z` removes the room again.

## Saving your own template

1. Pick a room on the Map page.
2. Press **Save as Template** in the side panel.

The template is saved in `Assets/PixelMetroidvania/Data/RoomTemplates` with the room's name and is picked in the list at once.

## Template asset fields

| Field | What it does |
|---|---|
| `description` | Shown under the list when the template is picked |
| `order` | Templates are listed from the lowest number up |
| `room` | Size (screens across and down), tiles and objects. The room name becomes the new room's name |

The room id, map cell and biome stored in a template are not used. A template with a wrong size, a row of the wrong length, an unknown tile or an object outside the room shows its problem in red in the list and is not placed.

## Figure

![The Add Room tool with the template list and a green outline on the map.](../../assets/studio-templates.png)

Placing the Boss Room template: the green outline fits.

## Check your result

After placing a room, the Check page lists no new error, and the new room is joined to its neighbour with a doorway.

## Related pages

- [Map](map.md)
- [Room](room.md)
- [Rooms and doorways](../world/rooms-and-doorways.md)
