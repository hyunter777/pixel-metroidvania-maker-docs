# Changelog

This page lists what each version of Pixel Metroidvania Maker contains, newest first. Version 1.0.0 is the first release; the core set, the combat and gear set, the world set and the run set follow it, then 1.1.0 and 1.2.0, and 1.3.0 is the newest.

## What you need

- Unity `6000.0.47f1` (Unity 6.0), Universal RP 17.0.4 with the 2D renderer, and the Input System package 1.14.0. See [Requirements](../introduction/requirements.md).

## Where it is

Everything ships in the folder `Assets/PixelMetroidvania`, with the subfolders Art, Audio, Data, Docs, Editor, Runtime, Scenes, Settings and Shaders.

## 1.3.0

### Game

| Part | Contents |
| --- | --- |
| People | People stand in rooms and talk. Their lines change with what the hero has done: a first meeting, an ability, a beaten boss, a finished request, the ending. A person can also trade. |
| Signs | A sign to read, one page per line. |
| Requests | People ask the hero to bring something or to defeat enemies, and pay with gold, gear or a vessel. A mark over the giver, a paper scroll with a portrait, and a **REQUESTS** list in the pause menu. |
| Hero motions | New frames for the guard, a blocked blow, the heal, the wall slide, the wall jump and the last fall. The hero now guards with the sword. Speeds and timing are the same as before. |
| Music per room | A room can have music of its own. |
| Village pieces | Structures for a village in the Temple biome: house fronts, an inn curtain, a market stall, a well, a shrine, a handcart, benches, signs, lanterns and more, 29 pieces in all. Lanterns and lit windows give light. |
| Sounds | Five new sounds for talks and requests, and a village track. |
| Sample world | The Lantern Village, three screens wide, east of the Mountain Temple: five people, a merchant, a save stone and two requests. The Dusk Ronin stands at the Temple Steps. 41 rooms in all. |

### Studio

| Part | Contents |
| --- | --- |
| People page | A new page for people, their lines and goods, and the requests they give. Key `-`. |
| Your own enemies | **Duplicate as your own** on the Enemies page turns a kit fighter into an enemy of yours: name, tint, frames from your folders, numbers, attacks and drops, without code. |
| Room page | A **Story** group with Person, Sign and Request item. Your own enemies have brushes in the **Enemies** group. Placed structures show their whole picture. |
| Checks | The Check page finds requests that are impossible to finish, people without lines and enemies without frames. |
| Events | `PersonTalked`, `RequestAccepted` and `RequestDone` for your scripts. |

### Fixes

- A room template keeps its built tiles and its structures.
- A small structure placed on a bigger one always shows in front of it.
- Save stones on walkways stand on the floor.

### Updating from 1.2.0

- Worlds and saves made with 1.0.0 to 1.2.0 open unchanged. The completion percentage of a save in the sample world drops a little, because the world holds one more room.
- Make a copy of `SampleWorld.asset` first if you changed it: the import replaces it.
- A hero of your own without the new frames keeps the old poses, shield included.
- After the import, press **Rebuild Art Set** on the Studio's Settings page if you replaced sprites or sounds of the kit.

## 1.2.0

### Game

| Part | Contents |
| --- | --- |
| Three fighters | The Samurai, the Spear Monk and the Axe Raider: enemies with full movement that walk, run, attack, flinch and fall. Only their weapons hurt. Each attack shows a warning first and takes a guard or a parry. |
| Banner Captain | A third boss with 40 health: three cuts in a row, a dash across the room and an overhead that sends a wave. At half health it plants its banner and its blade burns. |
| Flinches | The Flyer, Brute, Spitter, Shield Knight, Bone Archer, Lantern Wisp and Bog Leaper now flinch when a hit lands. A flinch never hides the warning of an attack. |
| War banners | Two new structures for the Temple biome. |
| Sample world | Six new optional rooms west of the Mountain Temple and the Bamboo Grove, 40 in all: Grove's End, Temple Steps, Lantern Vigil, Banner Court, Banner Treasury and Raiders' Camp, with one more save stone, heart vessel and shortcut door and two more chests. A Samurai stands in the Bamboo Grove and a Spear Monk in the Mountain Temple. |

### Studio

| Part | Contents |
| --- | --- |
| Brushes | Samurai, Spear monk and Raider in the **Enemies** group, Boss 3 in the **Bosses** group. |
| Enemies page | A **Numbers** card for each fighter and for the Banner Captain. |

### Updating from 1.1.0

- Saves made in the sample world of 1.1.0 keep working. Their completion percentage drops, because the world now holds more rooms, hearts and bosses.
- After the import, press **Rebuild Art Set** on the Studio's Settings page if you replaced sprites or sounds of the kit.

## 1.1.0

### Game

