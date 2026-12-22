# Hero feel

The hero's movement, attacks, mana, skills, enemy drops and damage come from one asset of numbers, `FeelSettings`. This page lists every group and field, its unit and its shipped value, so you can tune the hero without code.

## What you need

- The kit imported and the sample scene working (see [Installation](../getting-started/installation.md)).
- The scene `Assets/PixelMetroidvania/Scenes/SampleGame.unity` open, so you can press Play after each change.

## Where it is

- Asset: `Assets/PixelMetroidvania/Data/FeelSettings.asset`.
- The game reads it from the **Feel** field of the game object `Pixel Metroidvania Game` in the sample scene.
- Code: `Runtime/Data/FeelSettings.cs`.

Units are tiles (one tile is 16 pixels) and seconds. Speeds are tiles per second, accelerations are tiles per second per second. A "share" is a fraction from 0 to 1, and a "multiplier" scales another value.

## Fields

### Run

| Field | Shipped value | What it does |
| --- | --- | --- |
| Run Speed | 10 | Top running speed (tiles/s). |
| Ground Accel | 140 | Acceleration on the ground. |
| Ground Decel | 170 | Braking on the ground when no direction is held. |
| Air Accel | 95 | Acceleration in the air. |
| Air Decel | 60 | Braking in the air. |
| Turn Boost | 1.6 | Multiplier on acceleration while pushing against the current direction. |

### Jump

| Field | Shipped value | What it does |
| --- | --- | --- |
| Jump Height | 5.6 | Height of a full jump (tiles). |
| Time To Apex | 0.46 | Seconds from take-off to the top of a full jump. |
| Fall Gravity | 1.35 | Gravity multiplier while falling, for quicker landings. |
| Jump Cut | 0.42 | Share of upward speed kept when jump is released early. This gives the variable jump height. |
| Apex Threshold | 3.5 | Below this vertical speed near the top of a jump, gravity is reduced while jump is held (tiles/s). |
| Apex Gravity | 0.45 | Gravity multiplier in that float near the top. |
| Max Fall | 18 | Top fall speed (tiles/s). |
| Coyote Time | 0.1 | Seconds after leaving a ledge when a jump still counts. |
| Jump Buffer | 0.12 | Seconds a jump press is remembered before landing. |
| Corner Correction | 0.35 | Tiles the hero is nudged past a ceiling corner when a jump clips it. |

### Dash

| Field | Shipped value | What it does |
| --- | --- | --- |
| Dash Speed | 27 | Speed of the dash (tiles/s). |
| Dash Time | 0.16 | Length of the dash (seconds). |
| Dash Cooldown | 0.25 | Seconds before the next dash. |
| Dash Carry | 0.45 | Share of the dash speed kept when the dash ends. |

### Attack

| Field | Shipped value | What it does |
| --- | --- | --- |
| Combo Window | 0.28 | Seconds in which the next press continues the combo. |
| Attack Lunge | 3 | Forward push of a swing on the ground (tiles/s). The second and third hits push further. |
| Attack Damage | 1 | Damage of one sword hit before sword shards. The third hit of the combo deals double. |
| Hit Stop | 0.06 | Freeze on a normal hit (seconds). |
| Finisher Hit Stop | 0.11 | Freeze on the third hit of the combo (seconds). |
| Number Every Hit | off | Show a damage number over the enemy for every hit. Off: only the third hit of the combo and the down strike show one. |
| Enemy Knockback | 7 | Knockback given to enemies. The finisher and the down slam push harder. |
| Recoil | 4 | Push back on the hero after a hit on the ground (tiles/s). |
| Up Slash | on | Up + Attack swings over the head, on the ground and in the air. |
| Shard Damage | 1 | Extra sword damage per sword shard picked up. |

### Mana

| Field | Shipped value | What it does |
| --- | --- | --- |
| Max Mana | 6 | Mana pips a new game has room for. |
| Mana Per Vessel | 2 | Pips each mana vessel adds. |
| Mana Per Hit | 1 | Mana gained per sword hit on an enemy, and per enemy hit by a down slam. |
| Mana Per Finisher | 2 | Mana gained by the third hit of the combo. |
| Mana Per Orb | 1 | Mana a mana orb gives back. |

### Heal

| Field | Shipped value | What it does |
| --- | --- | --- |
| Heal Time | 0.8 | Seconds the heal key is held for one heal. A hit stops it. |
| Heal Cost | 3 | Mana spent per heal. |
| Heal Amount | 1 | Hearts given back per heal. |

### Spirit Bolt

