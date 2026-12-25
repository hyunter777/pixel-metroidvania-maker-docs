# Making your own enemies

Turn one of the kit's three fighters into an enemy of your own: a new name, colour, pictures, numbers, attacks and drops. It all happens on the Enemies page, without code, and the kit's fighter stays as it is.

## What you need

- A world open in the [Studio](index.md).
- For a new look: one folder of pictures per action. The kit's frames with another tint work too.

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **Enemies** (key `3`), the row **Your fighters** under the kit's enemies and bosses.

## What it is good for

| You want | How |
|---|---|
| An enemy that walks, runs, keeps its distance and strikes with a weapon | This page, no code |
| An enemy that flies, shoots or moves in a way of its own | A script: [Your own objects and events](../extending/own-objects.md) |
| A boss with a health bar and sealed doors | A script: [Adding an enemy](../extending/new-enemy.md#a-new-boss) |

## Make one

1. Pick **Your fighters** in the list, or the Samurai, the Spear Monk or the Axe Raider.
2. Press **Duplicate as your own** at the fighter that moves most like the one you want.

The copy appears under **Your fighters** with the badge **Yours**. Its numbers and frame lists are a file of its own in a folder beside the world, such as `Assets/PixelMetroidvania/Data/SampleWorld Enemies`.

| Button | What it does |
|---|---|
| **Show** | Opens the next room that holds it |
| **Place it** | Opens the Room page with its brush in hand. The brush is in the **Enemies** group |
| **▶ Fight** | Plays a room that holds it, with the abilities and hearts of the [Play Test](play-test.md) page |
| **Duplicate as your own** | A second enemy made from this one |
| **Delete** | Takes it out of the world. You choose what happens to the placed ones and to its data file |

## Name, look and drops

| Field | What it sets |
|---|---|
| **Name** | Shown in the Studio and in requests |
| **Tint** | A colour laid over all its frames. White leaves them as they are |
| **Mana orbs**, **Health orb %**, **Gold** | What it leaves, for this enemy alone. An elite drops three times the gold and always a health orb |

## Frames

One folder of pictures per action, used in name order (`walk_1`, `walk_2` … `walk_10`). The frames look to the right and play at 12 a second.

| Button | What it does |
|---|---|
| **Choose folder…** | Every picture in the folder becomes a frame. A picture sheet works once it is sliced in the Sprite Editor. When the pictures are not set up as sprites yet, the Studio offers to do it: 16 pixels per tile, sharp pixels, standing on their feet |
| **Use the original's** | The frames of the fighter it was made from |
| **Clear** | No frames. The action then uses other frames of the enemy |

The actions are **Idle**, **Walk**, **Run**, **Hurt**, **Death** and **Evade** (the leap back). Each attack has two more: **Blow**, from the warning to the end of the swing, and **Recovery**, after it.

Two numbers join a blow's pictures to its timing. The preview plays the attack at its real speed and shows a red line while the blow hurts.

| Field | What it sets |
|---|---|
| **Hold frame** | The last frame of the wind-up. It is held as the warning until the wind-up is over |
| **Hit frame** | The first frame that hurts |

![The frame cards of the Dusk Ronin: one row per action, then the blow and the recovery of its first attack.](../../assets/studio-own-frames.png)

The frame cards.

## Numbers and attacks

The **Numbers and attacks** card holds the same fields as a kit fighter: health, body size, walking and running speed, how far it sees, the distance it keeps, and a list of attacks. Hover a field to read what it does. For an attack these matter most:

| Field | What it sets |
|---|---|
| **Windup** | Seconds of warning before the blow |
| **Reach** and **Height** | How far in front of its feet and how high the blow lands, in tiles |
| **Damage** | Hearts the blow costs |
| **Recover** | Seconds it stands open after the blow |
| **Range** | How close the hero is when it starts this attack |
| **Every** | 1: the attack it uses whenever no rarer one is due. 3: once in three attacks |

Keep at least one attack with **Every** 1. Add, remove and reorder attacks in the list; the frame cards follow.

## Workflow

1. Pick **Samurai** and press **Duplicate as your own**.
2. Type a name and pick a tint.
3. Raise **Max Health** and shorten the **Windup** of its first attack.
4. Press **Place it** and click a floor in a room.
5. Press **▶ Fight** and tune the numbers until the fight feels right.

## Figure

![The Enemies page with the Dusk Ronin picked: name, tint, drops and frames.](../../assets/studio-own-enemy.png)

The Dusk Ronin of the sample world, made from the Samurai.

![The hero fights the Dusk Ronin at the Temple Steps.](../../assets/world-own-enemy.png)

The same enemy in the game.

## Check your result

**▶ Fight** starts Play Mode in a room with your enemy, and the Check page lists no problem that names it.

## Related pages

- [Enemies page](enemies.md)
- [Enemies and bosses](../world/enemies-and-bosses.md)
- [People and requests](../world/people-and-requests.md)
- [Your own objects and events](../extending/own-objects.md)
