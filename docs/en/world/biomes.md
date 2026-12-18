# Biomes

A biome sets the look and sound of one room: its tiles, backgrounds, light colour and music. This page lists the six biomes, what each one changes, and how new rooms get their biome.

## What you need

- A world open in the Studio.
- The Art Set built from the kit's art (`Assets/PixelMetroidvania/Data/ArtSet.asset`). See [Replacing the art](../extending/art.md).

## Where it is

- A room's biome: the **Biome** field in the side panel of the [Map](../studio/map.md) and [Room](../studio/room.md) pages.
- The biome of new rooms: **Biome of new rooms** on the [Settings](../studio/settings.md) page.
- Art per biome: the **Biomes** list of the `ArtSet` asset (one `BiomeArt` entry per biome).
- Code: the `Biome` enum in `Assets/PixelMetroidvania/Runtime/Data/WorldData.cs`.

## The six biomes

| Biome | Tile sheet | Backgrounds | Light colour (RGB) | Music |
|---|---|---|---|---|
| `Keep` | `Assets/PixelMetroidvania/Art/Tiles/world_tiles.png` | `bg_sky`, `bg_far`, `bg_near` | 0.52, 0.60, 0.86 (cool blue) | `Assets/PixelMetroidvania/Audio/Music/keep.ogg` |
| `Cave` | `Assets/PixelMetroidvania/Art/Tiles/world_tiles_cave.png` | `bg_sky_cave`, `bg_far_cave`, `bg_near_cave` | 0.50, 0.68, 0.70 (cold teal) | `Assets/PixelMetroidvania/Audio/Music/cave.ogg` |
| `Ruins` | `Assets/PixelMetroidvania/Art/Tiles/world_tiles_ruins.png` | `bg_sky_ruins`, `bg_far_ruins`, `bg_near_ruins` | 0.66, 0.74, 0.60 (warm green) | `Assets/PixelMetroidvania/Audio/Music/ruins.ogg` |
| `Forest` | `Assets/PixelMetroidvania/Art/Tiles/world_tiles_forest.png` | Six layers: `bg_forest_sky`, `bg_forest_clouds`, `bg_forest_hills`, `bg_forest_far`, `bg_forest_mid`, `bg_forest_near` | 0.96, 0.97, 0.90 (daylight, strength 1.5) | `Assets/PixelMetroidvania/Audio/Music/forest.ogg` |
| `Bamboo` | `Assets/PixelMetroidvania/Art/Tiles/world_tiles_bamboo.png` | Five layers: `bg_sky_bamboo`, `bg_far_bamboo`, `bg_mid_bamboo`, `bg_near_bamboo`, and `bg_front_bamboo` in front of the hero | 0.86, 0.92, 0.90 (misty day, strength 1.45) | `Assets/PixelMetroidvania/Audio/Music/temple.ogg` |
| `Temple` | `Assets/PixelMetroidvania/Art/Tiles/world_tiles_temple.png` | Five layers: `bg_sky_temple`, `bg_far_temple`, `bg_mid_temple`, `bg_near_temple`, and `bg_front_temple` in front of the hero | 0.92, 0.76, 0.72 (dusk, strength 1.2) | `Assets/PixelMetroidvania/Audio/Music/temple.ogg` |

The backgrounds are in `Assets/PixelMetroidvania/Art/Backgrounds`. The light colour is the dim global light of the room; torches, the hero's light and the glow of pickups and gates add to it.

Bamboo and Temple are the built biomes: one set of stone bases, walkways, roofs, posts and structures, in a misty day and a dusk palette. Bamboo has falling leaves, Temple fireflies. See [Built paths and structures](built-paths.md).

The Forest is the outdoor biome: daylight, drifting clouds and falling leaves. Use it with **Open air** in the side panel, which takes the back wall and the ceiling away. Its trees stand only where there is no back wall.

## What a biome changes

| Changes with the biome | Same in every biome |
|---|---|
| Rock tiles and their edge and corner pieces, ledges | Gates (crystal wall, wind seal, thorn seal, cracked floor) |
| Spikes (brambles in the Forest) and back wall tiles | Save stones, relics, heart vessels, torches |
| Background layers and weather | Enemies and bosses |
| Light colour | Room layout, doorways and collision |
| Room music | |

Music rules: a room with an unbeaten boss plays the boss music once the hero comes within one and a half screens of the boss; otherwise a room with a save stone plays the save-room music (`saveroom.ogg`). Every other room plays the music of its biome.

When a biome entry of the Art Set has no tiles, its rooms use the Keep tiles, backgrounds and music.

## Biomes of your own

Make more biomes on the Studio's [Biomes](../studio/biomes.md) page: start from a kit biome and change the sky, the tiles, the light or the music. A room picks one in the same **Biome** field as the kit's four.

## The sample world

The sample world `Assets/PixelMetroidvania/Data/SampleWorld.asset` uses all six biomes: 11 Keep rooms, 6 Cave rooms, 13 Ruins rooms, 2 Forest rooms, 1 Bamboo room and 1 Temple room.

## New-room biome

**Biome of new rooms** on the Settings page sets the biome of every room added on the Map page, from a template or blank. The choice is kept per world on this computer. A room's own biome changes only through its **Biome** field.

## Workflow

1. Open the **Settings** page and set **Biome of new rooms** (for example Cave).
2. On the **Map** page, add rooms with **Add Room**. Each new room gets that biome.
3. To change one room, select it and set **Biome** in the side panel.
4. Open the **Room** page with **Game tiles** turned on to see the biome's tiles in the room.
5. Press **▶ Play Test Room** to see the backgrounds and light and hear the music.

## Figure

![Rooms in all six biomes](../../assets/world-biomes.png)
Rooms of the sample world in Keep, Cave, Ruins, Forest, Bamboo and Temple.

## Check your result

- The Room page **Game tiles** preview shows the biome's rock and back wall tiles.
- In a play test, the backgrounds, light and music match the biome.

## Related pages

- [Biomes page](../studio/biomes.md)
- [Settings](../studio/settings.md)
- [Room](../studio/room.md)
- [Replacing the art](../extending/art.md)
- [Sounds and music](../extending/sounds.md)
- [Rooms and doorways](rooms-and-doorways.md)
- [Built paths and structures](built-paths.md)
