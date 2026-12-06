# Changelog

This page lists what each version of Pixel Metroidvania Maker contains, newest first. Version 1.0.0 is the first release; the core set update follows it.

## What you need

- Unity `6000.0.47f1` (Unity 6.0), Universal RP 17.0.4 with the 2D renderer, and the Input System package 1.14.0. See [Requirements](../introduction/requirements.md).

## Where it is

Everything ships in the folder `Assets/PixelMetroidvania`, with the subfolders Art, Audio, Data, Docs, Editor, Runtime, Scenes, Settings and Shaders.

## Core set

The core set adds skills, mana, upgrades, secrets, shortcuts and an ending, and the Studio places and checks all of them.

### Game

| Part | Contents |
| --- | --- |
| Up slash | Up + Attack swings over the head, on the ground and in the air. |
| Mana | A row of mana pips under the hearts. Sword hits fill it (the third hit of the combo fills more), and so do mana orbs. 6 pips at the start. |
| Heal | Hold the heal key on the ground: after 0.8 seconds, 3 mana becomes 1 heart. A hit, leaving the ground or another action stops it. |
| Spirit Bolt | A fifth ability from the Bolt relic: a level shot for 2 mana that deals 2 damage. |
| Rune seal | A new gate that only the Spirit Bolt breaks, in side doorways only. |
| Enemy drops | Mana orbs and a chance of a health orb per enemy kind; bosses always drop 6 mana orbs and a health orb. |
| Upgrades | Sword shards (sword damage +1) and mana vessels (2 more mana pips). They count toward completion as upgrades, 2 points each. |
| Secret walls | A new tile, `x`: rock with faint cracks that breaks after 3 sword hits. The save keeps it broken. |
| Shortcut doors | A door on a doorway that opens only from one side: a sword swing beside it, an up slash under a ceiling door, or a down slam on a floor door. Once open, it stays open both ways. |
| Ending | The Ending Altar: Up or Confirm in front of it shows the ending screen with the world title, ending text, time, completion and credits, then returns to the title. The slot shows `CLEAR`. |
| Controls | Two new actions: SKILL (`V`, `U`, gamepad North button) and HEAL (`F`, `O`, gamepad left shoulder or left trigger, held). An older `settings.json` gets the two new actions with their default keys. |
| Saves | Save format version 3, with `mana`, `brokenWalls`, `cleared` and `clearSeconds`. Older files are upgraded when they are read. |

### Sample world

| Content | Count |
| --- | --- |
| Rooms | 29. New: Spirit Hollow above Lantern Rest, Rune Cache behind its rune seal, Ink Archive west of the Sunken Library, Dawn Altar east of Ember Summit |
| Doorways | 31, of which 8 are gates (1 Dash, 2 Air, 2 Claw, 1 Strike, 2 Rune) and 2 are shortcut doors |
| Relics | 5 (Dash, Air, Claw, Strike, Bolt) |
| Heart vessels | 4 |
| Sword shards, mana vessels | 2 each |
| Secret walls | 4 |
| Ending Altar | 1, in the Dawn Altar |

The route check reads `29/29 rooms, 5 abilities: Dash > DoubleJump > WallJump > Slam > Bolt`.

### Studio

| Part | Contents |
| --- | --- |
| Room | New brushes: **Secret wall** (Terrain), **Sword shard**, **Mana vessel** and **Ending altar** (Objects), **Bolt relic** (Relics). |
| Map | The **Link / Gate** cycle adds the Rune gate in side doorways and two shortcut door steps; the Strike gate is offered only in floor and ceiling doorways. |
| Enemies | A **Drops** row under each enemy card. |
| Check | Upgrades in the completion table, and the table **Secrets, shortcuts and the ending**. New problems for rune seals and cracked floors in the wrong doorways, a doorway with both a gate and a shortcut door, and a world with no Ending Altar. |
| Play Test | **Spirit bolt** in the abilities list. |
| Settings | **Ending text**, **Credits** and the **Skills and upgrades** fold-out. |

A world made before the core set has no Ending Altar, so its Check page shows the warning `There is no Ending Altar, so the game has no ending.` Place an **Ending altar** to clear it.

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
- [Skills, mana and upgrades](../world/skills-and-upgrades.md)
- [Secrets, shortcuts and the ending](../world/secrets-and-ending.md)
- [Studio overview](../studio/index.md)
- [Menus and assets](menus.md)
