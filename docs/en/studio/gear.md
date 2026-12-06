# Gear

The Gear page lists the world's weapons, sub-weapons and charms, edits their numbers and prices, makes new ones, and shows what every merchant sells. It also tells you where a player finds each piece.

## What you need

- A world open in the [Studio](index.md).

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Gear** (key `7`).

## The gear list

**Gear list** at the top is the world's gear catalog asset. Several worlds can share one. A world without one shows **New gear list**: it makes an empty catalog beside the world asset with one starting weapon, a plain sword.

**Starting weapon** is the weapon every new game starts with.

## Items

The left column lists the pieces, filtered by **All**, **Weapons**, **Sub-weapons** or **Charms**. Each row shows the icon, the name, the price and where a player finds it: **Chest in …**, **Sold in …**, **Starting weapon**, or **Never found** in orange.

Click a row to edit it on the right.

| Field | What it sets |
|---|---|
| **Id** | The name kept in saves, chests and shops. Changing it updates this world's chests and shops; saves made earlier forget the piece |
| **Name**, **Description** | Shown on the gear screen and in the shop |
| **Icon** | A 16 × 16 sprite. Without one the gear screen shows the name only |
| **Price** | Gold a merchant asks |
| Weapon fields | Damage, hits in the combo (2 to 4), swing speed, reach, lunge, knockback, finisher damage, whether the finisher breaks guards, thrust, swing colour |
| Sub-weapon fields | Kind (knives or bomb), damage, cooldown in seconds |
| Charm fields | Effect (extra hearts, mana per hit, run speed, parry window, magnet) and amount; a line under them says what the amount means |

**+ Weapon**, **+ Sub-weapon** and **+ Charm** make a new piece in the catalog's folder and pick it. **Duplicate** copies the picked piece with a new id. **Remove** takes it out of the list after a question; its chests become gold chests and merchants stop selling it. The asset itself stays in the project.

Every change can be undone with `Ctrl+Z`.

## Merchants

One box per merchant in the world, with its room name and **Show** (opens the room and picks the merchant). The stock is listed in shop order with prices.

| Control | What it does |
|---|---|
| ▲ ▼ | Move the item earlier or later in the shop |
| ✕ | Take it out of the shop |
| **Add to the shop…** | Add any piece that is not already for sale |
| **All …g** | Gold to buy the whole stock |

The same list appears in the side panel when you pick a merchant on the Room page.

## Gear and gold

At the bottom (and on the [Check](check.md) page): how many pieces there are, how many are in chests, for sale and never found, the gold the shops ask in total, and the gold one pass through the world pays (every enemy once plus the gold chests), with a short line on how the two compare.

## Figure

![The Gear page with eleven pieces, the Rusted Sword picked, and the Lantern Rest merchant's stock.](../../assets/studio-gear.png)

The Gear page of the sample world.

## Check your result

Press **+ Charm**, set **Effect** to Run Speed and **Amount** to 0.2, put it in a chest on the Room page and press **▶ Play Test Room**. Open the chest, wear the charm from Pause > GEAR, and the hero runs faster.

## Related pages

- [Combat and gear](../world/combat-and-gear.md)
- [Room](room.md)
- [Check](check.md)
- [Enemies](enemies.md)
