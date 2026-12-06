# Changelog

This page lists what each version of Pixel Metroidvania Maker contains. Version 1.0.0 is the first release.

## What you need

- Unity `6000.0.47f1` (Unity 6.0), Universal RP 17.0.4 with the 2D renderer, and the Input System package 1.14.0. See [Requirements](../introduction/requirements.md).

## Where it is

Everything ships in the folder `Assets/PixelMetroidvania`, with the subfolders Art, Audio, Data, Docs, Editor, Runtime, Scenes, Settings and Shaders.

## 1.0.0

### Game

| Part | Contents |
| --- | --- |
| Hero | Run, variable-height jump, three-hit sword combo, dash; numbers in `FeelSettings.asset`. |
| Abilities | Four abilities, each from a relic: Dash (Dash relic), Double Jump (Air relic), Wall Jump (Claw relic), Down Slam (Strike relic). |
| Gates | Dash barrier, wind seal, thorn seal and cracked floor, one per ability; cracked floors sit in floor and ceiling doorways. |
| Enemies | Five kinds: Crawler, Flyer, Brute, Spitter, Shield Knight. |
| Bosses | Two bosses with two phases each: the Gate Warden and the Cinder Harrier. Their numbers live in `WardenBoss.asset` and `HarrierBoss.asset`. |
| Pickups | Save stones (save, refill hearts, respawn point) and heart vessels (one more heart each). |
| Biomes | Keep, Cave and Ruins, each with its own tiles, backgrounds, light colour and music. |
| Map and completion | A map screen of visited rooms, and a completion percentage weighted by rooms, relics, hearts and bosses. |
| Menus | Title menu (CONTINUE, NEW GAME, LOAD, SETTINGS, QUIT), pause menu (RESUME, MAP, SETTINGS, QUIT TO TITLE), settings for volume, screen size, screen shake, hit stop and key rebinding. |
| Saves | Three slots of plain JSON, save format version 2, a backup copy per slot, upgrade of older files. |
| Screen | A 640x360 pixel-perfect screen at 16 pixels per tile, keyboard and gamepad input. |

### Sample world "Sunken Keep"

| Content | Count |
| --- | --- |
| Rooms | 25 (Keep 9, Cave 6, Ruins 10) |
| Doorways | 25, of which 6 are gates (1 Dash, 2 Air, 2 Claw, 1 Strike) |
| Save stones | 6 |
| Relics | 4 (Dash, Air, Claw, Strike) |
| Heart vessels | 3 |
| Bosses | 2 (Gate Warden, Cinder Harrier) |
| Enemies | 30 (12 Flyers, 8 Crawlers, 5 Shield Knights, 4 Spitters, 1 Brute) |
| Torches | 63 |

The game starts in the Ruined Gate.

### Studio

| Part | Contents |
| --- | --- |
| Window | **Tools > Pixel Metroidvania Maker > Studio**: top bar, six pages (Map, Room, Enemies, Check, Play Test, Settings), side panel with room properties and problems, status line, Keys card. |
| Map | Select / Move, Add Room and Link / Gate tools; rooms up to 4x3 screens; group moves. |
| Room templates | Six templates: Empty Room, Corridor, Shaft, Save Room, Relic Room, Boss Room; **Save as Template** for your own. |
| Room | Tile and object palette in five groups (Terrain, Objects, Enemies, Bosses, Relics), box fill, game-tile preview, object picking and moving. |
| Enemies | A card per enemy and boss, **Show** to find them, **▶ Fight** and the **Numbers** fold-out for bosses. |
| Check | Completion table, route line and the problems list with click-to-find. |
| Play Test | Abilities, hearts and spawn point for **▶ Play Test Room**; **▶ Play from Start** for a new game; scratch save slot 9. |
| Settings | World title, start room, biome of new rooms, **Rebuild Art Set**, **Show World File**, **Open Game Scene**, **Open Save Folder**. |

### Assets

| Part | Contents |
| --- | --- |
| Art | Hero with eight actions, motion frames for five enemies and the Gate Warden, three tile sheets, three background sets, props, HUD hearts, small effects and twelve effect sheets. |
| Audio | 34 sound effect slots and 7 music tracks (title, keep, cave, ruins, saveroom, boss, harrier). |
| Importer | **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set** imports the art with fixed pixel settings and fills `ArtSet.asset`. |
| Docs | `Assets/PixelMetroidvania/Docs/README.md`: a quick start and the link to this manual. |

## Workflow

1. Before you update the kit, back up your own world assets and any files you replaced under `Art` and `Audio`.
2. Import the new version over `Assets/PixelMetroidvania`.
3. Run **Rebuild Art Set**, open the sample scene and press Play.

## Figure

![Title screen](../../assets/ref-changelog.png)
The title screen of version 1.0.0.

## Check your result

Open `Assets/PixelMetroidvania/Scenes/SampleGame.unity`, press Play and choose NEW GAME: the game starts in the Ruined Gate of the Sunken Keep.

## Related pages

- [Feature overview](../introduction/features.md)
- [Sample game](../getting-started/sample-game.md)
- [Studio overview](../studio/index.md)
- [Menus and assets](menus.md)
