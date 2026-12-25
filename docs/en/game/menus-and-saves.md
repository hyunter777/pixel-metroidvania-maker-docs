# Menus, saves and settings

The game has a title menu, three save slots, a pause menu, a map screen and a settings menu. This page lists every row of each screen and explains where and when the game writes its save files.

## What you need

- The game scene `Assets/PixelMetroidvania/Scenes/SampleGame.unity` open in Unity, or a build of it.
- Press Play. The title menu opens over the start room.

## Where it is

- Menu logic: `Assets/PixelMetroidvania/Runtime/UI/MenuModel.cs`.
- Settings and key binds: `Assets/PixelMetroidvania/Runtime/Game/GameSettings.cs`.
- Save files: `Assets/PixelMetroidvania/Runtime/Game/SaveSystem.cs`.
- In the Studio, the **Open Save Folder** button on the [Settings](../studio/settings.md) page opens the folder with the save files.

## Moving through the menus

| Input | Effect |
|---|---|
| Up / Down | Move the cursor. Holding repeats after 0.35 seconds, then every 0.1 seconds. Disabled rows are skipped. |
| Jump, Confirm or Attack | Choose the row. |
| Left / Right | Change a value on the settings screen. |
| Pause (Escape) | Go back one screen. On the pause menu, it resumes the game. |

The footer shows the keys for the screen, for example `ENTER SELECT   < > CHANGE   ESC BACK` on the settings screen.

## Title menu

| Row | What it does |
|---|---|
| CONTINUE | Continues the slot saved most recently. Disabled when no slot has a readable save. |
| NEW GAME | Opens the slot list. An empty or broken slot starts a new game at once; a used slot asks `OVERWRITE SLOT n?` with YES and NO. |
| LOAD | Opens the slot list. Choosing a used slot continues it; an empty row does nothing. Disabled when every slot is empty. |
| RUN | Opens the run menu: START RUN, SAME SEED, UPGRADES. Only in worlds with [Run mode](../world/run-mode.md) on. |
| SETTINGS | Opens the settings menu. |
| QUIT | Quits the game (in the Unity Editor, stops Play Mode). |

## Save slots

There are three slots, SLOT 1 to SLOT 3. Each row shows one of these values:

| Value | Meaning |
|---|---|
| `EMPTY` | No save file. |
| `BROKEN` | A file is there but the game reads neither it nor its backup, or it comes from a newer build. |
| Room, time, percent | The room name of the last save, the play time as hours and minutes, and the completion percentage, for example `RUINED GATE  0:12  9%`. A slot that reached the ending adds `CLEAR`. |