| Field | Shipped value | What it does |
| --- | --- | --- |
| Bolt Cost | 2 | Mana spent per bolt. |
| Bolt Damage | 2 | Damage of one bolt. |
| Bolt Speed | 18 | Speed of the bolt (tiles/s). |
| Bolt Life | 0.9 | Seconds the bolt flies before it fades. |
| Bolt Cooldown | 0.3 | Shortest time between two bolts (seconds). |

### Drops

| Field | Shipped value | What it does |
| --- | --- | --- |
| Mana Orbs Per Kill | 2 | Mana orbs an enemy drops when its kind is not in the **Drops** list. |
| Health Orb Chance | 0.2 | Chance (0 to 1) of a health orb for a kind not in the **Drops** list. |
| Drops | 8 entries | One entry per enemy kind: **Kind**, **Mana Orbs** and **Health Chance**. Shipped: Crawler 1 and 0.15, Flyer 1 and 0.15, Spitter 2 and 0.2, Brute 3 and 0.35, Shield Knight 3 and 0.35, Samurai 3 and 0.35, Spear Monk 3 and 0.25, Axe Raider 3 and 0.4. |
| Secret Wall Hits | 3 | Sword hits a secret wall takes before it breaks. |

Bosses do not use this group: they always drop 6 mana orbs and a health orb. The **Drops** card on the Studio's Enemies page edits the same list, and the **Skills and upgrades** card on the Settings page edits the Mana, Heal and Spirit Bolt groups. See [Skills, mana and upgrades](../world/skills-and-upgrades.md).

### Damage

| Field | Shipped value | What it does |
| --- | --- | --- |
| Max Health | 5 | Starting hearts of a new game. |
| Hurt Stop | 0.09 | Freeze when the hero is hit (seconds). |
| Invulnerable | 1 | Seconds of invulnerability after a hit. |
| Hurt Stun | 0.25 | Seconds without control after a hit. |
| Hurt Knockback | (8, 9) | Sideways and upward push when hit (tiles/s). |

### Abilities

| Field | Shipped value | What it does |
| --- | --- | --- |
| Double Jump Factor | 0.9 | Second jump in the air, as a share of the ground jump speed. |
| Wall Slide Speed | 4.5 | Fastest fall while sliding down a wall (tiles/s). |
| Wall Jump Push | 12 | Sideways push of a wall jump (tiles/s). |
| Wall Jump Lock | 0.14 | Seconds of reduced steering after a wall jump. |
| Slam Speed | 32 | Fall speed of the down slam (tiles/s). |
| Slam Damage | 2 | Damage of the down slam. |
| Slam Radius | 2.6 | Reach of the down slam (tiles). |

## Jump as height and time

You set the jump as a height and a duration. The asset turns them into forces itself:

- `Gravity` = 2 × Jump Height ÷ Time To Apex².
- `JumpSpeed` = 2 × Jump Height ÷ Time To Apex.

With the shipped values this gives a gravity of about 80.8 tiles/s² and a launch speed of about 26.7 tiles/s. A higher jump keeps the same rise time, and a shorter Time To Apex gives a snappier jump of the same height.

Two more rules:

- A heart vessel adds one heart to the save during play, so a playthrough ends with more hearts than **Max Health**. In the same way, each mana vessel adds **Mana Per Vessel** to **Max Mana**.
- The hit stop fields only apply while **HIT STOP** is ON in the game's settings menu.

## Workflow

1. In the Project window, select `Assets/PixelMetroidvania/Data/FeelSettings.asset`.
2. Change a value in the Inspector. Hover a field to read its tooltip.
3. Press Play. The game reads the new value directly; no code and no rebuild are needed.
4. To keep a second tuning, choose **Assets > Create > Pixel Metroidvania Maker > Feel Settings**, change the new asset, and drag it onto the **Feel** field of `Pixel Metroidvania Game`.

## Figure

![FeelSettings asset in the Inspector](../../assets/extend-feel.png)
The `FeelSettings` asset in the Inspector, with its ten groups: Run to Attack on the left, and Mana to Abilities further down the list on the right.

## Check your result

1. Set **Jump Height** to 7 and press Play.
2. Jump next to a wall in the first room: the hero clears more of the wall than before.
3. Set the value back to 5.6 when you are done.

## Related pages

- [Controls](../getting-started/controls.md)
- [Rooms and doorways](../world/rooms-and-doorways.md) (jump reach for room layout)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Skills, mana and upgrades](../world/skills-and-upgrades.md)
- [Menus and assets](../reference/menus.md)
