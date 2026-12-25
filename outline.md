# Pixel Metroidvania Maker — documentation outline

English is the only published language for the first release. Pages live under `docs/en/`; more locale folders can be added without changing the chapter model.

## Page contract

Every guide states its purpose in one or two sentences, what you need first, where it is in the editor (`Tools > Pixel Metroidvania Maker > Studio` and the Studio page) or which asset or code file it touches, a field or button table checked against the package, a short numbered workflow, a "Check your result" step, related pages and one figure from `screenshots-needed.md`. Sentences are direct and in the present tense. No hedging words (the build rejects them), no names of other games, and no words about how the art was made.

## 1. Introduction

| Page | Sections and coverage | Figure |
|---|---|---|
| `index.md` — Welcome | What the kit is (a complete side-view action-exploration game plus the Studio world editor); the loop: build rooms, link them, gate them, test, play; where to start | `studio-and-game` |
| `introduction/features.md` — Feature overview | Hero moves and four abilities; five enemies and two bosses; save stones, hearts, relics; map and completion; three save slots; Studio pages; room templates; problem check and route check; biomes; settings menu | `feature-tour` |
| `introduction/requirements.md` — Requirements | Unity `6000.0.47f1`, URP 2D renderer, Input System, 640x360 pixel-perfect screen at 16 pixels per tile | `project-window` |

## 2. Getting started

| Page | Sections and coverage | Figure |
|---|---|---|
| `getting-started/installation.md` — Installation | Import `Assets/PixelMetroidvania`; input handling; render pipeline asset `Settings/UniversalRP.asset`; open `Scenes/SampleGame.unity`; first Play | `project-window` |
| `getting-started/sample-game.md` — Sample game | 25 rooms, three biomes, six save stones, four relics, three heart vessels, two bosses; ability order; how long a run takes | `sample-map` |
| `getting-started/controls.md` — Controls | Keyboard and gamepad table; jump height, dash, attack combo, save, pickups, pause and map | `game-run` |
| `getting-started/first-world.md` — First world in ten minutes | New World; Add Room with templates (Corridor, Boss Room); paint a ledge; place a save stone, relic, enemy; Link / Gate to a Dash gate; Check page; Play from Start | `first-world` |

## 3. Studio

| Page | Sections and coverage | Figure |
|---|---|---|
| `studio/index.md` — Studio overview | Window layout: top bar, left menu (six pages), centre, side panel (properties and problems), status line; New World; Undo/Redo; Keys card; narrow window | `studio-overview` |
| `studio/map.md` — Map | Zoom and scroll; Select / Move, Add Room, Link / Gate tools; picking several rooms; moving a group (doorways inside move along); deleting; room marks; doorway colours; side panel room fields | `studio-map` |
| `studio/templates.md` — Room templates | The six templates; the list and the fit outline; placing; Save as Template; `RoomTemplate` asset fields; what is ignored (id, cell, biome) | `studio-templates` |
| `studio/room.md` — Room | Canvas zoom and scroll; Game tiles / Colours preview; tools Paint / Erase / Box; palette groups; picking and moving objects; object properties; save ids | `studio-room` |
| `studio/enemies.md` — Enemies | Enemy cards with health and behaviour; Show cycling; boss cards with ▶ Fight and Numbers | `studio-enemies` |
| `studio/own-enemies.md` — Making your own enemies | Copying a kit fighter; name, tint, drops, frames, numbers and attacks; when a script is needed | `studio-own-enemy` |
| `studio/people.md` — People | People, lines with conditions, goods, requests and rewards | `studio-people` |
| `world/people-and-requests.md` — People and requests | Talk, signs, the stages of a request, building a story, the Lantern Village | `world-people` |
| `studio/biomes.md` — Biomes | Kit biomes and biomes of your own; New, Make a copy, Delete; backdrop, walls, props, light, music; outdoor room steps | `studio-biomes` |
| `studio/check.md` — Check | Completion table; route line; problems list and click-to-find with the yellow blink | `studio-check` |
| `studio/play-test.md` — Play Test | Abilities, hearts, where the hero appears; ▶ Play Test Room and ▶ Play from Start; scratch save slot | `studio-playtest` |
| `studio/settings.md` — Settings | Title, start room, new-room biome, Rebuild Art Set, Show World File, Open Game Scene, Open Save Folder | `studio-settings` |
| `studio/keys.md` — Keys and mouse | Full key table per page; mouse moves; when keys are ignored | `studio-keys` |

## 4. World design

| Page | Sections and coverage | Figure |
|---|---|---|
| `world/rooms-and-doorways.md` — Rooms and doorways | Screens and cells (40x23 tiles per screen); room sizes up to 4x3; doorway positions and how they are cut; tile kinds; jump reach numbers for layout | `world-doorways` |
| `world/abilities-and-gates.md` — Abilities and gates | Dash, double jump, wall jump, down slam; relic names (Dash, Air, Claw, Strike); gate kinds and which doorway directions; route check | `world-gates` |
| `world/pickups.md` — Save stones, hearts and relics | Save stone behaviour (save, heal, respawn); heart vessels; relics; save ids; completion weights | `world-pickups` |
| `world/enemies-and-bosses.md` — Enemies and bosses | Crawler, Flyer, Brute, Spitter, Shield Knight; Gate Warden and Cinder Harrier phases; room sealing; placement tips | `world-enemies` |
| `world/biomes.md` — Biomes | Keep, Cave, Ruins: tiles, backgrounds, light, music; new-room biome | `world-biomes` |

## 5. The game

| Page | Sections and coverage | Figure |
|---|---|---|
| `game/menus-and-saves.md` — Menus, saves and settings | Title menu; three slots and their summary; pause menu; map screen; settings (sound, screen, controls rebinding, screen shake, hit stop); save files and backups | `game-menus` |

## 6. Extending

| Page | Sections and coverage | Figure |
|---|---|---|
| `extending/feel.md` — Hero feel | `FeelSettings` groups and units; jump as height and time | `extend-feel` |
| `extending/boss-numbers.md` — Boss numbers | `WardenBoss.asset`, `HarrierBoss.asset`; groups; editing from the Enemies page | `extend-boss` |
| `extending/art.md` — Replacing the art | Art folders and file names; Rebuild Art Set; `ArtSet` asset | `extend-art` |
| `extending/sounds.md` — Sounds and music | The Sounds page, music per biome | `studio-sounds` |
| `extending/new-ability.md` — Adding an ability | Code steps for a new ability, relic and gate | `extend-ability` |
| `extending/new-enemy.md` — Adding an enemy | Code steps for a new enemy kind and its Studio brush | `extend-enemy` |
| `extending/own-objects.md` — Your own objects and events | Game events; the MakerObject attribute and CustomObject; the example folder | `extend-objects` |
| `extending/save-data.md` — Save data | Save file format, version, ids, backups | `extend-save` |

## 7. Reference

| Page | Sections and coverage | Figure |
|---|---|---|
| `reference/menus.md` — Menus and assets | Unity menu items; Create menu assets; data assets and the game object fields | `ref-menus` |
| `reference/problems.md` — Problems list | Every error and warning with its meaning and fix | `ref-problems` |
| `reference/tiles-and-objects.md` — Tiles and objects | Tile characters; every object kind with its brush name and save id | `ref-objects` |
| `reference/faq.md` — FAQ | Common questions | `ref-faq` |
| `reference/troubleshooting.md` — Troubleshooting | Pink sprites, no input, play test opens the wrong scene, missing art after import | `ref-troubleshooting` |
| `reference/changelog.md` — Changelog | Version 1.0.0 contents | `ref-changelog` |
