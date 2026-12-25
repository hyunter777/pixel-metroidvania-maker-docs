# Replacing the art

All sprites the game shows come from files under `Assets/PixelMetroidvania/Art`, collected into one asset, `ArtSet`. This page lists the folders and file names the importer looks for and shows how to swap in your own art.

## What you need

- Your replacement images as `.png` files at the kit's pixel size: the camera shows a 640x360 screen at 16 pixels per tile, so art at another scale looks blurry or uneven.
- The Studio (**Tools > Pixel Metroidvania Maker > Studio**) or the Tools menu, for **Rebuild Art Set**.

## Where it is

- Art folder: `Assets/PixelMetroidvania/Art`.
- Art set asset: `Assets/PixelMetroidvania/Data/ArtSet.asset`, on the **Art** field of `Pixel Metroidvania Game`. The game reads every sprite and sound from this asset.
- Command: **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set**, or the **Rebuild Art Set** button on the Studio's Settings page.
- Code: `Editor/KitArt.cs` (the importer) and `Runtime/Data/ArtSet.cs`.

**Rebuild Art Set** does the following:

- Imports every `.png` under `Art` with fixed settings: 16 pixels per unit, point filter, no compression, no mipmaps, clamp wrap (repeat for backgrounds).
- Sets each sprite's pivot: the hero and the enemies with motion folders at the feet, from their frames `.json`; backgrounds, effects and UI at the centre; everything else at the bottom of its opaque pixels.
- Slices the three tile sheets into 16-pixel tiles named `tile_<column>_<row>`.
- Fills the slots of `ArtSet.asset` (and creates it when it is missing), fills the sound slots from `Assets/PixelMetroidvania/Audio`, and creates the four materials `SpriteLit`, `SpriteUnlit`, `SpriteGlow` and `SpriteFlash` in `Data`.

Treat the filled slots of `ArtSet.asset` as generated: change the files, then run the command again.

## File names

Two rules: keep the file names, and keep the pixel size. A missing file leaves its slot empty. Numbered frames start at 0, can be written as `_00` or `_0`, and the sequence stops at the first missing number.