The completion percentage is explained in [Save stones, hearts and relics](../world/pickups.md#completion).

## Pause menu

Press Escape (gamepad Start or Select) during play.

| Row | What it does |
|---|---|
| RESUME | Back to the game. |
| MAP | Opens the map screen. |
| GEAR | Opens the gear screen: the weapon, the sub-weapon and two charm slots. Shown when the world has a gear list; see [Combat and gear](../world/combat-and-gear.md). |
| REQUESTS | Opens the list of requests taken: title, giver, state and reward. Shown when the world has requests; see [People and requests](../world/people-and-requests.md). |
| SETTINGS | Opens the settings menu. |
| QUIT TO TITLE | Back to the title menu. Progress since the last save stone is not kept. |

## Map screen

The map screen shows every room the hero has entered, centred on the current room.

| Part | What it shows |
|---|---|
| `MAP` and the room name | The header and the name of the room the hero is in. |
| Rooms | Rooms entered; screens of a room never entered are dimmed. |
| Doorways and gates | Doorways between rooms; closed gates as violet bars. |
| Marks | SAVE (save stones) and BOSS (living bosses) in screens the hero has walked, RELIC and HEART (pickups still out there), GATE. |
| Hero | A blinking mark where the hero stands. |
| Completion line | For example `73%  ROOMS 18/25  RELICS 2/4  HEARTS 1/3  BOSSES 1/2`. |

Pause, Confirm, Attack or Jump closes the map and returns to the pause menu on the MAP row. During play, a small auto map on the game screen shows the rooms entered around the hero.

## Settings menu

| Row | Values | Default |
|---|---|---|
| MASTER | 0% to 100% in steps of 10% | 100% |
| MUSIC | 0% to 100% in steps of 10% | 80% |
| SFX | 0% to 100% in steps of 10% | 100% |
| SCREEN SHAKE | ON / OFF | ON |
| HIT STOP | ON / OFF (the short freeze when a hit lands) | ON |
| SCREEN | FULL SCREEN, 1280 X 720, 1920 X 1080, 2560 X 1440 | FULL SCREEN |
| CONTROLS | Opens the controls list | |
| RESET DEFAULTS | Puts every setting and key back to the defaults | |
| BACK | Saves the settings and goes back | |

- A change takes effect at once. A volume change plays a sample sound.
- SCREEN offers a window size only when it is shorter than the monitor. Each size is a whole multiple of the 640x360 picture.
- Leaving the settings menu (BACK or Escape) writes the settings file.

## Controls (key rebinding)

The controls list has one row per action: LEFT, RIGHT, UP, DOWN, JUMP, ATTACK, DASH, SKILL, HEAL, CONFIRM and PAUSE. Each row shows its keys, for example `Z / SPACE / K` for JUMP.

1. Choose a row. The prompt `PRESS A KEY FOR JUMP` (with the action's name) appears.
2. Press a key. It replaces every key of that action.
3. Escape cancels and keeps the old keys.
4. Press Escape on the list to go back to the settings menu.

The keyboard keys can be rebound. Gamepad buttons are fixed: see [Controls](../getting-started/controls.md).

## Save files

| File | Contents |
|---|---|
| `slot0.json`, `slot1.json`, `slot2.json` | The three slots (SLOT 1 to SLOT 3). |
| `slot0.json.bak` (and so on) | The previous version of the slot, kept on every write. |
| `slot9.json` | The scratch slot of Studio play tests. It never touches the three menu slots. |
| `slot8.json` | The scratch slot a run plays in, removed when the run ends. |
| `run_<world title>.json` | Run mode's souls, bought upgrades and records for one world. |
| `settings.json` | Volumes, screen shake, hit stop, screen size and key binds. |

All files are plain JSON in the folder `PixelMetroidvania` under Unity's `Application.persistentDataPath`.

When the game writes a slot:

- When a new game starts (the slot is taken at once).
- At every save stone.
- When a boss falls (only the win is added to the saved file).
- When a secret wall breaks or a shortcut door opens (only that change is added to the saved file).
- When a chest opens or a piece of gear is bought (the chest, the gear and the gold are added to the saved file).
- When a request is taken, counts on or is finished, with its reward.
- At the Ending Altar.

Each write goes to a temporary file first and keeps the previous file as the `.bak` copy. When a slot file is unreadable, the game reads the backup instead. A slot file from a newer build is left untouched and shows as `BROKEN`. The save format is version 6; see [Save data](../extending/save-data.md).

## Workflow

1. Press Play in `SampleGame.unity`.
2. Choose NEW GAME and a slot. The game starts in the start room and the slot is saved.
3. Play to a save stone and save.
4. Press Escape, choose QUIT TO TITLE, then LOAD: the slot shows the room, the time and the percentage.
5. Choose SETTINGS, then CONTROLS, and rebind a key.
6. In the Studio, press **Open Save Folder** on the Settings page to see the files.

## Figure

![The title menu and the settings menu](../../assets/game-menus.png)
The title menu and the settings menu.

## Check your result

- The slot row shows the room name, the play time and the completion percentage.
- After a rebind, the new key works in play and `settings.json` holds it.
- The save folder holds `slot0.json` and, after a second save, `slot0.json.bak`.

## Related pages

- [Controls](../getting-started/controls.md)
- [Save stones, hearts and relics](../world/pickups.md)
- [Play Test](../studio/play-test.md)
- [Settings](../studio/settings.md)
- [Save data](../extending/save-data.md)
