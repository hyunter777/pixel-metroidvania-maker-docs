# Run

The Run page sets up [Run mode](../world/run-mode.md): which rooms runs copy, the floors, what a run starts with, the souls, and the upgrades souls buy. It also shows the floors a seed makes and starts a run as a play test.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Run** (key `8`).

## Run mode on

**Run mode on** turns the mode on; the line under it says that RUN shows on the title screen. The first time it fills in three floors (Keep, Cave, Ruins), the start abilities and five upgrades; change them freely. With it off the page shows nothing else and the Check page reports nothing about runs.

Run messages from the Check page show at the top of the page while Run mode is on.

## Rooms used as templates

One row per room of the world.

| Column | What it shows |
|---|---|
| Tick box | Runs can copy this room. The same switch is **Run template** in the Room page's side panel. |
| Room | The room's name. Click it to open the room on the Room page. |
| Size | Screens across × down. |
| Doorways | `◀` an open doorway on the left side, `▶` on the right side; `boss` when the room holds a boss. |
| Enemies | Ordinary enemies in the room. |
| Use in runs as | For a ticked room: **any room**, **a floor's first room**, **a floor's last room**, **the boss room**, or **never** with the reason. |

**Tick rooms open on both sides** ticks every room with doorways on both sides and every boss room open on its left. **Untick all** clears every tick.

## Floors

One card per floor, played from the top down. The last floor ends with the boss.

| Field | What it sets |
|---|---|
| **Name** | Shown when the floor starts. |
| **Biome** | Tiles, backgrounds, light and music of every room on the floor, whatever the template's own biome. |
| **Rooms** | Rooms from the first to the way down, 2 to 12. |
| **Enemies** | Share of each template's enemies that appear, 0 to 1. |
| **Elites** | Chance each enemy that appears is an elite, 0 to 1. |

**Remove** takes a floor out (one floor always stays). **+ Add floor** adds one after the last, up to six.

## Start and souls

| Field | What it sets |
|---|---|
| **Hearts** | Hearts at the start of every run, before upgrades. |
| Abilities | Dash, double jump, wall jump, down strike and Spirit Bolt from the start. Templates are crossed with these. |
| **Per enemy**, **Per elite**, **Per boss**, **Per floor cleared** | Souls earned. |

## Upgrades bought with souls

One card per upgrade, with its cost in souls as a badge: **Name**, **Gives** (the kind), the **Amount** (Heart, Gold, Mana) or the **Ability** or **Gear** it gives, **Cost (souls)** and **Id**. **Remove** takes it out; **+ Add upgrade** adds one, up to 12 (as many as the UPGRADES menu shows).

!!! warning
    The id is what a player's run profile remembers. Change it after release and players lose that upgrade.

## Try a seed

| Control | What it does |
|---|---|
| **Seed** | 1 to 999999. The same seed always makes the same floors. |
| **New seed** | Picks a seed at random. |
| **Floor 1**, **Floor 2** … | The floor shown in the preview. |
| **▶ Play Test Run** | Saves the world and plays a run on this seed. Disabled while there are run errors. The test starts from an empty profile and writes nothing, so saved souls and upgrades stay as they are. |

The preview draws the floor's rooms as boxes in the floor's biome colour, each with its template's name and its enemies. Green edges mark the start, blue the way down, red the boss; gold marks the doorways. A line under it counts the rooms and enemies.

## Workflow

1. Tick **Run mode on**.
2. Tick the rooms runs can use, or press **Tick rooms open on both sides**.
3. Set the floors, the start and the upgrades.
4. Step through a few seeds and floors in the preview.
5. Press **▶ Play Test Run**.

Every change can be undone with `Ctrl+Z`.

## Figure

![The Run page with Run mode on and the rooms used as templates.](../../assets/studio-run.png)

The Run page of the sample world: sixteen of thirty rooms are templates.

## Check your result

- The Check page lists no run errors, and RUN shows on the title screen in Play Mode.
- The preview shows each floor with the number of rooms you set.

## Related pages

- [Run mode](../world/run-mode.md)
- [Room](room.md)
- [Check](check.md)
