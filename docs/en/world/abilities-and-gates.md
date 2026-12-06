# Abilities and gates

The hero finds five abilities, each granted by a relic, and each ability opens one kind of gate. This page lists the abilities, their relics and gates, which doorways take which gate, and how the route check follows them.

## What you need

- A world with at least two linked rooms. See [Rooms and doorways](rooms-and-doorways.md).
- The relic for each gate kind you use, placed in a room the hero reaches before that gate.

## Where it is

- Relics are placed on the [Room](../studio/room.md) page, palette group **Relics**.
- Gates are set on the [Map](../studio/map.md) page with the **Link / Gate** tool.
- The route line and gate problems are on the [Check](../studio/check.md) page.
- Code: `Assets/PixelMetroidvania/Runtime/Data/Abilities.cs` (the `Ability` enum, relic kinds, names and save ids).

## Abilities and relics

| Ability (`Ability`) | Relic brush | Object kind | Name in problem messages | Message on pickup | What the hero gains |
|---|---|---|---|---|---|
| `Dash` | Dash relic | `DashRelic` | Dash | DASH UNLOCKED | A fast dash (Dash button): 27 tiles per second for 0.16 seconds, once on the ground and once in the air. The hero takes no damage while dashing. |
| `DoubleJump` | Air relic | `DoubleJumpRelic` | Double Jump | WIND STEP UNLOCKED | A second jump in the air at 90% of the ground jump speed. |
| `WallJump` | Claw relic | `WallJumpRelic` | Wall Jump | CLIMBING CLAWS UNLOCKED | Hold toward a wall while falling to slide down it, press Jump to kick off. Touching a wall restores the air dash and the double jump. |
| `Slam` | Strike relic | `SlamRelic` | Down Slam | DOWN STRIKE UNLOCKED | Down + Attack in the air: a short hop, then a plunge that deals 2 damage to every enemy within 2.6 tiles of the landing. |
| `Bolt` | Bolt relic | `BoltRelic` | Spirit Bolt | SPIRIT BOLT UNLOCKED | The skill key casts a bolt that flies level for 2 mana and deals 2 damage. Taking the relic fills the mana. See [Skills, mana and upgrades](skills-and-upgrades.md). |

The relic names Dash, Air, Claw, Strike and Bolt are the names on the Studio palette and the map legend. A world holds one relic per ability; a second relic of the same ability does nothing.

## Gate kinds

| Gate on the map | Opened by | In the game | How it opens |
|---|---|---|---|
| Doorway | Nothing | Open passage | Always open. |
| Dash gate | Dash | Crystal wall | The hero dashes into it from the side and breaks it. |
| Air gate | Double Jump | Wind seal | It fades when the hero touches it with the double jump. |
| Claw gate | Wall Jump | Thorn seal | It fades when the hero touches it with the wall jump. |
| Strike gate | Down Slam | Cracked floor | The hero lands a down slam on it and breaks it. |
| Rune gate | Spirit Bolt | Rune seal | A Spirit Bolt that hits it breaks it. |
| Shortcut | Nothing | Shortcut door | The hero strikes it from the side it opens from. See [Secrets, shortcuts and the ending](secrets-and-ending.md). |

An opened gate is stored in the save by its doorway, so it stays open after the next save stone. The game shows a coloured light at each closed gate, and the map screen shows closed gates as violet bars.

## Which doorways take which gate

Each click with **Link / Gate** on the same border moves the doorway one step along this cycle.

| Doorway direction | Cycle |
|---|---|
| Side doorway (rooms side by side) | Doorway → Dash → Air → Claw → Rune → shortcut door opening from the left → shortcut door opening from the right → removed |
| Floor/ceiling doorway (rooms stacked) | Doorway → Dash → Air → Claw → Strike → shortcut door opening from the room below → shortcut door opening from the room above → removed |

- The Strike gate exists only in floor/ceiling doorways. A cracked floor in a side doorway is an error on the Check page.
- The Rune gate exists only in side doorways, because the Spirit Bolt flies level. A rune seal in a floor or ceiling doorway is an error on the Check page.
- The dash breaks a crystal wall it runs into from the side, so a Dash gate belongs in a side doorway.
- Air and Claw gates open on touch and work in both directions.

On the map, each doorway marker has its own colour: Doorway pale grey, Dash violet, Air light blue, Claw green, Strike orange, Rune rose, Shortcut gold. When the map is zoomed in, a gate marker carries the first letter of its name (D, A, C, S, R), and a shortcut door carries a two-way arrow (⇄) with a bright bar on the side it opens from.

## Route check

The Studio walks the world the way a new game does. It starts in the room that holds the Player Start, passes every open doorway, passes a shortcut door only from the side it opens from, picks up each relic in a room it reaches, and then passes the gates that relic opens. It repeats until nothing new opens.

The result is the route line at the bottom of the Studio and on the Check page, for example:

`Route: 29/29 rooms, 5 abilities: Dash > DoubleJump > WallJump > Slam > Bolt`

| Part | Meaning |
|---|---|
| `29/29 rooms` | Rooms a new game reaches, out of all rooms |
| `5 abilities` | Relics found on the way (`1 ability`, or `no abilities`) |
| `Dash > DoubleJump > ...` | The order the abilities are found |

The route check uses room links only. It does not test jumps inside a room, so play test each gated path.

Problems the gate rules report (the full list is in [Problems list](../reference/problems.md)):

| Message | Level |
|---|---|
| `Room '...' is behind a X gate, but the X relic is out of reach before it.` | Error |
| `A X gate has no X relic anywhere in the world.` | Warning |
| `There are two X relics; the second does nothing.` | Warning |
| `Room '...' has no doorway path from the start room.` | Warning |
| `A rune seal sits in a floor or ceiling doorway; a spirit bolt flies level and can never reach it. Use a side doorway.` | Error |
| `A cracked floor sits in a side doorway; a strike only breaks floors. Use a floor or ceiling doorway.` | Error |
| `A doorway has both an ability gate and a shortcut door; the door only shows once the gate is open.` | Warning |

## Workflow

1. On the **Room** page, place the relic (for example **Dash relic**) in a room the hero reaches without that ability.
2. On the **Map** page, pick **Link / Gate**.
3. Click the border between two rooms until the marker shows the gate you want (for example Dash gate).
4. Open the **Check** page and read the route line: the ability appears in the order and every room is counted.
5. On the **Play Test** page, tick the ability under **Abilities the hero has** and press **▶ Play Test Room** to test the room behind the gate.
6. Press **▶ Play from Start** to test the full path without abilities.

## Figure

![Doorway colours on the Map page and a gate in the game](../../assets/world-gates.png)
Doorway colours on the Map page and a crystal wall in the game.

## Check your result

- The route line counts every room and lists every ability you placed.
- The Problems list shows no gate error.
- In a play test, the gate stays closed without the ability and opens with it.

## Related pages

- [Map](../studio/map.md)
- [Check](../studio/check.md)
- [Play Test](../studio/play-test.md)
- [Save stones, hearts and relics](pickups.md)
- [Skills, mana and upgrades](skills-and-upgrades.md)
- [Secrets, shortcuts and the ending](secrets-and-ending.md)
- [Adding an ability](../extending/new-ability.md)
- [Problems list](../reference/problems.md)
