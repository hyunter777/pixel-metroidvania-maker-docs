# Skills, mana and upgrades

The hero's sword fills a mana bar, and mana pays for the heal and the Spirit Bolt. Enemies drop orbs, and sword shards and mana vessels make the hero stronger. This page explains each one with its default numbers.

## What you need

- A world open in the Studio. For the Spirit Bolt and rune seals, see also [Abilities and gates](abilities-and-gates.md).

## Where it is

- Numbers: `Assets/PixelMetroidvania/Data/FeelSettings.asset` (groups Attack, Mana, Heal, Spirit Bolt and Drops), also on the [Settings](../studio/settings.md) page under **Skills and upgrades**.
- Enemy drops: the [Enemies](../studio/enemies.md) page, a **Drops** row under each enemy card.
- Sword shards and mana vessels: the [Room](../studio/room.md) page, palette group **Objects**. The Bolt relic is in group **Relics**.
- Code: `Assets/PixelMetroidvania/Runtime/Game/GameSkills.cs`, `Assets/PixelMetroidvania/Runtime/Game/Player.cs` and `Assets/PixelMetroidvania/Runtime/Data/DropTable.cs`.

## Up slash

Hold Up and press Attack, on the ground or in the air. The hero swings the sword in an arc over the head.

- It deals the normal sword damage and gains mana like any sword hit.
- It strikes enemies above the hero, secret walls in the ceiling and shortcut doors in the ceiling.
- Holding Down at the same time gives no up slash.
- **Up Slash** in `FeelSettings` turns it on or off (on).

## Mana

Mana shows as a row of pips under the hearts.

| Item | Default | Field |
|---|---|---|
| Mana room at the start | 6 | **Max Mana** |
| More room per mana vessel | 2 | **Mana Per Vessel** |
| Gained per sword hit on an enemy | 1 | **Mana Per Hit** |
| Gained by the third hit of the combo | 2 | **Mana Per Finisher** |
| Gained per enemy hit by a down slam | 1 | **Mana Per Hit** |
| Gained per mana orb | 1 | **Mana Per Orb** |

- A new game starts with no mana.
- A hit the Shield Knight blocks gains nothing. Spirit Bolt hits gain nothing either.
- New pips light up for a moment. When there is not enough mana for a skill, a dull click sounds and the row flashes red.
- A save stone saves the mana with the game. It does not refill it.
- Taking the Bolt relic or a mana vessel fills the mana.

## Heal

Hold the heal key on the ground. The hero crouches while a light gathers, then turns mana into a heart.

| Item | Default | Field |
|---|---|---|
| Hold time for one heal | 0.8 seconds | **Heal Time** |
| Mana spent | 3 | **Heal Cost** |
| Hearts given back | 1 | **Heal Amount** |

- The heal starts only when the hero is hurt and has enough mana. Hurt but short of mana, the press gives the click and the red flash.
- Still holding after a heal starts the next one, as long as the hero is hurt and has the mana.
- These stop the heal before it ends, with no mana spent: a hit, leaving the ground, letting go of the key, or pressing Jump, Dash, Attack or the skill key. An attack or a cast pressed during the heal comes out at once.
- Attack goes before the heal: holding the heal key never swallows a swing.

## Spirit Bolt

The Spirit Bolt is the fifth ability (`Bolt`). The **Bolt relic** grants it, with the message `SPIRIT BOLT UNLOCKED`. Press the skill key to cast it.

| Item | Default | Field |
|---|---|---|
| Mana spent | 2 | **Bolt Cost** |
| Damage | 2 | **Bolt Damage** |
| Speed | 18 tiles per second | **Bolt Speed** |
| Flight time | 0.9 seconds | **Bolt Life** |
| Shortest time between two bolts | 0.3 seconds | **Bolt Cooldown** |

