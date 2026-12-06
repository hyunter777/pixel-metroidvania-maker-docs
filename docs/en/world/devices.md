# Keys, levers, platforms and fast travel

World devices give rooms small puzzles and give a big world a quick way back: coloured keys open locked doors, a lever lifts an iron door, moving platforms carry the hero, crumbling platforms fall away, and save stones become fast-travel points. This page explains how each one works in the game, how you place it in the Studio and how the save remembers it.

## What you need

- A world open in the Studio with linked rooms. See [Rooms and doorways](rooms-and-doorways.md).
- For a door: a gap of 4 open tiles above a floor tile, so the door closes the way.

## Where it is

- [Room](../studio/room.md) page, palette group **Devices**: **Key**, **Locked door**, **Lever**, **Iron door**, **Moving platform**, **Crumbling platform**.
- Select a placed device to set its fields below the palette (**Colour**, **Opens**, **Run X**, **Run Y**).
- Problems: [Check](../studio/check.md) page.
- Code: `Assets/PixelMetroidvania/Runtime/Game/GameDevices.cs` and `Assets/PixelMetroidvania/Runtime/Data/DeviceCheck.cs`.

## Keys and locked doors

| Item | Behaviour |
|---|---|
| Colours | Red, blue and gold. Set **Colour** on the key and on the door. |
| Key | Floats in its own light. The hero takes it by touching it. |
| One key, every door | Once the hero holds a key, every door of that colour in the world opens for the hero. |
| Opening | The hero walks into the door. Without the key the message `LOCKED` / `A RED KEY OPENS IT` appears (with the door's colour). |
| Door size | The door stands on its floor tile and fills 4 tiles upward. Rock, a ledge or spikes stop it sooner; a shorter door is reported on the Check page. |
| Doorways | A door never fills the tiles of a doorway between rooms, so the hero never arrives inside it. Place doors a little inside the room. |

## Levers and iron doors

| Item | Behaviour |
|---|---|
| Iron door | A portcullis 4 tiles tall. Only a lever opens it. |
| Lever | Strike it with the sword. Its light turns from red to green and the door it names lifts. |
| Opens | On the lever, pick the iron door from the **Opens** list. The door can be in another room; then `A GATE OPENS SOMEWHERE` appears. |
| Order | Place the iron door first; the **Opens** list shows only iron doors. |

## Moving platforms

| Item | Behaviour |
|---|---|
| Size | 3 tiles wide. Its top is at the height of the hero's feet on the tile you place it on. |
| Path | **Run X** is how many tiles it travels to the right (negative: left); **Run Y** is how many tiles it travels up (negative: down). It runs there and back at 3 tiles a second and rests 0.6 seconds at each end. |
| Riding | The hero stands on top and is carried along. The hero can jump through it from below and drop through it with Down + Jump. |

## Crumbling platforms

| Item | Behaviour |
|---|---|
| Size | 3 tiles wide, its top on the tile you place it on. |
| Falling | It shakes for 0.6 seconds when the hero stands on it, then falls away. |
| Coming back | After 3 seconds it comes back, unless the hero or an enemy is in its place. |
| Room below | Leave 3 open tiles under its top, so the hero has somewhere to fall. |

## Fast travel

1. Every save stone the hero uses is added to the travel list.
2. Once the hero has used two or more stones, the stone shows `UP  TRAVEL` after a save. Pressing Up again opens the travel map.
3. On the travel map, Left and Right pick a stone (a ring blinks on it), Enter or Jump travels there, and Esc stays.
4. Travel works only between stones; there is nothing to place for it.

## The save

- Keys held, opened doors, pulled levers and the stones on the travel list are written to the save at once (save version 5). A fall never takes them back.
- Saves from older versions load with no keys and an empty travel list.

## Check page messages

| Message | Level | Fix |
|---|---|---|
| `The red door … never opens: there is no red key.` | Error | Place a key of that colour, or change the door's colour. |
| `The iron door '…' … never opens: no lever names it.` | Error | Place a lever and pick the door under **Opens**. |
| `The lever … names no iron door.` | Error | Pick a door under **Opens**. |
| `The lever … names '…', which is not an iron door.` | Error | Pick an iron door; the named object was removed or is something else. |
| `The moving platform … runs out of the room.` | Error | Shorten **Run X** or **Run Y**. |
| `The red key … opens nothing: there is no red door.` | Warning | Place a door of that colour, or remove the key. |
| `… is 3 tiles tall; it needs 4 open tiles above its floor to close the way.` | Warning | Give the door a 4-tile gap. Rock, ledges and spikes all stop a door. |
| `The moving platform … runs through rock.` | Warning | Clear its path or change the run. |
| `The crumbling platform … needs three open tiles under its top.` | Warning | Open the tiles under it. |

## Placement tips

- Put a key where the hero reaches it before the door, and make the door the way to something worth having.
- A lever in one room and its iron door in another make a good shortcut back.
- Pair a moving platform with spikes or a pit below to make the ride matter.
- Use crumbling platforms over a fall the hero can climb back from.

## Workflow

1. Open the room on the Room page and pick a brush from **Devices**.
2. Click a tile to place the device, then select it and set its fields.
3. Open the Check page and fix any device message.
4. Press **Play Test** and try the room.

The sample world's **Lock Vault** (above Quiet Stone) uses one of each device.
