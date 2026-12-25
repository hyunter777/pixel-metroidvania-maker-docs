# Sounds and music

The Studio's **Sounds** page lists every sound effect and music track of the game. Listen to each one, put in a clip of your own, and go back to the kit's clip with one button.

## What you need

- Your sounds as audio clips in the project. Drag `.wav`, `.ogg` or `.mp3` files into a folder of your own, such as `Assets/Sounds`.
- The Studio (**Tools > Pixel Metroidvania Maker > Studio**).

## Where it is

- The **Sounds** item in the Studio's left menu, under CONTENT, or key `0`.
- The kit's files: `Assets/PixelMetroidvania/Audio`, with the subfolders `Sfx` and `Music`.
- The slots: `Assets/PixelMetroidvania/Data/ArtSet.asset`. Every world in the project shares them.
- Code: the table in `Editor/KitSounds.cs`.

## A sound row

| Part | What it does |
| --- | --- |
| **▶** | Plays the clip without Play mode. Press **■** to stop. |
| Clip field | The clip in use. Drop your own clip here, or pick one with the round button. Hover the name to read when the sound plays. |
| Length | The length of the clip, or `empty`. |
| **↺** | Back to the kit's own clip. Active when the row holds a choice of yours. |

Your choices stay when you press **Rebuild Art Set**. `Ctrl+Z` undoes a change.

Choose **None** to leave a sound out. A few sounds then use a similar one: without a parry sound, a parry plays the hit on metal.

## Music

| Row | Kit file | Where it plays |
| --- | --- | --- |
| Title screen | `title` | The title screen. |
| Keep | `keep` | Rooms of the Keep biome. |
| Cave | `cave` | Rooms of the Cave biome. |
| Ruins | `ruins` | Rooms of the Ruins biome. |
| Forest | `forest` | Rooms of the Forest biome. |
| Bamboo and Temple | `temple` | Rooms of the Bamboo and Temple biomes. |
| Save room | `saveroom` | Any room with a save stone, in place of the biome music. |
| Boss fight | `boss` | The boss fights. |
| Cinder Harrier fight | `harrier` | The Cinder Harrier's fight. An empty row uses the boss fight music. |
| Ending | `ending` | The ending screen. |

Which music plays in a room:

1. Near an unbeaten boss, the boss music plays.
2. Otherwise, a room with music of its own plays that: the **Music** field in the side panel of the [Map](../studio/map.md) and Room pages.
3. Otherwise, a room with a save stone plays the save room music.
4. Otherwise, the room plays the music of its biome. A biome without music uses the Keep's.

When a boss falls, the room switches back to the music of its biome. A biome of your own has its music and footsteps on the [Biomes](../studio/biomes.md) page.

## Sound effects

| Group | Sounds |
| --- | --- |
| Hero | Jump, landings, dash, footsteps on stone and on earth, hurt |
| Sword and guard | Three swings, hits on enemies, metal and stone, guard block, parry, enemy shield |
| Skills and gear | Heal, Spirit Bolt, no mana, knife, fire bomb |
| Pickups and world | Pickup, orb, coin, new ability, upgrade, chest, purchase, equip, save stone, doors, gates, secret wall, torch |
| Enemies and bosses | Enemy falls, enemy shots, boss roar, slam, shockwave, boss falls, the Cinder Harrier's three sounds |
| Menus | Move, confirm, back; a talk opens, turns a page and closes; a request is taken and finished |

The hero's steps sound like earth in the Cave and the Forest, and like stone in the Keep and the Ruins.

## Volume

Volumes are player settings: **MASTER**, **MUSIC** and **SFX** in the game's settings menu. They are stored in `settings.json` next to the save slots.

## Workflow

1. Drag your file into the project, for example `Assets/Sounds/my-cave.ogg`.
2. Open the Studio and pick the **Sounds** page.
3. Drop the clip on the **Cave** row under Music and press **▶** to hear it.
4. Press **▶ Play Test Room** with a Cave room picked.

Music repeats from its start when it ends, so use a track made to loop.

## Figure

![The Sounds page of the Studio](../../assets/studio-sounds.png)
The Sounds page with the music rows on top.

## Check your result

1. The row shows your clip, and its **↺** button is active.
2. In the game, the new sound plays at the moment the old one did.

## Related pages

- [Biomes page](../studio/biomes.md)
- [Replacing the art](art.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
