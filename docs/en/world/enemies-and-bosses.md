# Enemies and bosses

The kit has eleven enemies and three bosses. This page lists their health and behaviour, the two phases of each boss, how a boss room seals its doors, and where to place each one.

## What you need

- A room with open floor for ground enemies and air for flying ones.
- For a boss: a wide room with a flat floor. See the placement tips below.

## Where it is

- Enemies are placed on the [Room](../studio/room.md) page, palette group **Enemies** (Crawler, Flyer, Brute, Spitter, Shield, Archer, Wisp, Leaper, Samurai, Spear monk, Raider). Bosses are in the group **Bosses** (Boss, Boss 2, Boss 3).
- The [Enemies](../studio/enemies.md) page lists each kind with its health, a **Show** button and, for bosses, **▶ Fight** and the **Numbers** card.
- Enemies you make from the three fighters are on the same page; see [Making your own enemies](../studio/own-enemies.md).
- Boss numbers live in `WardenBoss.asset`, `HarrierBoss.asset` and `CaptainBoss.asset` in `Assets/PixelMetroidvania/Data`. See [Boss numbers](../extending/boss-numbers.md).
- Code: `Assets/PixelMetroidvania/Runtime/Game/Enemies.cs`, `Assets/PixelMetroidvania/Runtime/Game/Enemies3.cs`, `Assets/PixelMetroidvania/Runtime/Game/Enemies4.cs`, `Assets/PixelMetroidvania/Runtime/Game/Fighter.cs`, `Assets/PixelMetroidvania/Runtime/Game/Warden.cs`, `Assets/PixelMetroidvania/Runtime/Game/Harrier.cs` and `Assets/PixelMetroidvania/Runtime/Game/Captain.cs`.
- The numbers and frames of the three fighters live in `Samurai.asset`, `SpearMonk.asset` and `AxeRaider.asset` in `Assets/PixelMetroidvania/Data`.

## Damage the hero deals

| Attack | Damage |
|---|---|
| Sword hit (first and second hit of the combo) | 1 |
| Third hit of the combo | 2 |
| Down slam (Strike relic), to every enemy within 2.6 tiles of the landing | 2 |
| A Spitter bolt sent back with the sword | 2 |

## Enemies

Touching an enemy costs the hero one heart; with the three fighters (Samurai, Spear Monk, Axe Raider) only the weapon hurts. Every enemy flinches when a hit lands. Enemies come back each time the hero enters their room.

| Brush | Object kind | Health (hits) | Behaviour |
|---|---|---|---|
| Crawler | `Crawler` | 3 | Walks along the floor and turns at walls and ledges. |
| Flyer | `Flyer` | 2 | Hovers in place and drifts toward the hero when the hero comes within 9 tiles. |
| Brute | `Brute` | 6 | Patrols, then lowers its horns and charges when the hero is level with it. |
| Spitter | `Spitter` | 3 | Stands still and spits a bolt along a clear line at a hero within 11 tiles across and 4 tiles up or down. A sword hit sends the bolt back at the enemies. |
| Shield | `ShieldKnight` | 6 | Blocks hits from the side it faces and answers with a shield bash. Hit it from behind, or from above with the down slam. |
| Archer | `BoneArcher` | 3 | Keeps its distance. It draws for 0.7 seconds, then shoots an arrow in an arc that lands on the hero, from up to 13 tiles away. It backs off when the hero comes within 3.5 tiles. Guard stops an arrow; a parry sends it back. |
| Wisp | `LanternWisp` | 2 | Floats through walls toward a hero within 14 tiles. Close up it flares for half a second, then dashes at the hero. A hit scatters it for 1.3 seconds: it neither hurts nor takes hits until it gathers again. |
| Leaper | `BogLeaper` | 4 | Lurks low. When the hero comes within 7 tiles it coils for a moment, then springs in an arc at the hero. After it lands it sits stunned for 0.9 seconds: that is the time to hit it. |
| Samurai | `Samurai` | 7 | Duels at sword's length with a cut, two cuts in a row, or a slow overhead. After three hits in a row it answers at once, so strike, then step away or parry. |
| Spear monk | `SpearMonk` | 5 | Keeps the length of its spear between itself and the hero, thrusts from out of reach and sweeps up close. After two hits in a row it leaps back. |
| Raider | `AxeRaider` | 8 | Runs straight in and never gives ground. Its leaping spin and its ground breaker go on even when it is hit; the ground breaker costs two hearts. |

## Gate Warden (Boss)

| Item | Value |
|---|---|
| Object kind | `Warden` |
| Health | 30 hits |
| Size | About 3.8 tiles wide and 8.2 tiles tall |
| Phase one | Walks at the hero, then raises its hammer and slams it down (2 damage, one shockwave along the floor). Every third attack, or when the hero is more than 6.6 tiles away, it leaps onto the hero's position instead. |
| Phase two | Starts at half health (15 hits left) with a stagger. It moves 1.45 times faster, each slam sends two waves and each landing sends two waves. |
| Touch damage | Only while it walks or comes down from a leap; standing still, the hero slips past it. |
| Floor | A floor-only boss: it falls through one-way ledges. |

