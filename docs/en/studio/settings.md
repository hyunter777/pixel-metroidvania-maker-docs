# Settings

The Settings page holds what belongs to the whole world: its title, start room and the biome of new rooms, plus shortcuts to the art, the world file, the game scene and the save folder.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Settings** (key `6`).

## Fields and buttons

| Item | What it does |
|---|---|
| **Title** | The name of this world, kept in every save made in it |
| **Start room** | The room a new game begins in |
| **Biome of new rooms** | The biome a room gets from **Add Room** (Keep, Cave or Ruins). Remembered on this computer for each world |
| **Rebuild Art Set** | Reads every picture under `Assets/PixelMetroidvania/Art` again. Use it after you replace sprites with your own of the same name |
| **Show World File** | Selects the world asset in the Project window |
| **Open Game Scene** | Opens `Assets/PixelMetroidvania/Scenes/SampleGame.unity`, the scene the game and play tests run in |
| **Open Save Folder** | Opens the folder where the game keeps its save slots and settings |

**Studio** and **Rebuild Art Set** are also in the **Tools > Pixel Metroidvania Maker** menu.

## Workflow

1. Open **Settings** and type the world title.
2. Pick the start room.
3. Set **Biome of new rooms** to Cave before you add the cave rooms.

## Figure

![The Settings page with world, art set and file buttons.](../../assets/studio-settings.png)

The Settings page.

## Check your result

A save made after the change keeps the new title in its `worldTitle` field (see [Save data](../extending/save-data.md)).

## Related pages

- [Biomes](../world/biomes.md)
- [Replacing the art](../extending/art.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
