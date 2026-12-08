# Installation

This page brings the kit into a Unity project and runs the sample game once.

## What you need

- Unity `6000.0.47f1` or a later Unity 6.0 release (see [Requirements](../introduction/requirements.md)).

## Set up your project

1. Create or open a project in Unity 6.0. The **Universal 2D** template is a good start.
2. In **Window > Package Manager**, install **Universal RP**, **2D** (the feature set), **Input System** and **Unity UI** if the project does not have them.
3. In **Window > Package Manager > My Assets**, find Pixel Metroidvania Maker, then download and import the whole package. Keep the folders inside `Assets/PixelMetroidvania` as they are: the Studio and the art importer find art, sounds and data by these paths.
4. In **Edit > Project Settings > Player > Active Input Handling**, choose **Both** or **Input System Package**.
5. In **Edit > Project Settings > Graphics**, set the render pipeline asset to `Assets/PixelMetroidvania/Settings/UniversalRP.asset`. It uses the 2D renderer `Assets/PixelMetroidvania/Settings/Renderer2D.asset`, which the game's lights need.
6. In **Edit > Project Settings > Quality**, check each quality level: a level with its own pipeline asset overrides the Graphics setting, so point those at `UniversalRP.asset` too. A project with its own URP asset that uses a 2D Renderer keeps that asset.

## Run the sample game

1. Open the scene `Assets/PixelMetroidvania/Scenes/SampleGame.unity`.
2. Press Play. The title screen shows **CONTINUE**, **NEW GAME**, **LOAD**, **RUN**, **SETTINGS** and **QUIT**.
3. Choose **NEW GAME**, then a slot.

## What is in the folder

| Folder | What it holds |
|---|---|
| `Art` | Sprites: hero, enemies, tiles, backgrounds, props, effects, interface |
| `Audio` | Music and sound effects |
| `Data` | The sample world, room templates, the art set, hero feel and boss numbers |
| `Docs` | A short README with the setup steps |
| `Editor` | The Studio and the art importer |
| `Examples` | Example scripts for your own objects and game events |
| `Licenses` | License texts for `Third-Party Notices.txt` |
| `Runtime` | The game |
| `Scenes` | `SampleGame.unity` |
| `Settings` | The render pipeline and 2D renderer assets |
| `Shaders` | The kit's shaders |

## Figure

![The Project window with the PixelMetroidvania folders and the Tools menu.](../../assets/project-window.png)

The kit after import.

## Check your result

Play Mode shows the title screen with no errors in the Console, and **Tools > Pixel Metroidvania Maker > Studio** opens the Studio.

## Related pages

- [Sample game](sample-game.md)
- [Troubleshooting](../reference/troubleshooting.md)