| Part | Contents |
| --- | --- |
| New hero | A straw-hat swordsman with a tail of hair and a red scarf. New frames for every motion: idle, run, jump, landing, dash, hurt, the first hit, and a 20-frame combo sheet with its own second hit, finisher, up slash and thrust. |
| Slash effects | The slash effects follow the new swings; the finisher's cleave shows a moment later, when the blade comes down. |
| Jump | A higher and slower jump: 5.6 tiles high, 0.46 seconds to the top, a longer float at the top and a gentler fall. The jump reach on the Check page uses the same numbers. |
| Spikes | After spikes, the hero comes back on the last ground it stood on, attacks included, one tile clear of the spikes. |
| Built paths | Three new tiles: Masonry (`b`, solid stone base), Walkway (`_`, one-way wooden floor) and Roof (`r`, one-way tiled roof). Posts appear under walkways and roofs by themselves. |
| Structures | A new object kind that places a picture of the biome (hall, gate, bridge arch, lantern, bell) behind the floors or in front of the hero. |
| Front layer | A backdrop layer with **In front** passes in front of the hero and slides faster than the room. |
| New biomes | Bamboo (misty day) and Temple (dusk), with stone bases, walkways, roofs, posts, ten structures, props, five backdrop layers and their own music. |
| Sample world | The Bamboo Grove and the Mountain Temple above the Whispering Wood, reached by new ledges in its tree tops. The sample world has 34 rooms. |

### Studio

| Part | Contents |
| --- | --- |
| Newer Unity | The Studio no longer uses `Object.GetInstanceID()`, so it compiles on newer Unity 6 versions that mark that call as an error. |
| Built brushes | A **Built** group on the Room page: Masonry, Walkway, Roof and Structure, with the structure's piece and **In front** picked above the canvas. The room preview shows posts and structures. |
| Biomes page | A **Built pieces** card and an **In front** switch for each backdrop layer. |

## Run set: Run mode

The run set adds a second way to play every world: runs made fresh from rooms you mark, a few floors deep, with a boss at the bottom.

### Game

| Part | Contents |
| --- | --- |
| Runs | **RUN** on the title screen. Floors of template rooms laid side by side in the floor's biome; the way down in each floor's last room; a boss room at the bottom. |
| Fall | A fall ends the run. Gold and gear go; souls stay. |
| Souls and upgrades | Souls from enemies, elites, bosses and floors. Upgrades bought from RUN > UPGRADES: hearts, gold, mana, abilities, gear. |
| Seeds and records | The seed shows in play and on the end screen; SAME SEED plays it again. Runs, wins, deepest floor and fastest win are kept. |

### Studio

| Part | Contents |
| --- | --- |
| Run page | Templates with their doorways, floors, start abilities and hearts, souls, upgrades, a seed preview of each floor, and **▶ Play Test Run**. |
| Room page | **Run template** in the side panel. |
| Check page | Run messages: no templates, rooms that open on one side only, no boss room, too few templates, unknown upgrades. |
| Sample world | Sixteen run templates and three floors. |
| Window | A new look: the left menu in groups with counts, a status badge on the top bar, the problems panel at the bottom, a list and a detail on the Enemies and Gear pages, cards on every form page (two by two on the Check page of a wide window), and the side panel on the Map and Room pages only. |
| Light | A faint shaft of light falls through every opening in the back wall: cold moonlight in the keep, teal in the cave, warm sun in the ruins. |
| Jump reach | The Check page warns when a relic, an upgrade or the Ending Altar is out of jump reach of every floor the hero can get to. It also warns when one sits in a gap too low for the hero. The Corridor template's low ledges now reach within one running jump of the high ones. |
| Biomes page | The kit's four biomes and biomes of your own: a new biome takes only the pieces you change (backdrop layers, rock, back wall, ledges, props, light, music) from a kit biome. Up to six backdrop layers, each with its own distance, height, drift and tint, and weather: embers, rain, snow, leaves, fireflies or dust. Every biome choice lists them. Key `9`. See [Biomes](../studio/biomes.md). |
| Long and outdoor rooms | Rooms up to 16x6 screens, scrolled without a fade. **Open air** in the side panel makes an outdoor room. The map and the minimap fill in screen by screen. See [Rooms and doorways](../world/rooms-and-doorways.md). |
| Joined rooms | Between two rooms of the same biome the view slides through the doorway with no fade. **Join rooms** on the Settings page turns it off. |
| Forest | A fourth kit biome, outdoors in daylight: six backdrop layers with drifting clouds, falling leaves, brambles for spikes and trees that stand where there is no back wall. New biome fields **Light strength** and **Spikes**. |
| Sounds page | Every sound and track in one list: listen, put in your own clip, go back to the kit's. Your choices stay after **Rebuild Art Set**. The Forest has its own music, and steps in the Cave and the Forest sound like earth. See [Sounds and music](../extending/sounds.md). |
| Outdoor sample rooms | The Whispering Wood (6x2 screens) west of the Ruined Gate, and the Hollow Oak at its far end. The sample world has 32 rooms. |
| Backdrops | The Keep, Cave and Ruins layers repeat without a visible seam; the Keep and Ruins layers have a finished top for wide openings. |
| Your own objects | A class with a `MakerObject` attribute becomes a Room page brush; the world saves it and the game spawns it. Game events (`GameEvents`) for rooms, saves, pickups, kills, bosses, hits, gold and the ending. Three examples in `Assets/PixelMetroidvania/Examples/Extensions`. See [Your own objects and events](../extending/own-objects.md). |
| Objects | A picked relic has a **Relic** choice in the side panel. A new gear list starts with a sword icon. |

