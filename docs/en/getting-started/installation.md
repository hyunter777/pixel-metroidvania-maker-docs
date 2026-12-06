# Installation

This page brings the kit into a Unity project and runs the sample game once.

## What you need

- Unity `6000.0.47f1` or a later Unity 6.0 release (see [Requirements](../introduction/requirements.md)).

## Open the kit as its own project

1. Open the project folder in Unity Hub with Unity 6.0.
2. Open the scene `Assets/PixelMetroidvania/Scenes/SampleGame.unity`.
3. Press Play. The title screen shows **CONTINUE**, **NEW GAME**, **LOAD**, **SETTINGS** and **QUIT**.

## Add the kit to your own project

1. In **Window > Package Manager**, install **Input System** and **Universal RP** if the project does not have them.
2. Import the whole `Assets/PixelMetroidvania` folder. Keep its inner folders as they are: the Studio and the art importer find art, sounds and data by these paths.
3. In **Edit > Project Settings > Player > Active Input Handling**, choose **Both** or **Input System Package**.
4. In **Edit > Project Settings > Graphics**, set the render pipeline asset to `Assets/PixelMetroidvania/Settings/UniversalRP.asset`. It uses the 2D renderer `Assets/PixelMetroidvania/Settings/Renderer2D.asset`, which the game's lights need.
5. In **Edit > Project Settings > Quality**, check each quality level: a level with its own pipeline asset overrides the Graphics setting, so point those at `UniversalRP.asset` too. A project with its own URP asset gives it a 2D Renderer instead.
6. Open `Assets/PixelMetroidvania/Scenes/SampleGame.unity` and press Play.

## What is in the folder

| Folder | What it holds |
|---|---|
| `Art` | Sprites: hero, enemies, tiles, backgrounds, props, effects, interface |
| `Audio` | Music and sound effects |
| `Data` | The sample world, room templates, the art set, hero feel and boss numbers |
| `Editor` | The Studio and the art importer |
| `Runtime` | The game |
| `Scenes` | `SampleGame.unity` |
| `Settings` | The render pipeline and 2D renderer assets |

## Figure

![The Project window with the PixelMetroidvania folders and the Tools menu.](../../assets/project-window.png)

The kit after import.

## Check your result

Play Mode shows the title screen with no errors in the Console, and **Tools > Pixel Metroidvania Maker > Studio** opens the Studio.

## Related pages

- [Sample game](sample-game.md)
- [Troubleshooting](../reference/troubleshooting.md)
