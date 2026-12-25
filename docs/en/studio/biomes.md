# Biomes

The Biomes page lists the kit's four biomes and your own. A biome of your own starts as a kit biome and takes only the pieces you change: a new sky, rain or snow, new rock, new light or new music. Use it for an outdoor area, a frozen tower or a sunlit garden, without changing any code.

## What you need

- A world open in the Studio.
- Pictures at 16 pixels per tile for tiles and props, and wide pictures for the backdrop layers.

## Where it is

- The **Biomes** item in the left menu, under CONTENT, or key `9`.
- Your biomes are saved as `BiomeAsset` assets in `Assets/Biomes`. The page lists each one in the Art Set, so the game finds it in a build.

## The list

| Row | Shows |
| --- | --- |
| Keep, Cave, Ruins, Forest, Bamboo, Temple | The kit's biomes, with the number of rooms that use each. |
| Your biomes | The biome it is based on and the number of rooms that use it. |
| **+ New biome** | Makes a biome based on the Keep. It looks like the Keep until you change a piece. |

## A kit biome

A kit biome shows its preview and two buttons:

- **Make a copy**: a new biome of your own based on it.
- **Use in selected room**: gives the room picked on the Map page this biome.

## A biome of your own

| Card | Fields |
| --- | --- |
| Name and base | **Name** for the Studio's lists. **Based on**: the kit biome that fills every empty piece. Change the base and the light, haze and weather you left alone follow it. |
| Preview | The backdrop as the game shows it from the room's floor, and a sample room in the biome's tiles and props. |
| Backdrop layers | Up to six pictures behind the room, farthest first. See [Backdrop layers](#backdrop-layers). |
| Simple backdrop | **Sky**, **Far layer**, **Near layer** at the kit's own distances. Used when the biome has no layers. |
| Weather | **Weather** and its **Amount**. See [Weather](#weather). |
| Walls and floors | **Rock body** (one picture cut into 16 x 16 pieces, laid over every solid tile), **Rock rim**, **Rock tiles** (16 tiles picked by their open sides), **Rock fill**, **Ledge**, **Ledge pieces**, **Spikes** (one tile; the Forest has brambles, an empty field takes the base biome's), **Back wall body**, **Back wall tiles**, **Opening edges**. |
| Built pieces | **Masonry body**, **Masonry rim**, **Masonry tufts**, **Masonry drips**, **Walkway pieces** and **Roof pieces** (middle, left end, right end, alone), **Roof underside**, **Posts** (top, shaft, foot), **Structures** (the pictures the Structure brush places). Empty: masonry looks like rock, walkways and roofs like ledges. See [Built paths and structures](../world/built-paths.md). |
| Props | **Floor props**, **Ceiling props**, **Wall props**, **Tall pieces**, **Floor tufts**, **Ceiling drips**. The game sets them in rooms by itself. A floor prop taller than 4 tiles stands only where the room has no back wall, so trees grow outdoors. |
| Light and colour | **Haze** (mist low in the room and between the backdrop layers), **Light shafts**, **Shaft strength**, **Ambient light** (the room's own light; brighter for open sky), **Light strength** (0 to 2: 1 indoors, 1.5 in the Forest; the hero's own light fades as it rises). |
| Sound | The music of every room in the biome, and the hero's left and right footstep. |

Pieces that work together come as one group: set any rock piece and the base's rock pieces stay out, so a kit texture never covers your tiles. The same goes for the back wall pieces, the ledge pieces and the backdrop: with one backdrop picture of your own, nothing of the base's backdrop shows. Rock tiles take all 16 slots; an empty slot uses the base biome's tile.

**Delete** removes the biome. Rooms, Run floors and templates that use it, in every world, go back to the biome it is based on.

## Backdrop layers

Press **+ Add layer** for a new layer in front of the others. The arrows move a layer back or forward, and **✕** removes it.

| Field | Does |
| --- | --- |
| **Picture** | The layer's picture. It repeats side by side, so make its left and right edges meet. The view is 640 x 360 pixels at 16 pixels per unit. |
| **Distance** | 1 stays still on screen like the sky; 0 moves with the room. Far hills sit near 0.9, close trees near 0.5. |
| **Height** | Raises the picture by this many tiles; below zero lowers it. At 0 the picture sits in the middle of the view when the camera rests on the room's floor. |
| **Drift** | Tiles per second the picture slides on its own, for clouds and fog. Below zero slides left. |
| **Tint** | Colours the picture. A lower alpha lets the layers behind show through. |
| **In front** | Draws the layer in front of the hero, sliding past faster than the room, for dark leaves or eaves close to the eye. Keep the middle of the picture clear. |

In a tall room, near layers sink as the camera climbs. Use a picture with a clear top edge there, or a taller one.

![The Backdrop layers card of a biome](../../assets/studio-biomes-layers.png)
The Backdrop layers card.

## Weather

| Weather | Looks like |
| --- | --- |
| Embers | The kit's slow sparks. |
| None | Clear air. |
| Rain | Slanted streaks. |
| Snow | Slow white flakes. |
| Leaves | Orange and green leaves on the wind. |
| Fireflies | A few warm points that wander and fade. |
| Dust | Small pale motes. |

**Amount** 1 is the usual, 3 is a storm and 0 is none. The weather is a look only: it changes nothing in the hero's movement.

![A room in the rain](../../assets/biome-rain.png)
A room with three backdrop layers and rain.

## An outdoor room

1. Press **+ New biome** and name it, for example Forest.
2. Press **+ Add layer** for the sky, the clouds, the hills and the trees, and set each **Picture** and **Distance**. Give the clouds a **Drift** of 0.5.
3. Pick a **Weather**, and raise **Ambient light** for daylight.
4. On the Map page, pick a room and set its **Biome** in the side panel to Forest.
5. Set its **Width**, up to 16 screens, and press **Open air**: the back wall and the ceiling go, and the backdrop shows through. For a window in an indoor room, use the **Air** brush (Terrain group) on the Room page.
6. Press **▶ Play Test Room**.

## Figure

![The Biomes page with the Temple picked](../../assets/studio-biomes.png)
The Biomes page with a kit biome picked: its backdrop layers and a sample room.

## Check your result

1. The new biome is in the list and in the **Biome** choices of the side panel, the Settings page and the Run page.
2. The preview shows your pictures, with the base biome's pieces where you left fields empty.
3. In a play test, the room shows your backdrop, weather, light and music.

## Related pages

- [Biomes in the world](../world/biomes.md)
- [Replacing the art](../extending/art.md)
- [Sounds and music](../extending/sounds.md)
- [Room](room.md)
