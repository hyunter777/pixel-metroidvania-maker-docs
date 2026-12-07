# Enemies

The Enemies page lists every enemy kind and both bosses with what they do and where they are in the world. For an enemy you set what it drops. For a boss you start a fight at once and change the boss numbers.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Enemies** (key `3`).

## The list

The left column lists the eight enemies (Crawler, Flyer, Brute, Spitter, Shield Knight, Bone Archer, Lantern Wisp, Bog Leaper) and the two bosses. Each row shows the health (`HP 3`) or **Boss**, and how many are placed. Type in the box above the list to find one by name. Click a row to see it on the right.

## An enemy

| Part | What it shows |
|---|---|
| Title line | The name, its health in hits of the hero's sword, and that touching it costs a heart |
| **Show** | Opens the next room that holds this enemy on the Room page and picks it. Press again for the next one (**Show 1/6**, **Show 2/6** …) |
| **Look and behaviour** | The enemy as the game shows it, how it moves and attacks, and how many are placed in which rooms, or **Not in this world yet** |

## Drops

The **Drops** card of an enemy:

| Slider | What it sets |
|---|---|
| **Mana orbs** | Mana orbs the enemy leaves when it is beaten, 0 to 6 |
| **Health orb %** | The chance that it also leaves a health orb, 0% to 100% |
| **Gold** | Gold the enemy drops, 0 to 40. The line under it shows what an elite of that kind drops |

Coins drop only in a world with a gear list; see [Combat and gear](../world/combat-and-gear.md#gold).

A change is saved in `Assets/PixelMetroidvania/Data/FeelSettings.asset` at once and applies to every world in the project. The shipped values are listed in [Skills, mana and upgrades](../world/skills-and-upgrades.md#enemy-drops).

## A boss

The Gate Warden and the Cinder Harrier carry a **Boss** badge. The title line ends with `drops 6 mana orbs and a health orb`: a boss always leaves the same.

| Part | What it does |
|---|---|
| **Show** | Opens the boss room and picks the boss |
| **▶ Fight** | Play tests the boss room at once with the abilities and hearts set on the [Play Test](play-test.md) page. The hero appears on the floor away from the boss |
| **Numbers** | Every field of the boss asset (`Assets/PixelMetroidvania/Data/WardenBoss.asset` or `HarrierBoss.asset`): health, speed, attacks and phases. Changes are undoable and used by the next play test |

## Workflow

1. Open **Enemies**.
2. Click **Gate Warden** in the list and change **Max Health** on the **Numbers** card.
3. Press **▶ Fight**. The fight starts with the new health.
4. Stop Play Mode and set the number back, or keep it.

## Figure

![The Enemies page with the Crawler picked: its look, where it is placed and its drops.](../../assets/studio-enemies.png)

The Enemies page of the sample world with the Crawler picked.

## Check your result

**▶ Fight** starts Play Mode in the boss room, and the boss health bar matches the number you set.

## Related pages

- [Enemies and bosses](../world/enemies-and-bosses.md)
- [Boss numbers](../extending/boss-numbers.md)
- [Play Test](play-test.md)
- [Skills, mana and upgrades](../world/skills-and-upgrades.md)
- [Gear](gear.md)