- The bolt flies level, in the direction the hero faces. With the defaults it reaches about 16 tiles.
- It hurts the first enemy it meets and stops at rock and at any gate. A Shield Knight blocks it as it blocks the sword.
- It breaks a rune seal. A boss room's seal stays shut.
- Casting gives the hero a small push back, and a short hang in the air.

### Rune seals

A rune seal is the gate the Spirit Bolt opens. On the Map page it is the **Rune gate**. Because the bolt flies level, a rune seal goes only in a side doorway. The **Link / Gate** cycle offers it only there, and a rune seal in a floor or ceiling doorway is an error on the Check page. See [Abilities and gates](abilities-and-gates.md).

## Enemy drops

A beaten enemy leaves mana orbs and, by chance, a health orb.

| Enemy | Mana orbs | Health orb chance |
|---|---|---|
| Crawler | 1 | 15% |
| Flyer | 1 | 15% |
| Spitter | 2 | 20% |
| Brute | 3 | 35% |
| Shield Knight | 3 | 35% |
| Samurai | 3 | 35% |
| Spear Monk | 3 | 25% |
| Axe Raider | 3 | 40% |
| Gate Warden, Cinder Harrier, Banner Captain | 6 | Always |

- These are the shipped values of the **Drops** list in `FeelSettings` (`DropTable.Defaults`). A kind not in the list uses **Mana Orbs Per Kill** (2) and **Health Orb Chance** (0.2).
- The boss drop is fixed: 6 mana orbs and a health orb (`DropTable.BossManaOrbs`).
- The orbs pop out, settle, and fly to the hero within 3.5 tiles. An orb left alone blinks and is gone after 9 seconds.
- A mana orb gives 1 mana. A health orb gives 1 heart back.
- The health orb roll has no randomness. The same enemy at the same kill count always drops the same, so a replay plays out the same way.

Change the drops of each enemy on the Enemies page: **Mana orbs** from 0 to 6 and **Health orb** from 0% to 100%. The change is saved in `FeelSettings` at once and applies to every world in the project.

## Sword shards and mana vessels

Both are upgrades: the hero walks into one to take it, once per save, like a heart vessel.

| Upgrade | Brush | Effect | Message |
|---|---|---|---|
| Sword shard | Sword shard (Objects) | Sword damage +1 (**Shard Damage**) | `SWORD SHARD` / `SWORD DAMAGE UP  - n PER HIT` |
| Mana vessel | Mana vessel (Objects) | Mana room +2 (**Mana Per Vessel**), and the mana is filled | `MANA VESSEL` / `MAX MANA UP  - MANA FILLED` |

- A sword hit deals **Attack Damage** (1) plus **Shard Damage** for each shard. The third hit of the combo deals double.
- The Studio gives each one a save id when it is placed: `shard_<room id>` and `vessel_<room id>`.
- Like relics and heart vessels, they count in the save file from the next save stone on.
- Each one counts as an upgrade in the completion percentage, worth 2 points. See [Save stones, hearts and relics](pickups.md#completion).

## Workflow

1. On the **Room** page, place a **Bolt relic** in a room the hero reaches without it.
2. On the **Map** page, click a side doorway with **Link / Gate** until it reads **Rune gate**.
3. Place a **Sword shard** or **Mana vessel** behind the rune seal.
4. On the **Enemies** page, set the drops of each enemy.
5. On the **Play Test** page, tick **Spirit bolt** and press **▶ Play Test Room** to test the seal.

## Check your result

- The Check page counts the rune seals, sword shards and mana vessels, and the route line lists `Bolt`.
- In a play test, sword hits fill the mana row, holding the heal key restores a heart, and the bolt breaks the rune seal.

## Related pages

- [Abilities and gates](abilities-and-gates.md)
- [Secrets, shortcuts and the ending](secrets-and-ending.md)
- [Controls](../getting-started/controls.md)
- [Hero feel](../extending/feel.md)
- [Enemies](../studio/enemies.md)