| Folder | Names | Notes |
| --- | --- | --- |
| `Art/Hero/run`, `jump`, `dash`, `attack`, `combo` | `run_00.png`, `jump_00.png`, `dash_00.png`, `attack_00.png`, `combo_00.png`, ... | The hero's main actions. A `combo` folder of 20 or more frames gives each move its own frames: 0-4 the second hit (the cut lands on frame 3), 5-11 the finisher (it lands on frame 8), 12-15 the up slash, 16-17 the thrust for the Spirit Bolt and the plunge. A folder of 19 frames or fewer shares frames between the moves. |
| `Art/Hero/idle`, `hurt`, `land` | `idle_00.png`, `hurt_00.png`, `land_00.png`, ... | Breathing loop, flinch, landing crouch. An empty folder makes the hero reuse frames of other actions. |
| `Art/Hero/guard` | `guard_00.png`, ... 12 frames | 0-2 raise the sword, 3-8 hold (looped), 9-11 a blocked blow. Empty: the ready pose of the swing, with a shield. |
| `Art/Hero/heal` | `heal_00.png`, ... 13 frames | 0-2 kneel, 3-10 hold (looped), 11-12 rise. Empty: the landing crouch. |
| `Art/Hero/wall_slide`, `wall_jump`, `down` | `wall_slide_00.png`, `wall_jump_00.png`, `down_00.png`, ... | Sliding down a wall (looped), kicking off it, and the fall when the last heart is lost (its last frame is held). Empty: falling, rising and flinch frames. |
| `Art/Hero/hero_frames.json` | one entry per folder above | Each entry holds `cell` (frame size), `anchor` (feet position in pixels from the top left) and `frames`. |
| `Art/Tiles` | `world_tiles.png`, `world_tiles_cave.png`, `world_tiles_ruins.png`, `world_tiles_forest.png`, `world_tiles_bamboo.png`, `world_tiles_temple.png` | Keep, Cave, Ruins, Forest, Bamboo and Temple tile sheets; layout below. |
| `Art/Tiles` (built pieces) | `world_masonry_<biome>` (256 x 256), `world_masonry_rim_<biome>` (128 x 48, laid out like the rock rim), `world_walkway_<biome>` (64 x 16: middle, left end, right end, alone), `world_roof_<biome>` (64 x 32: the roof row, then the eaves row), `world_posts_<biome>` (48 x 16: top, shaft, foot) | Built pieces of the Bamboo and Temple biomes. See [Built paths and structures](../world/built-paths.md). |
| `Art/Decor/<Biome>/Structures` | any `.png` | The pictures of the Structure brush, at 16 pixels per tile; each stands on its bottom middle. The **Piece Lights** list of `ArtSet.asset` gives a lantern or a lit window its glow. |
| `Art/Backgrounds` | `bg_sky`, `bg_far`, `bg_near`, plus `_cave` and `_ruins` versions; `bg_forest_sky`, `_clouds`, `_hills`, `_far`, `_mid`, `_near`; `bg_sky`, `bg_far`, `bg_mid`, `bg_near`, `bg_front` with `_bamboo` and `_temple` | They repeat sideways, so the left and right edges must match. |
| `Art/Enemies` | `crawler_N`, `flyer_N`, `brute_N`, `warden_N`, `spitter_N`, `knight_N`, `harrier_N`, `bolt_N` | Basic frames. The bolt (the projectile of the Spitter and the Harrier) uses only these. |
| `Art/Enemies/Brute` | `walk`, `windup`, `charge`, `hurt`, `death` folders and `brute_frames.json` | The charge starts on wind-up frame 7. |
| `Art/Enemies/Crawler` | `walk`, `hurt`, `death` folders and `crawler_frames.json` | |
| `Art/Enemies/Flyer` | `fly`, `dash`, `hurt`, `death` folders and `flyer_frames.json` | `dash` is a dive the default Flyer does not use. |
| `Art/Enemies/Spitter` | `idle`, `shoot`, `hurt`, `death` folders and `spitter_frames.json` | The bolt leaves on shoot frame 6. |
| `Art/Enemies/Knight` | `walk`, `block`, `attack`, `hurt`, `death` folders and `knight_frames.json` | The Shield Knight; the shield edge lands on attack frame 4. |
| `Art/Enemies/Warden` | `idle`, `walk`, `windup`, `slam`, `leap`, `land`, `stagger`, `death` folders and `warden_frames.json` | The slam hits on frame 0 (the first slam frame); the leap takes off on frame 4. |
| `Art/Enemies/BoneArcher` | `idle`, `draw`, `shoot`, `back`, `hurt`, `death` folders and `bonearcher_frames.json` | `back` plays while it steps away from the hero. |
| `Art/Enemies/LanternWisp` | `float`, `flare`, `lunge`, `hurt`, `death` folders and `lanternwisp_frames.json` | `flare` warns of the lunge. |
| `Art/Enemies/BogLeaper` | `lurk`, `coil`, `leap`, `land`, `hurt`, `death` folders and `bogleaper_frames.json` | The leap frames follow the arc of the jump. |
| `Art/Enemies/Harrier` | `fly`, `fold`, `dive`, `screech`, `stagger`, `fall`, `death` folders and `harrier_frames.json` | `fall` loops while a Harrier killed in the air drops; `death` plays on the floor. |
| `Art/Enemies/Samurai`, `SpearMonk`, `AxeRaider` | `idle`, `walk`, `run`, `hurt`, `death` and one folder per attack, with a frames `.json` | **Rebuild Art Set** puts them into the fighter's asset in `Data`. |
| `Art/Enemies/Captain` | One folder per action; `f_` for the second phase, `fire_` for its glow; `banner` | They go into `Data/CaptainBoss.asset`. |
| `Art/Props` | `savestone_0`, `savestone_1`, `relic_dash`, `relic_air`, `relic_claw`, `relic_strike`, `torch_N` | Save stone off and on, four relics, torch frames. |
| `Art/UI` | `heart_full`, `heart_empty` | HUD hearts. |
| `Art/Fx` | `spark_N`, `slash_N`, `dust_N`, `debris_N`, `ember`, `glow_warm`, `glow_cool` | Small effects and light glows. |
| `Art/Vfx` | `<category>_<name>.png` with a `.json` of the same name | The twelve effect sheets; see below. |

