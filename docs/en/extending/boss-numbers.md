# Boss numbers

Each boss reads its health, speed, timings and attacks from a data asset. This page lists the groups of both boss assets and shows how to change them from the Inspector or from the Studio's Enemies page.

## What you need

- The sample scene `Assets/PixelMetroidvania/Scenes/SampleGame.unity` and the Studio (**Tools > Pixel Metroidvania Maker > Studio**).
- A world with a boss in it, if you want to try the fight right away. The sample world has both bosses.

## Where it is

| Boss | Asset | Game object field | Code |
| --- | --- | --- | --- |
| Gate Warden | `Assets/PixelMetroidvania/Data/WardenBoss.asset` | **Boss Data** | `Runtime/Data/BossData.cs` |
| Cinder Harrier | `Assets/PixelMetroidvania/Data/HarrierBoss.asset` | **Harrier Data** | `Runtime/Data/HarrierData.cs` |

Both fields sit on the game object `Pixel Metroidvania Game` in the sample scene. A boss whose field is empty uses the built-in numbers in the code, so the game always runs.

In the Studio, open the **Enemies** page. Each boss card has a **Numbers** fold-out that shows every field of the boss asset with its heading and tooltip. It edits the same asset as the Inspector, changes can be undone, and the next play test uses them. **▶ Fight** on the card starts a play test in that boss's room, with the abilities and hearts set on the Play Test page.

Units are tiles (16 pixels) and seconds.

## Gate Warden groups

| Group | Fields | Shipped values |
| --- | --- | --- |
| Name | Display Name: the text on the boss health bar. | GATE WARDEN |
| Body | Half Width and Height of the hitbox. | 1.9, 8.2 |
| Combat | Max Health, Contact Damage, Knockback Scale (share of a normal knockback it takes; 0 means hits do not push it back). | 30, 1, 0 |
| Walk | Walk Speed, Idle Time before walking, Walk Time (longest walk before an attack), Attack Range. | 5, 0.5, 0.9, 4.4 |
| Attack Choice | Leap Range (past this distance it always leaps), Leap Every (one attack in this many is a leap instead of a slam, 1 to 8). | 6.6, 3 |
| Slam | Windup Time, Windup Shake After, Slam Reach (where the hammer lands), Slam Hit Reach, Slam Hit Width, Slam Hit Height, Slam Damage, Slam Waves, Slam Waves Phase 2, Slam Recovery. | 0.8, 0.35, 4.8, 2.9, 7.2, 4, 2, 1, 2, 0.55 |
| Leap | Leap Time, Leap Max Speed, Leap Jump Speed, Land Min Time (time on the ground before it counts as landed), Land Waves, Land Waves Phase 2, Land Recovery. | 0.9, 14, 20, 0.15, 0, 2, 0.5 |
| Stagger | Wake Delay (still after waking up), Stagger Time (stun when the second phase starts). | 0.6, 0.9 |
| Second Phase | Enrage Fraction (share of health where the second phase starts, 0.05 to 0.95), Enrage Speed Up (wind-up, recovery and idle times are divided by it, walk speed is multiplied by it). | 0.5, 1.45 |

Shockwave counts go from 0 to 6.

## Cinder Harrier groups

| Group | Fields | Shipped values |
| --- | --- | --- |
| Name | Display Name: the text on the boss health bar. | CINDER HARRIER |
| Body | Half Width and Height of the hitbox. | 1.3, 2 |
| Combat | Max Health, Contact Damage (while it hovers and sweeps; the dive uses Dive Damage), Enrage Fraction (share of health for the second phase). | 20, 1, 0.5 |
| Sleep | Wake Delay: seconds from waking up to the first move. | 0.6 |
| Hover | Hover Height above the floor, Hover Speed, Hover Bob, Hover Time (pause between attacks), Enrage Hover Scale (that pause is multiplied by it in the second phase, 0.2 to 1). | 5, 3.5, 0.3, 1.4, 0.7 |
| Dive | Dive Windup, Dive Speed, Dive Damage, Stuck Time (beak in the floor, the window to hit back), Rise Speed. | 0.6, 14, 2, 1.3, 4 |
| Volley | Volley Windup, Volley Count, Volley Count Phase 2 (1 to 9 bolts), Volley Spread (fan width in degrees), Bolt Speed. | 0.5, 3, 5, 50, 7 |
| Sweep (second phase) | Sweep Windup, Sweep Height, Sweep Speed. | 0.5, 1.6, 11 |
| Stagger | Stagger Time: seconds it hangs still when the second phase starts. | 0.8 |

## Attack order

The attack order is part of each boss's code, not a number:

- The Harrier alternates dive and volley. In the second phase it puts a sweep between them: dive, sweep, volley.
- The Warden picks a slam or a leap from **Attack Choice**, and its second phase starts at **Enrage Fraction**.

## Workflow

1. Open **Tools > Pixel Metroidvania Maker > Studio** and pick the **Enemies** page.
2. Under the Gate Warden card, open **Numbers (health, speed, attacks…)**.
3. Change **Max Health** from 30 to 20.
4. Press **▶ Fight** on the Gate Warden card. The Studio saves the world, opens the game scene and starts the fight in the Warden's room.
5. Stop Play Mode when you are done, and set the value back if you want the shipped fight.

To give another world its own boss tuning, choose **Assets > Create > Pixel Metroidvania Maker > Boss Data** or **Harrier Data**, change the new asset, and drag it onto the **Boss Data** or **Harrier Data** field of `Pixel Metroidvania Game`. The Numbers fold-out on the Enemies page always edits `WardenBoss.asset` and `HarrierBoss.asset`; edit any other boss asset in the Inspector.

## Figure

![Boss Numbers fold-out on the Enemies page](../../assets/extend-boss.png)
The Numbers fold-out under a boss card on the Studio's Enemies page.

## Check your result

1. After the workflow above, the Enemies page card reads "Health 20 hits".
2. In the fight, the boss health bar empties in fewer hits than before.

## Related pages

- [Enemies page](../studio/enemies.md)
- [Enemies and bosses](../world/enemies-and-bosses.md)
- [Play Test page](../studio/play-test.md)
- [Adding an enemy](new-enemy.md)
