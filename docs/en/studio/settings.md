# Settings

The Settings page holds what belongs to the whole world: its title, ending text, credits, start room and the biome of new rooms. It also holds the skill and upgrade numbers, plus shortcuts to the art, the world file, the game scene and the save folder.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Settings** (key `6`).

## Fields and buttons

| Item | What it does |
|---|---|
| **Title** | The name of this world, kept in every save made in it. The ending screen shows it at the top |
| **Ending text** | Shown line by line on the ending screen, under the title. Empty: `THE JOURNEY IS COMPLETE` |
| **Credits** | One name or role per line. They scroll under the ending's numbers. Empty: no credits |
| **Start room** | The room a new game begins in |
| **Join rooms** | On: between two rooms of the same biome the view slides through the doorway. Off: every doorway fades. See [Rooms and doorways](../world/rooms-and-doorways.md) |
| **Biome of new rooms** | The biome a room gets from **Add Room** (Keep, Cave, Ruins, Forest, Bamboo, Temple or a biome of your own). Remembered on this computer for each world |
| **Skills and upgrades** | A card with the mana, heal, Spirit Bolt and sword numbers from `FeelSettings` (see below) |
| **Rebuild Art Set** | Reads every picture under `Assets/PixelMetroidvania/Art` again. Use it after you replace sprites with your own of the same name |
| **Show World File** | Selects the world asset in the Project window |
| **Open Game Scene** | Opens `Assets/PixelMetroidvania/Scenes/SampleGame.unity`, the scene the game and play tests run in |
| **Open Save Folder** | Opens the folder where the game keeps its save slots and settings |

**Studio** and **Rebuild Art Set** are also in the **Tools > Pixel Metroidvania Maker** menu.

## Skills and upgrades

Change these numbers on the **Skills and upgrades** card. They live in `Assets/PixelMetroidvania/Data/FeelSettings.asset`, so they apply to every world in the project. Changes are saved with the project and used by the next play test.

| Group | Fields (default) |
|---|---|
| Mana | **Mana at the start** (6), **Per mana vessel** (2), **Per sword hit** (1), **Per third hit** (2), **Per mana orb** (1) |
| Heal (hold the heal key on the ground) | **Hold time (s)** (0.8), **Mana cost** (3), **Hearts healed** (1) |
| Spirit bolt (after its relic) | **Mana cost** (2), **Damage** (2), **Speed (tiles/s)** (18), **Flight time (s)** (0.9), **Cooldown (s)** (0.3) |
| Sword and secrets | **Up slash** (on), **Damage per shard** (1), **Hits to break a secret wall** (3) |

See [Skills, mana and upgrades](../world/skills-and-upgrades.md) for what each number does.

## Workflow

1. Open **Settings** and type the world title, the ending text and the credits.
2. Pick the start room.
3. Set **Biome of new rooms** to Cave before you add the cave rooms.

## Figure

![The Settings page with world, art set and file buttons.](../../assets/studio-settings.png)

The Settings page.

## Check your result

A save made after the change keeps the new title in its `worldTitle` field (see [Save data](../extending/save-data.md)).

## Related pages

- [Biomes](../world/biomes.md)
- [Secrets, shortcuts and the ending](../world/secrets-and-ending.md)
- [Skills, mana and upgrades](../world/skills-and-upgrades.md)
- [Replacing the art](../extending/art.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
