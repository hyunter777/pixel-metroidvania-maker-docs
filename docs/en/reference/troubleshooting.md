# Troubleshooting

This page lists the problems that come up after importing the kit or while testing a world, with the cause and the fix for each.

## What you need

- The Unity Console open (**Window > General > Console**), so you can read warnings.
- Access to **Edit > Project Settings**.

## Where it is

- Project settings: **Edit > Project Settings > Graphics**, **Quality** and **Player**.
- The Studio: **Tools > Pixel Metroidvania Maker > Studio**, with the **Settings** page and the problems panel at the bottom.
- The game scene: `Assets/PixelMetroidvania/Scenes/SampleGame.unity`.

## Problems and fixes

| Problem | Cause | Fix |
| --- | --- | --- |
| Sprites show as pink or magenta squares. | The project has no Universal Render Pipeline asset set, or a quality level overrides it with another one. The kit's materials use the URP 2D sprite shaders. | In **Edit > Project Settings > Graphics**, set the render pipeline asset to `Assets/PixelMetroidvania/Settings/UniversalRP.asset`. In **Quality**, point every level that has its own pipeline asset at the same file. If your project keeps its own URP asset, give it a 2D renderer. |
| The scene is dark, or lights do nothing. | The pipeline asset uses a renderer other than the 2D renderer. | Use `Assets/PixelMetroidvania/Settings/UniversalRP.asset`, which uses `Assets/PixelMetroidvania/Settings/Renderer2D.asset`. |
| Keys and gamepad do nothing in the game. | The game reads input through the Input System package, and **Active Input Handling** is set to the old Input Manager. | In **Edit > Project Settings > Player > Active Input Handling**, choose **Both** or **Input System Package**. Unity asks to restart the editor. Check that the **Input System** package is installed in **Window > Package Manager**. |
| A play test opens another scene, or asks to save your scene. | Play tests always run in `Assets/PixelMetroidvania/Scenes/SampleGame.unity`. When another scene is open, the Studio asks to save your changes and then opens the game scene. | Answer the save dialog. If you press Cancel, the play test does not start. |
| A play test starts in the wrong world. | The game scene's **World** field holds the world for a normal Play. | Start the test from the Studio: **▶ Play Test Room** and **▶ Play from Start** load the world shown in the Studio's top bar. |
| Art is missing or old after you replaced files under `Art`. | `ArtSet.asset` still holds the sprites from the last import. | Press **Rebuild Art Set** on the Studio's Settings page, or use **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set**. Keep the shipped file names. |
| A slot in `ArtSet.asset` is empty after a rebuild. | No file with the expected name was found, or a numbered sequence has a gap. | Check the name against [Replacing the art](../extending/art.md). Frames start at `_00` or `_0` and stop at the first missing number. |
| The Console shows "Missing effect sheet". | A file under `Art/Vfx` was renamed or removed. | Restore the file with its original name and `.json`, then rebuild. |
| A sound or the music is silent. | Its row on the **Sounds** page is empty, or the volume is low. | Press **↺** on the row (see [Sounds and music](../extending/sounds.md)), and check MASTER, MUSIC and SFX in the game's settings menu. |
| Sprites look blurry or uneven. | The art is not at 16 pixels per tile, or the file was imported by hand with other settings. | Resize the art to the kit's scale and run **Rebuild Art Set**, which sets point filter and no compression. |
| **▶ Play from Start** shows "The world has errors (see Problems). Play anyway?" | The problems list has at least one error. | Press **Cancel**, read the problems panel at the bottom of the Studio and fix the red lines. See [Problems list](problems.md). |
| The Studio shows "Pick a World asset above, or press New World." | The Studio has no world loaded. | Pick a world in the top bar, or press **New World**. |
| "Select a room first" appears on **▶ Play Test Room**. | No room is selected. | Click a room on the Map page, then press the button again. |
| The hero appears in the middle of the start room. | The start room has no Player Start. | Place the **Start** brush where the hero begins. The problems list shows this as a warning. |
| A relic, heart or boss comes back after loading a save. | The object has no save id, so the save has no way to mark it as done. | Delete it and place it again with the palette. The problems list reports it as an error. |
| A slot shows BROKEN on the title screen. | The slot file is damaged and has no readable backup, or it comes from a newer save format. | Choose NEW GAME on that slot to start over, or restore `slotN.json.bak` from the save folder (**Open Save Folder** on the Studio's Settings page). |
| The Console shows "Slot N is unreadable, using its backup." | The slot file did not parse. The game loaded `slotN.json.bak`. | Nothing to do: the next save writes a fresh file. |

## Workflow

1. Open the Console and clear it.
2. Open `Assets/PixelMetroidvania/Scenes/SampleGame.unity` and press Play.
3. Find the first warning or error, or the first thing that looks wrong, in the table above.
4. Apply the fix, then press Play again.

## Figure

![Console with no errors after import](../../assets/ref-troubleshooting.png)
The Console after a clean import: no errors and no warnings.

## Check your result

1. Press Play in the sample scene: the title screen shows CONTINUE, NEW GAME, LOAD, SETTINGS and QUIT, with sprites in colour.
2. The arrow keys move the cursor, and NEW GAME starts in the Ruined Gate.
3. The Console stays empty.

## Related pages

- [Installation](../getting-started/installation.md)
- [Requirements](../introduction/requirements.md)
- [Problems list](problems.md)
- [FAQ](faq.md)
- [Replacing the art](../extending/art.md)
