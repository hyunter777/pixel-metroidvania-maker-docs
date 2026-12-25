# Save data

The game saves each slot as a plain JSON file. This page describes the file, its version number, the ids it stores, the backup copy, and how to add a field without breaking older saves.

## What you need

- Nothing for reading save files: any text editor opens them.
- A code editor for adding a field.

## Where it is

- Code: `Runtime/Game/SaveSystem.cs` holds `SaveData`, `SlotInfo` and `SaveSystem`.
- Folder: `Application.persistentDataPath/PixelMetroidvania`. On Windows this is `%USERPROFILE%\AppData\LocalLow\<company>\<product>\PixelMetroidvania`.
- The Studio's **Settings** page has an **Open Save Folder** button that opens this folder.

| File | Content |
| --- | --- |
| `slot0.json`, `slot1.json`, `slot2.json` | The three slots of the title menu (`SaveSystem.SlotCount` is 3). |
| `slot0.json.bak`, ... | The previous version of each slot. |
| `slot9.json` | The scratch slot of Studio play tests. The menu never shows it, and each play test starts it fresh. |
| `settings.json` | Player settings: volumes, screen size, screen shake, hit stop and key binds. |
| `run_<world title>.json` | [Run mode](../world/run-mode.md)'s `RunProfile`: souls, bought upgrade ids, runs, wins, deepest floor, fastest win and last seed (version 1). An unreadable file starts a fresh profile. |

## Fields of `SaveData`

| Field | Meaning |
| --- | --- |
| `version` | Format version of the file. The current version is 6. |
| `worldTitle` | Title of the world the slot belongs to. |
| `roomId`, `x`, `y`, `facing` | Where the hero stands and which way the hero faces. |
| `maxHealth`, `health` | Hearts owned and hearts filled. |
| `abilities` | Owned abilities, by name (for example `"Dash"`). |
| `openedGates` | Opened gates, by doorway key: cell x, cell y and direction, for example `"3_1_Right"`. An opened shortcut door is `door_` plus the doorway key, for example `"door_8_0_Right"`. |
| `taken` | Collected relics, heart vessels, sword shards and mana vessels, by save id. |
| `defeated` | Beaten bosses, by save id. |
| `visitedCells` | Map cells the hero has entered, for the map screen. |
| `playSeconds`, `savedUtc` | Total play time and the time the slot was written (ISO 8601). |
| `playTime`, `savedAt` | Older fields, kept for compatibility. |
| `mana` | Mana at the last save (version 3). |
| `brokenWalls` | Broken secret walls, by room id and the wall's lowest tile, for example `"gate:6,14"` (version 3). |
| `cleared` | True once the Ending Altar was used in this slot (version 3). The slot list then shows `CLEAR`. |
| `clearSeconds` | Play time when the ending was first reached (version 3). The ending screen shows it. |
| `gold` | Gold in the purse (version 4). |
| `ownedGear` | Gear the hero has found or bought, by gear id, for example `"twin_fangs"` (version 4). |
| `equippedWeapon` | The weapon in hand, by gear id; empty means the gear list's starting weapon (version 4). |
| `equippedSub` | The sub-weapon in hand, by gear id; empty means none (version 4). |
| `equippedCharms` | Up to two worn charms, by gear id (version 4). |
| `openedChests` | Opened chests, by save id (version 4). |
| `keys` | Key colours the hero holds, for example `"red"` (version 5). |
| `stones` | Save stones the hero has used, by save id; these are the fast-travel points (version 5). Opened doors and pulled levers go in `openedGates`, taken keys in `taken`. |
| `met` | People the hero has spoken to, by person id (version 6). |
| `requests` | Requests taken: the id, whether it is accepted and done, and how many enemies were beaten for it (version 6). |
| `requestItems` | Request items picked up, by save id (version 6). A vessel given as a reward goes in `taken` as `request_` plus the request's id. |

### Save ids

An object's save id is the id the Studio gave it when you placed it, such as `relic_dash_room3`, `boss_room5`, `heart_room7` or `save_room2`. An object without an id uses the room id and its index in the room, such as `room3_4`. Because those index ids change when objects are added or removed, the Check page reports an error for a relic, boss, heart vessel, sword shard, mana vessel or chest without its own id. Gear is saved by its gear id from the [Gear](../studio/gear.md) page; renaming an id there makes earlier saves forget that piece.

## Versions and safety

- **Version.** `SaveData.CurrentVersion` is 6. A file without a `version` key counts as version 1.
- **Upgrade.** `Migrate` upgrades an older file in memory when it is read, one version at a time. The step from version 1 to version 2 gave play time and the timestamp their own fields. The step from version 2 to version 3 starts `mana` at 0, `brokenWalls` empty, `cleared` off and `clearSeconds` at 0. The step from version 3 to version 4 starts `gold` at 0 and the gear lists and `openedChests` empty, with the starting weapon in hand. The step from version 4 to version 5 starts `keys` and `stones` empty. The step from version 5 to version 6 starts `met`, `requests` and `requestItems` empty.
- **Newer files.** A file with a version above the build's is refused and left untouched, so an older build does not wipe a newer save by reading it. The Console shows a warning with both version numbers, and the slot list shows the slot as BROKEN.
- **Safe writes.** A save first writes `slotN.json.tmp`, copies the current file to `slotN.json.bak`, then puts the new file in place.
- **Broken files.** A slot that does not parse falls back to its `.bak` copy, with a warning in the Console. The title menu shows an unreadable slot as BROKEN.

The slot list on the title screen shows each slot's room, play time and completion percentage, and `CLEAR` once the ending was reached.

Most changes reach the slot file at a save stone. A broken secret wall, an opened shortcut door, an opened chest, gear found or bought and every step of a request are written to the slot file at once, and so is a beaten boss. The Ending Altar saves the whole game.

## Workflow: add a field

1. Add the field to `SaveData` with a default that suits old files.
2. Raise `CurrentVersion` by one.
3. Add a `case` for the previous version to `Migrate` that fills the field for older files:

    ```csharp
    public const int CurrentVersion = 7;
    public int deaths;                     // version 7

    // in Migrate:
    case 6:     // 6 -> 7: deaths start at zero
        d.deaths = 0;
        break;
    ```

Never rename or reuse a field name. The JSON stores fields by name, so an old file would lose the value without any message.

## Figure

![Save slot list on the title screen](../../assets/extend-save.png)
The slot list on the title screen, with room, play time and completion for each slot.

## Check your result

1. Play the sample game, save at a save stone, and quit.
2. Press **Open Save Folder** on the Studio's Settings page and open `slot0.json` (or the slot you used).
3. The file shows `"version": 6`, your room id, your `mana`, your `gold` and the ids of what you collected.

## Related pages

- [Menus, saves and settings](../game/menus-and-saves.md)
- [Save stones, hearts and relics](../world/pickups.md)
- [Play Test page](../studio/play-test.md)
- [Settings page](../studio/settings.md)
