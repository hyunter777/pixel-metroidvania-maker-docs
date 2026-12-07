# Biomes

The Biomes page lists the kit's three biomes and your own. A biome of your own starts as a kit biome and takes only the pieces you change: a new sky, new rock, new light or new music. Use it for an outdoor area, a frozen tower or a sunlit garden, without changing any code.

## What you need

- A world open in the Studio.
- Pictures at 16 pixels per tile for tiles and props, and wide pictures for the backdrop layers.

## Where it is

- The **Biomes** item in the left menu, under CONTENT, or key `9`.
- Your biomes are saved as `BiomeAsset` assets in `Assets/Biomes`. The page lists each one in the Art Set, so the game finds it in a build.

## The list

| Row | Shows |
| --- | --- |
| Keep, Cave, Ruins | The kit's biomes, with the number of rooms that use each. |
| Your biomes | The biome it is based on and the number of rooms that use it. |
| **+ New biome** | Makes a biome based on the Keep. It looks like the Keep until you change a piece. |

## A kit biome

A kit biome shows its preview and two buttons:

- **Make a copy**: a new biome of your own based on it.
- **Use in selected room**: gives the room picked on the Map page this biome.

## A biome of your own

| Card | Fields |
| --- | --- |
| Name and base | **Name** for the Studio's lists. **Based on**: the kit biome that fills every empty piece. |
| Preview | The three backdrop layers, and a sample room in the biome's tiles and props. |
| Backdrop | **Sky**, **Far layer**, **Near layer**. The sky stays put; the far and near layers drift slower than the room. The pictures repeat side by side, so make their left and right edges meet. |
| Walls and floors | **Rock body** (one picture cut into 16 x 16 pieces, laid over every solid tile), **Rock rim**, **Rock tiles** (16 tiles picked by their open sides), **Rock fill**, **Ledge**, **Ledge pieces**, **Back wall body**, **Back wall tiles**, **Opening edges**. |
| Props | **Floor props**, **Ceiling props**, **Wall props**, **Tall pieces**, **Floor tufts**, **Ceiling drips**. The game sets them in rooms by itself. |
| Light and colour | **Haze** (mist low in the room and between the backdrop layers), **Light shafts**, **Shaft strength**, **Ambient light** (the room's own light; brighter for open sky). |
| Music | Plays in every room of the biome. |

Pieces that work together come as one group: set any rock piece and the base's rock pieces stay out, so a kit texture never covers your tiles. The same goes for the back wall pieces and the ledge pieces. Rock tiles take all 16 slots; an empty slot uses the base biome's tile.

**Delete** removes the biome. Rooms, Run floors and templates that use it, in every world, go back to the biome it is based on.

## An outdoor room

1. Press **+ New biome** and name it, for example Forest.
2. Set **Sky**, **Far layer** and **Near layer** to your outdoor pictures, and raise **Ambient light** for daylight.
3. On the Map page, pick a room and set its **Biome** in the side panel to Forest.
4. On the Room page, use the **Air** brush (Terrain group) where the sky shows: Air tiles have no back wall, so the backdrop shows through.
5. Press **▶ Play Test Room**.

## Figure

![The Biomes page with the Ruins picked](../../assets/studio-biomes.png)
The Biomes page with a kit biome picked: its backdrop layers and a sample room.

## Check your result

1. The new biome is in the list and in the **Biome** choices of the side panel, the Settings page and the Run page.
2. The preview shows your pictures, with the base biome's pieces where you left fields empty.
3. In a play test, the room shows your backdrop, light and music.

## Related pages

- [Biomes in the world](../world/biomes.md)
- [Replacing the art](../extending/art.md)
- [Sounds and music](../extending/sounds.md)
- [Room](room.md)
