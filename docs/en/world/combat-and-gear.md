# Combat and gear

The hero guards and parries, wields one of several weapons, throws a sub-weapon and wears two charms. Enemies drop gold, chests hold gear, and a merchant sells it. Elites are tougher versions of the normal enemies. This page explains how each part plays and which numbers you can change.

## What you need

- A world with a gear list. The sample world has one; a new world gets one from **New gear list** on the [Gear](../studio/gear.md) page.

Without a gear list the world plays as before: no coins, chests hold gold, merchants stay away and the pause menu has no **GEAR** row. Guard and parry always work.

## Guard and parry

| Move | How | What happens |
|---|---|---|
| Guard | Hold Guard (`Q`, `G`, left trigger) | The hero raises the shield and walks slowly. A touch or a bolt from the front does no damage; the hero slides back a little and the enemy is pushed away |
| Parry | Press Guard just before a hit lands | The enemy is stunned for about a second (less for bosses), its next hit taken is a critical hit, a spitter's bolt flies back, the screen flashes and the hero gains 2 mana |

Hits from behind, spikes and the Gate Warden's slam cannot be blocked. A strike breaks a Shield Knight's guard only with a weapon that breaks guards (the Warden's Cleaver finisher), or from above.

The numbers are in **Feel Settings**: parry window, hit stop, guard walk speed and push.

## Weapons

The weapon sets the combo: damage of each hit, number of hits, swing speed, reach, lunge and push. The last hit of a combo is the finisher. Sword shards add their damage to any weapon.

| Weapon (sample) | Where | How it plays |
|---|---|---|
| Rusted Sword | Start | Three even cuts, the last one heavy |
| Twin Fangs | Merchant, 80 gold | Four quick, short bites with little push |
| Warden's Cleaver | Chest in Far Bank | Two slow, wide blows for 2 damage; the finisher hits harder and breaks shields |
| Long Blade | Merchant, 100 gold | Straight thrusts that reach far |

## Sub-weapons

One sub-weapon is in hand at a time. Sub-weapon (`E`, `B`, right trigger) uses it, then it cools down; the HUD slot darkens until it is ready.

| Sub-weapon (sample) | Where | How it plays |
|---|---|---|
| Throwing Knives | Chest in Mossy Hall | A fast knife straight ahead, 2 damage, ready again after 1 second |
| Fire Bomb | Merchant, 90 gold | Thrown in an arc; the blast hits every enemy near it for 4 damage, opens chests and knocks a secret wall. Ready again after 4 seconds |

## Charms

Two charm slots. A charm works while it is worn.

| Charm (sample) | Where | Effect |
|---|---|---|
| Iron Heart | Chest behind a cracked face in Root Tunnel | One more heart |
| Mana Bloom | Merchant, 70 gold | One more mana per sword hit |
| Wind Boots | Merchant, 60 gold | Runs 12% faster |
| Parry Sigil | Chest in Drowned Stair, past the knight on the east bank | The parry window is 60% longer |
| Gold Magnet | Merchant, 40 gold | Coins and orbs fly in from twice as far |

## Gold

Enemies drop coins that fly to the hero when near. The purse under the mana row counts them up.

| Source | Gold (shipped) |
|---|---|
| Ordinary enemy | 4 (each kind is set on the [Enemies](../studio/enemies.md) page) |
| Elite | The kind's gold × 3 |
| Boss | 60 |
| Gold chest | 20 |

Gold is saved. A fall keeps it all by default; **Feel Settings > Gold Lost On Death** can take a share. Gear bought or found is also kept after a fall and is written to the save at once.

## Chests

A chest opens on any strike: a sword hit, a knife or a bomb blast. It gives its piece of gear (a short message says where to put it on) or, when it holds no gear, a handful of gold. An opened chest stays open in the save. Each piece of gear should be in one chest only; the Check page reports two chests with the same gear.

## The merchant

Stand in front of a merchant and press Up. The shop lists the stock with prices; items you own show **OWNED**. A sub-weapon or charm bought into an empty slot is put on at once. Leave with Pause.

## Pause > GEAR

The gear screen shows the weapon slot, the sub-weapon slot and two charm slots. Pick a slot, then pick one of the pieces you own. The box at the bottom shows the description and the numbers.

## Elites

Any placed enemy can be an elite (the **Elite** box on the Room page). An elite has an ember-gold rim and a small diamond over its head and, with the shipped numbers, 2.5 times the health, one more point of touch damage, a quicker pace, three times the gold and a sure health orb. The numbers are in **Feel Settings > Gold and Elites**.

## Figure

![The merchant's shop in Lantern Rest with six items and their prices.](../../assets/game-shop.png)

The shop of the sample world's merchant.

## Check your result

In the sample world, strike the chest on the first rock step of Mossy Hall: the Throwing Knives appear in the HUD slot, and Sub-weapon throws one.

## Related pages

- [Gear page](../studio/gear.md)
- [Room](../studio/room.md)
- [Check](../studio/check.md)
- [Controls](../getting-started/controls.md)
- [Hero feel](../extending/feel.md)
