# Run mode

Run mode is a second way to play the same world. Every run is made fresh from rooms you mark as templates: a few floors of rooms laid side by side, with a boss at the bottom. A fall ends the run. Souls earned on the way stay, and buy upgrades that last for every run after. This page explains how a run plays, how floors are made from your rooms, and what you set for it.

## What you need

- A world with rooms that open on their left and right sides. See [Rooms and doorways](rooms-and-doorways.md).
- For the last floor's boss: a room with a boss that opens on its left side. See [Enemies and bosses](enemies-and-bosses.md).

## Where it is

- Studio, left menu **Run** (key `8`): templates, floors, start, souls, upgrades and a seed preview. See [Run page](../studio/run.md).
- Room page side panel: **Run template** for the picked room.
- In the game: **RUN** on the title screen. It shows when Run mode is on and the [Check](../studio/check.md) page finds no run errors.
- Code: `Assets/PixelMetroidvania/Runtime/Data/RunData.cs`, `RunGen.cs` and `Runtime/Game/GameRun.cs`.

## How a run plays

1. **RUN > START RUN** makes floor 1 from a new seed. The floor's name, its number and the seed show at the top of the screen.
2. The hero walks from the first room to the last one, through doorways on the right. Every room is a copy of one of your templates, in the floor's biome.
3. The floor's last room holds the **way down**, a stone doorway with steps dropping into a blue light. **Up** at it goes to the next floor. The hero is whole again on each new floor.
4. The last floor ends in a boss room. When the boss falls the way out appears; **Up** at it wins the run.
5. A fall ends the run at once. There is no save stone to go back to.

The line at the bottom left shows the floor, the souls of this run and the seed.

## What a run keeps

| Thing | During a run | After the run |
|---|---|---|
| Gold, gear found, sword shards, mana vessels, heart vessels | Kept from floor to floor | Gone |
| Souls | Earned from enemies, bosses and each floor cleared | Kept, to spend on upgrades |
| Upgrades | Applied at the start | Kept for good |
| Records | | Runs played, wins, deepest floor, fastest win, last seed |

## How floors are made

| Rule | Detail |
|---|---|
| Order | Rooms are laid left to right. Each room joins the next with a doorway on its right side. |
| Middle rooms | Need an open doorway on the left and on the right. |
| First room | Needs a doorway on the right. The hero starts on open floor near its left wall. |
| Last room | Needs a doorway on the left. The way down stands on open floor near its right wall. |
| Boss | Only the last floor's last room has a boss. Boss rooms are never used elsewhere. |
| Tall rooms | A room two or three screens tall can be entered on one row and left on another; the next room lines up with that doorway. |
| Variety | A room never follows itself, and a floor uses each template once before it repeats one. |
| Seed | The same seed always makes the same floors. |

"Open doorway" means the same test the Map page uses: the two tiles of wall the doorway opens must lead to tiles that are not rock or spikes, with no object in the way.

When a room is copied, the story's things stay behind: the Player Start, save stones, relics, the Ending Altar, keys, locked doors, levers and iron doors. Enemies, torches, platforms, upgrades, chests and merchants come along. Each enemy appears by the floor's **Enemies** share and may turn elite by its **Elites** chance. A chest holds a random piece of gear half the time, otherwise gold.

!!! tip
    Rooms the story already crosses from left to right make good templates: you know they can be crossed. Runs give the hero the **start abilities** you set, so a room that needs an ability the run does not give can trap the hero.

## Souls and upgrades

| Setting | Default |
|---|---|
| Souls per enemy | 1 |
| Souls per elite | 3 |
| Souls per boss | 25 |
| Souls per floor cleared | 5 (the last floor counts when the run is won) |

Upgrades are bought once from **RUN > UPGRADES** and apply at the start of every run after. A world can have up to 12.

| Kind | What it gives |
|---|---|
| Heart | **Amount** more hearts |
| Gold | **Amount** gold in hand |
| Mana | **Amount** more mana vessels |
| Ability | The ability named in **Item** |
| Gear | The gear named in **Item**, equipped (a charm only while a charm slot is free) |

The sample's upgrades are +1 HEART (20 souls), START WITH 60 GOLD (15), SPIRIT BOLT FROM THE START (35), DOWN STRIKE FROM THE START (30) and +1 HEART AGAIN (60).

## The title's RUN menu

| Row | What it does |
|---|---|
| START RUN | A run on a new seed. |
| SAME SEED | A run on the last seed played. Disabled before the first run. |
| UPGRADES | The upgrade list: name and price, or OWNED. Choosing one buys it when the souls are there. |
| BACK | Back to the title. |

The heading shows the souls, the deepest floor and the fastest win.

## Where the progress is kept

Souls, upgrades and records are kept in `run_<world title>.json` in the save folder, one file per world title. A run itself is never saved: quitting a run from the pause menu, or closing the game during one, counts as a run that ended there. Souls are written as they are earned. Run mode never touches the three save slots. See [Menus, saves and settings](../game/menus-and-saves.md).

## The sample world

Sixteen rooms are templates: the start hall, the thirteen rooms the story crosses from left to right, and both boss rooms. Three floors: THE UPPER KEEP (Keep, 5 rooms), THE DRIPPING DEEP (Cave, 6 rooms) and THE SUNKEN RUINS (Ruins, 7 rooms, ending with the Gate Warden or the Cinder Harrier). Runs start with Dash, double jump and wall jump and five hearts.

## Workflow

1. Open the **Run** page and tick **Run mode on**. The first time, three floors and five upgrades are filled in.
2. Press **Tick rooms open on both sides**, then untick rooms you do not want.
3. Set the floors, the start abilities and the upgrades.
4. Pick a seed and look at each floor in the preview.
5. Press **▶ Play Test Run**. The test uses its own empty profile, so your saved souls and upgrades stay as they are.
6. Open the **Check** page and fix any run message.

## Related pages

- [Run page](../studio/run.md)
- [Rooms and doorways](rooms-and-doorways.md)
- [Problems list](../reference/problems.md)