## World set: new enemies, devices and backgrounds

The world set adds three enemies, six world devices with fast travel between save stones, and new art for every area.

### Game

| Part | Contents |
| --- | --- |
| Enemies | Bone Archer (arrows in an arc, backs away), Lantern Wisp (floats through walls, scatters when hit), Bog Leaper (springs at the hero, then sits stunned). |
| Keys and locked doors | Red, blue and gold keys; a key opens every door of its colour. |
| Levers and iron doors | A strike on a lever lifts its iron door, in the same room or another. |
| Platforms | Moving platforms that carry the hero; crumbling platforms that fall and come back. |
| Fast travel | Every save stone used is a travel point; Up at a stone after saving opens the travel map. |
| Backgrounds | New wall and rock texture, parallax layers and large props for the Keep, Cave and Ruins; deep window reveals; ledges with ends and brackets. |
| Save | Version 5: held keys and travel stones. Older saves load with none. |

### Studio

| Part | Contents |
| --- | --- |
| Room page | Brushes Archer, Wisp and Leaper; a new **Devices** group with fields for colour, the lever's door and the platform run. |
| Check page | Doors without a key, iron doors no lever names, levers that name nothing, platforms that leave the room or run through rock, short doors, crumbling platforms without room below. |
| Sample world | 30 rooms, with the new Lock Vault above Quiet Stone. |

## Combat and gear set

The combat and gear set adds guard and parry, weapons, sub-weapons, charms, gold, chests, a merchant and elite enemies, and the Studio gets a Gear page to edit and check them.

### Game

| Part | Contents |
| --- | --- |
| Guard and parry | Hold Guard to raise the shield: a touch or a bolt from the front does no damage. Pressed just before a hit lands it is a parry: the enemy is stunned, its next hit taken is a critical hit, a bolt flies back and the hero gains 2 mana. |
| Weapons | The weapon sets the combo: damage, hits (2 to 4), swing speed, reach, lunge, push and the finisher. A finisher can break a Shield Knight's guard. |
| Sub-weapons | Throwing knives (a fast straight knife) and the fire bomb (an arc and a blast that hits every enemy near it, opens chests and shakes secret walls), each with a cooldown shown on the HUD slot. |
| Charms | Two charm slots: extra hearts, mana per hit, run speed, parry window, coin magnet. |
| Gold | Enemies drop coins that fly to the hero; the purse sits under the mana row. A fall keeps the gold by default. |
| Chests | Open on any strike and give their gear, or gold when they hold none. An opened chest stays open. |
| Merchant | Up in front of the merchant opens the shop. Owned items show OWNED; a sub-weapon or charm bought into an empty slot is put on at once. |
| Pause > GEAR | Weapon, sub-weapon and two charm slots, with the description and numbers of the piece picked. |
| Elites | Any placed enemy can be an elite: an ember-gold rim and a diamond overhead, more health and damage, a quicker pace, three times the gold and a sure health orb. |
| Controls | Two new actions: GUARD (`Q`, `G`, gamepad left trigger, held) and SUB-WEAPON (`E`, `B`, gamepad right trigger). Heal moves to the left shoulder alone and dash to the East button or right shoulder. An older `settings.json` gets the new actions with their default keys. |
| Sounds | Shield block, parry, coin, buy, equip, chest, knife, bomb fuse and bomb blast. |
| Saves | Save format version 4, with `gold`, `ownedGear`, `equippedWeapon`, `equippedSub`, `equippedCharms` and `openedChests`. Older files are upgraded when they are read. |

### Sample world

| Content | Count |
| --- | --- |
| Gear | 11 pieces: 4 weapons, 2 sub-weapons, 5 charms |
| Chests | 6: 4 with gear (Mossy Hall, Far Bank, Drowned Stair, Root Tunnel behind a cracked face) and 2 with gold |
| Merchant | 1 in Lantern Rest, selling 6 pieces for 440 gold in all |
| Elites | 2: a Shield Knight in Thorn Climb and a Spitter in Moss Loft |

### Studio

| Part | Contents |
| --- | --- |
| Gear page | A seventh page (key `7`): the gear list, the starting weapon, every piece with where it is found, an editor for its numbers, new, duplicate and remove, and each merchant's stock. |
| Room page | Chest and Merchant objects; an **Elite** box on enemies, a **Holds** field on chests and a **Sells** list on merchants. |
| Enemies page | A **Gold** row per enemy kind. |
| Check page | A **Gear and gold** table: pieces in chests, for sale and never found, and how the shop prices compare with the gold one pass pays. New problems for gear that is missing or in two chests. |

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
