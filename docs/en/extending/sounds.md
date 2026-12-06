# Sounds and music

Sound effects and music are files under `Assets/PixelMetroidvania/Audio`, collected into the same `ArtSet` asset as the sprites. This page lists the names the game looks for and which music plays where.

## What you need

- Your sounds as `.ogg` files.
- The Studio (**Tools > Pixel Metroidvania Maker > Studio**) or the Tools menu, for **Rebuild Art Set**.

## Where it is

- Audio folder: `Assets/PixelMetroidvania/Audio`, with the subfolders `Sfx` and `Music`.
- The sound slots live on `Assets/PixelMetroidvania/Data/ArtSet.asset`, under **Sound**.
- Command: **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set** (or the button on the Studio's Settings page) fills the sound slots together with the art.
- Code: `AssignAudio` in `Editor/KitArt.cs`.

Keep the file names and the `.ogg` extension. A missing file leaves its slot empty and the game skips that sound. Extra files are ignored.

## Sound effects

All files sit in `Audio/Sfx`.

| Group | Names |
| --- | --- |
| Hero movement | `jump`, `land`, `land_b`, `land_heavy`, `dash`, `step_stone_a`, `step_stone_b` |
| Sword | `swing1`, `swing2`, `swing3`, `hit_flesh`, `hit_metal`, `hit_stone`, `shield_block` |
| Damage | `hurt`, `enemy_die`, `projectile_hit`, `bolt_spit` |
| Pickups and world | `save`, `pickup`, `ability_jingle`, `gate_break`, `door_stone`, `torch_loop` |
| Gate Warden | `boss_slam`, `boss_shock`, `boss_roar`, `boss_die` |
| Cinder Harrier | `harrier_screech`, `harrier_dive`, `harrier_flap` |
| Menus | `ui_move`, `ui_confirm`, `ui_back` |

`hit_metal` plays when the sword sends a bolt back.

## Music

All files sit in `Audio/Music`.

| Name | Where it plays |
| --- | --- |
| `title` | The title screen. |
| `keep` | Rooms of the Keep biome. |
| `cave` | Rooms of the Cave biome. |
| `ruins` | Rooms of the Ruins biome. |
| `saveroom` | Any room with a save stone, in place of the biome music. |
| `boss` | The Gate Warden's fight. |
| `harrier` | The Cinder Harrier's fight. Without this file the Harrier fight uses `boss`. |

Which music plays when you enter a room:

1. A room with an unbeaten boss plays the boss music.
2. Otherwise, a room with a save stone plays `saveroom`.
3. Otherwise, the room plays the music of its biome. A biome without music uses `keep`.

When a boss falls, the room switches back to the music of its biome.

## Volume

Volumes are player settings: **MASTER**, **MUSIC** and **SFX** in the game's settings menu. They are stored in `settings.json` next to the save slots.

## Workflow

1. Copy your file over the shipped one of the same name, for example `Assets/PixelMetroidvania/Audio/Music/cave.ogg`.
2. Open the Studio, pick the **Settings** page and press **Rebuild Art Set**.
3. Press Play and walk into a room of that biome.

## Figure

![Audio folder in the Project window](../../assets/extend-sounds.png)
The `Audio` folder with its `Sfx` and `Music` subfolders.

## Check your result

1. Select `Assets/PixelMetroidvania/Data/ArtSet.asset`. Under **Sound**, the slot (for example **Music Cave**) shows your clip.
2. In the game, the new sound plays at the moment the old one did.

## Related pages

- [Replacing the art](art.md)
- [Biomes](../world/biomes.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
