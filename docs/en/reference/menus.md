# Menus and assets

This page lists every Unity menu item the kit adds, the assets you can create from the Create menu, the data assets that ship with the kit, and the fields of the game object in the sample scene.

## What you need

- The kit imported into a Unity 6.0 project (see [Installation](../getting-started/installation.md)).

## Where it is

- Unity's **Tools** menu, under **Pixel Metroidvania Maker**.
- Unity's **Assets > Create** menu (also on a right-click in the Project window).
- The folder `Assets/PixelMetroidvania` and the scene `Assets/PixelMetroidvania/Scenes/SampleGame.unity`.

## Tools menu

| Menu item | What it does |
| --- | --- |
| **Tools > Pixel Metroidvania Maker > Studio** | Opens the Metroidvania Studio window with the sample world `Assets/PixelMetroidvania/Data/SampleWorld.asset` loaded. Pick another world in the Studio's top bar. |
| **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set** | Imports every image under `Art` with the kit's pixel settings, fills `ArtSet.asset` with sprites and sounds, creates the four sprite materials, and pings `ArtSet.asset` in the Project window. The Studio's Settings page has the same command as a button. |

## Create menu

| Menu item | Creates | Use |
| --- | --- | --- |
| **Assets > Create > Pixel Metroidvania Maker > World** | `World.asset` (`WorldData`) | An empty world. The Studio's **New World** button is the usual way, because it also adds a first room with a Player Start. |
| **Assets > Create > Pixel Metroidvania Maker > Feel Settings** | `FeelSettings.asset` | A second set of hero numbers. See [Hero feel](../extending/feel.md). |
| **Assets > Create > Pixel Metroidvania Maker > Boss Data** | `BossData.asset` | Numbers for a Gate Warden. See [Boss numbers](../extending/boss-numbers.md). |
| **Assets > Create > Pixel Metroidvania Maker > Harrier Data** | `HarrierData.asset` | Numbers for a Cinder Harrier. |
| **Assets > Create > Pixel Metroidvania Maker > Room Template** | `RoomTemplate.asset` | A room template for the Map page's **Add Room** tool. The Room page's **Save as Template** button is the usual way. See [Room templates](../studio/templates.md). |
| **Assets > Create > Pixel Metroidvania Maker > Art Set** | `ArtSet.asset` | An empty art set. **Rebuild Art Set** creates and fills `Assets/PixelMetroidvania/Data/ArtSet.asset` when it is missing, so this entry is for a second set only. |

## Data assets

| Asset | What it is |
| --- | --- |
| `Assets/PixelMetroidvania/Data/SampleWorld.asset` | The sample world "Sunken Keep": 29 rooms and their doorways. |
| `Assets/PixelMetroidvania/Data/ArtSet.asset` | Every sprite, effect sheet, material and sound the game uses. Filled by **Rebuild Art Set**. |
| `Assets/PixelMetroidvania/Data/FeelSettings.asset` | The hero's movement, attack and damage numbers. |
| `Assets/PixelMetroidvania/Data/WardenBoss.asset` | The Gate Warden's numbers. |
| `Assets/PixelMetroidvania/Data/HarrierBoss.asset` | The Cinder Harrier's numbers. |
| `Assets/PixelMetroidvania/Data/RoomTemplates` | The six room templates: Empty Room, Corridor, Shaft, Save Room, Relic Room, Boss Room. |
| `SpriteLit.mat`, `SpriteUnlit.mat`, `SpriteGlow.mat`, `SpriteFlash.mat` in `Data` | Materials for lit sprites, unlit sprites, additive glows and the hit flash. |
| `Assets/PixelMetroidvania/Settings/UniversalRP.asset` | The render pipeline asset, with the 2D renderer `Assets/PixelMetroidvania/Settings/Renderer2D.asset`. |

## The game object

The sample scene holds two objects: `Pixel Metroidvania Game` and `Main Camera`.

`Pixel Metroidvania Game` carries the `MetroidvaniaGame` component:

| Field | Shipped value | What it does |
| --- | --- | --- |
| World | `SampleWorld` | The world a normal Play starts. A Studio play test uses the Studio's world instead. |
| Art | `ArtSet` | Where every sprite and sound comes from. |
| Feel | `FeelSettings` | The hero's numbers. |
| Boss Data | `WardenBoss` | The Gate Warden's numbers. Empty: built-in numbers. |
| Harrier Data | `HarrierBoss` | The Cinder Harrier's numbers. Empty: built-in numbers. |
| Cam | `Main Camera` | The camera the game moves. Empty: the main camera. |
| Skip Title | off | Starts a new game at once, without the title menu. |
| Mode | Title | The game's state while it runs. Leave it at Title. |

`Main Camera` has a Pixel Perfect Camera at 16 pixels per unit and a reference resolution of 640x360.

## Figure

![The Studio's Settings page](../../assets/ref-menus.png)
The Studio's Settings page, with **Rebuild Art Set** and the file buttons from the menus above.

## Check your result

1. Open **Tools > Pixel Metroidvania Maker**: the menu shows **Studio** and **Advanced**.
2. Select `Pixel Metroidvania Game` in the sample scene: all five asset fields are filled.

## Related pages

- [Studio overview](../studio/index.md)
- [Settings page](../studio/settings.md)
- [Hero feel](../extending/feel.md)
- [Replacing the art](../extending/art.md)
- [Troubleshooting](troubleshooting.md)
