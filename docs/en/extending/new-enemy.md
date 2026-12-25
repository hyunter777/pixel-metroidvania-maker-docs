# Adding an enemy

A new enemy is a code change: one value in `EntityKind`, a class that moves it, a line that spawns it and a Studio brush that places it. This page walks through each step, then the extra steps for a boss.

!!! tip
    An enemy that walks and strikes with a weapon needs no code: see [Making your own enemies](../studio/own-enemies.md). This page is for enemies that fly, shoot or move in a new way, and for bosses. For an enemy class of yours with no change to the kit's files, see [Your own objects and events](own-objects.md).

## What you need

- A code editor and basic C# knowledge.
- The shipped enemies as models: `Crawler` and `Flyer` in `Runtime/Game/Enemies.cs`, `Spitter` and `ShieldKnight` in `Runtime/Game/Enemies3.cs`.
- Sprites for the enemy at 16 pixels per tile.

## Where it is

| File | What it holds |
| --- | --- |
| `Runtime/Data/WorldData.cs` | `EntityKind`, `EntityKinds.Health` and `EntityKinds.IsBoss`. |
| `Runtime/Game/Enemies.cs`, `Runtime/Game/Enemies3.cs` | The `Enemy` base class and the shipped enemies. |
| `Runtime/Game/BossEnemy.cs` | The `BossEnemy` base class. |
| `Runtime/Game/MetroidvaniaGame.cs` | The entity switch in `LoadRoom` that spawns everything in a room. |
| `Runtime/Data/ArtSet.cs`, `Editor/KitArt.cs` | Sprite slots and the importer that fills them. |
| `Editor/Studio.cs`, `Editor/StudioRoom.cs`, `Editor/StudioMenus.cs` | Brush, palette group, Studio picture and Enemies page card. |

## The `Enemy` class

| Member | Use |
| --- | --- |
| `Init(MetroidvaniaGame g, Vector2 feet)` | Set `body` (a `Body` with half width and height in tiles), `maxHealth` and `contactDamage`, then call `base.Init`. |
| `Think(float dt, RoomGrid g)` | Move the enemy each step by setting `body.vel`. Runs at a fixed 120 steps per second. |
| `LateUpdate()` | Pick the sprite (`sr.sprite`), then call `base.LateUpdate()` for position, facing and the hit flash. |
| `facing`, `flying`, `telegraph` | Direction (-1 or 1), no gravity when true, and the 0 to 1 red warning glow before an attack. |
| `FlinchFrames` | Frames played once when a hit lands. `CanFlinch` is false while an attack is under way, so its warning stays visible. Null: only the flash and the knockback show the hit. |
| `DeathFrames` | Frames to play where it falls. Leave it null and the enemy vanishes in a cloud. |
| `Has`, `Loop`, `MotionFrame` | Helpers: an array has frames, loop frames over time, 12 frames per second. |

## Workflow

1. Append the kind to the end of `EntityKind` in `Runtime/Data/WorldData.cs`, for example Hopper. Worlds store kinds as numbers, so never insert or reorder. Add its hit count to `EntityKinds.Health` in the same file.
2. Write the class next to the shipped ones:

    ```csharp
    public class Hopper : Enemy
    {
        public override void Init(MetroidvaniaGame g, Vector2 feet)
        {
            body = new Body(0.6f, 1f);
            maxHealth = EntityKinds.Health(EntityKind.Hopper);
            contactDamage = 1;
            base.Init(g, feet);
        }

        protected override void Think(float dt, RoomGrid g)
        {
            if (body.grounded && (body.WallAhead(g, facing) || !body.GroundAhead(g, facing))) facing = -facing;
            body.vel.x = facing * 3f;
        }

        protected override void LateUpdate()
        {
            if (game != null && !dead && Has(game.art.hopper)) sr.sprite = Loop(game.art.hopper, t);
            base.LateUpdate();
        }
    }
    ```

3. Spawn it in `MetroidvaniaGame.LoadRoom`: add a `case` to the entity switch.

    ```csharp
    case EntityKind.Hopper: Spawn<Hopper>(feet, id); break;
    ```

4. Add its art. Add a `Sprite[] hopper` field to `ArtSet`, save the frames in `Assets/PixelMetroidvania/Art/Enemies` as `hopper_0.png`, `hopper_1.png`, and so on, and fill the field in `KitArt.Rebuild` with `set.hopper = Seq("Enemies/hopper_");`. Then run **Tools > Pixel Metroidvania Maker > Advanced > Rebuild Art Set**.
5. Add a brush so the Studio can place it:
    - In `Editor/Studio.cs`, add a row to `Brushes` with a label (for example `"Hopper"`), `entity = true`, the kind and a colour, and a `case` in `EntitySprite` for its picture.
    - In `Editor/StudioRoom.cs`, add the label to the `"Enemies"` group of `PaletteGroups`.
    - In `Editor/StudioMenus.cs`, add a line to `Foes` with its name and a one-line description, so it gets a card on the Enemies page.

## A new boss

For a boss, derive from `BossEnemy` instead of `Enemy`. It adds the rule that a boss wakes on its first hit (or when the hero walks into the room and the doors seal), the second phase, and the name for the boss bar. Implement `DisplayName` and `PhaseTwoAt` (the health at which the second phase starts). Then:

1. Add the kind to `EntityKinds.IsBoss` in `Runtime/Data/WorldData.cs`. The world check then counts it, the map marks its room, and the boss bar and the room seal work.
2. In `LoadRoom`, spawn it only when the save has not beaten it, and hand it to `Boss`, like the shipped bosses:

    ```csharp
    case EntityKind.Golem:
        if (!Save.defeated.Contains(id)) Boss = Spawn<Golem>(feet, id);
        break;
    ```

3. To make its numbers editable, give it a data asset like `BossData` or `HarrierData` (a `ScriptableObject` with a `CreateAssetMenu` entry), add a field for it on `MetroidvaniaGame`, and hand it over in the `Spawn` call.
4. The Studio names every new object of a kind in `EntityKinds.IsBoss` as `boss_<room id>`. The save remembers the fight by that id.

Objects the save must remember (bosses, relics, heart vessels) need an id. The Check page reports an error for one without an id, because the save has no way to mark it as done.

## Figure

![Diagram of enemy kind, brush and behaviour](../../assets/extend-enemy.png)
How an enemy kind connects to its Studio brush, its spawn line and its behaviour class.

## Check your result

1. The project compiles with no errors in the Console.
2. In the Studio, the Room page's **Enemies** group shows the new brush, and the Enemies page shows its card.
3. Place one in a room and press **▶ Play Test Room**: the enemy appears and moves, takes the set number of hits and costs a heart on contact.

## Related pages

- [Enemies and bosses](../world/enemies-and-bosses.md)
- [Enemies page](../studio/enemies.md)
- [Boss numbers](boss-numbers.md)
- [Replacing the art](art.md)
- [Tiles and objects](../reference/tiles-and-objects.md)