Frames inside an enemy motion folder are named like the hero's: `Art/Enemies/Brute/walk/walk_00.png`, and so on. An enemy with an empty motion folder falls back to its basic frames.

## People

The pictures of the sample people are in `Art/People/<name>`: an `idle` folder with the standing frames and a `portrait.png`. **Rebuild Art Set** imports them; which person uses which pictures is set on the [People](../studio/people.md) page.

## Tile sheet layout

Count tiles from the top-left tile of the sheet, 16 pixels each.

| Tiles (column, row) | Use |
| --- | --- |
| Columns 0-7 in rows 0 and 1 | Rock, 16 pieces. The index is the neighbour mask: north 1, east 2, south 4, west 8. |
| (0, 2) | Ledge (one-way platform). |
| (1, 2) | Spikes. |
| (2, 2) | Dash barrier (Dash gate). |
| (3, 2) | Seal bars (the bars a boss puts over the doors). |
| (4, 2) to (7, 2) | Back wall, four variants. |
| (0, 3) | Wind seal (Air gate). |
| (1, 3) | Thorn seal (Claw gate). |
| (2, 3) | Cracked floor (Strike gate). |

The Cave and Ruins sheets supply rock, ledge and back wall. Spikes, gates and seal bars always come from `world_tiles.png`.

## Effect sheets

The twelve effect slots of `ArtSet` read these files in `Art/Vfx`:

| Slot | File |
| --- | --- |
| Sword swings 1, 2, 3 | `melee_sword-slash`, `melee_thrust`, `melee_heavy-cleave` |
| Hit spark, critical hit | `impacts_hit-spark`, `impacts_crit-hit` |
| Spawn poof, boss death | `spawn_poof`, `spawn_shatter-death` |
| Ground slam, heavy landing | `impacts_ground-slam`, `impacts_heavy-landing` |
| Gate break | `ice_ice-shatter` |
| Pickup burst, save heal | `pickups_collect-burst`, `holy_heal` |

Each `.json` lists the frames with a `duration` in milliseconds; the importer times the frames from it. The frames are sliced from the sheet when it is first imported, so a replacement sheet keeps the same frame size and layout as the original.

## Workflow

1. Copy your image over the shipped file of the same name, for example `Assets/PixelMetroidvania/Art/Props/relic_dash.png`.
2. Open the Studio, pick the **Settings** page and press **Rebuild Art Set** (or use **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set**).
3. Unity pings `ArtSet.asset` in the Project window when the menu command finishes.
4. Press Play, or open the Room page in the Studio, to see the new art.

## Figure

![Art folder in the Project window](../../assets/extend-art.png)
The `Art` folder and its subfolders in the Project window.

## Check your result

1. Select `Assets/PixelMetroidvania/Data/ArtSet.asset` and find the slot you replaced (for example **Dash Relic** under Props and effects). It shows your sprite.
2. The Console shows no "Missing effect sheet" warning.
3. In the game, the new art sits on the floor at the right scale.

## Related pages

- [Sounds and music](sounds.md)
- [Biomes](../world/biomes.md)
- [Settings page](../studio/settings.md)
- [Troubleshooting](../reference/troubleshooting.md)