## Cinder Harrier (Boss 2)

| Item | Value |
|---|---|
| Object kind | `Harrier` |
| Health | 20 hits |
| Phase one | Hovers about 5 tiles above the floor over the hero, then alternates a dive at the hero's feet (2 damage) and a volley of 3 bolts in a fan. After a dive its beak sticks in the floor for 1.3 seconds. |
| Phase two | Starts at half health (10 hits left) with a stagger. It hovers for a shorter time and attacks in the order dive, sweep, volley. The sweep crosses the room 1.6 tiles above the floor; a volley has 5 bolts. |
| Touch damage | Its body hurts while it hovers, dives and sweeps. Wind-ups, the stuck beak, the rise and the stagger are safe. |

## Banner Captain (Boss 3)

| Item | Value |
|---|---|
| Object kind | `Captain` |
| Health | 40 hits |
| Phase one | Attacks in the order cuts, dash, overhead. The cuts are three in a row, with a late third one. The dash crosses the room. The overhead sends one wave along the floor. When the hero stays far away for 3 seconds, it dashes. |
| Phase two | Starts at half health (20 hits left): it plants its banner and its blade catches fire. It is 1.2 times faster, dashes twice, and each overhead sends a wave both ways. |
| Opening | Parry the third cut and it drops to one knee for 1.8 seconds. |
| Touch damage | None: only its blade, its dash and its waves hurt. |

## Boss room sealing

1. A boss sleeps until the fight starts.
2. The fight starts when the hero stands on the ground more than 4 tiles inside the room from its left and right edges, and within a screen and a half of the boss. A sword hit also wakes the boss.
3. Every open doorway of the room closes, the boss name appears with `THE DOORS SLAM SHUT`, and the boss music plays (`Assets/PixelMetroidvania/Audio/Music/boss.ogg`, the Cinder Harrier has its own, `harrier.ogg`).
4. A boss bar shows the boss health while it fights.
5. When the boss falls, the doors open and `GATE WARDEN FALLS` / `THE WAY IS OPEN` appears (with the boss's own name). When the last boss of a world with two or more bosses falls, `EVERY GUARDIAN HAS FALLEN` appears with the completion line.
6. The win is written to the save at once, so a beaten boss stays beaten even if the hero falls before the next save stone. If the hero falls during the fight, the boss is back at full health.

## Placement tips

- Place a ground enemy on the tile just above the floor. An object placed on rock turns that tile into back wall so the object has room.
- Give a Brute a long, flat floor for its charge.
- Place a Spitter where the hero comes into a clear line of sight, not behind a wall.
- Give an Archer a ledge or a far end of the room, so the hero has to cross open ground under its arrows.
- A Wisp passes through rock, so it can guard a shaft or a narrow climb.
- Give a Leaper a floor with room in front of it to land.
- Give the Gate Warden a floor at least 20 tiles wide and at least 10 tiles of open height; a two-screen room works well (the sample's Warden Arena is 2x1 screens).
- Give the Cinder Harrier open air: it hovers about 5 tiles above the floor and sweeps the full width of the room.
- Give the Banner Captain a flat floor two screens wide: its dash covers up to 18 tiles.
- Give a Samurai, a Spear Monk or an Axe Raider about 10 tiles of flat floor, and start with one alone before you mix them.
- Leave room near a doorway outside the 4-tile margin, so the hero enters before the doors close.
- A boss room without a Player Start or save stone starts a play test by the wall away from the boss.
- A world without a boss gets the warning `There is no boss.`

## Workflow

1. Open the **Room** page and select a room.
2. Pick an enemy in the **Enemies** group and click the tile just above the floor.
3. For a boss room, make the room wide on the **Map** page, then pick **Boss**, **Boss 2** or **Boss 3** in the **Bosses** group and click the floor.
4. Open the **Enemies** page to see how many of each kind the world holds; press **Show** to jump to the next room with one.
5. Press **▶ Fight** on a boss card to play test its room with the abilities and hearts set on the Play Test page.

## Figure

![A boss fight in the game](../../assets/world-enemies.png)
A boss fight in the game.

## Check your result

- The Enemies page counts each kind you placed.
- **▶ Fight** starts the boss room, and the doors close once the hero walks in.
- The Problems list shows no `is buried in rock` warning for an enemy.

## Related pages

- [Enemies](../studio/enemies.md)
- [Room](../studio/room.md)
- [Boss numbers](../extending/boss-numbers.md)
- [Adding an enemy](../extending/new-enemy.md)
- [Rooms and doorways](rooms-and-doorways.md)
- [Tiles and objects](../reference/tiles-and-objects.md)
