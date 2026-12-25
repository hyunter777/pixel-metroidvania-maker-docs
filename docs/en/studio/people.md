# People

The People page holds everyone who talks in your world and the requests they give. You name a person, give them pictures and lines, set what they sell, and place them in a room. No code is needed.

## What you need

- A world open in the [Studio](index.md).
- For your own people: one picture per frame of a standing loop, and a small picture of the face. Without pictures a stand-in shows, so you can write first and add art later.

## Where it is

**Tools > Pixel Metroidvania Maker > Studio**, left menu **People** (key `-`). The number beside the page counts the people of the world.

## The list

People come first, then the requests. A person's row shows in how many rooms they stand; a request's row shows how many of its items are placed or how many enemies it asks for. Type in the box above the list to find one by name.

| Button | What it does |
|---|---|
| **+ Person** | A new person, ready to name |
| **+ Request** | A new request |
| **Duplicate** | A copy with a new id |
| **Delete** | Takes the person or the request out of the world, after a question |

Every change can be undone with `Ctrl+Z`.

## A person

| Card | Fields |
|---|---|
| **Identity** | **Name**, shown over what they say. **Art faces left**, for pictures that look to the left. **Speed (fps)**, the standing frames shown each second |
| **Standing frames** | **Choose folder…**, or drag sprites, pictures or a folder from the Project window onto the box. The frames go in number order. **Clear** takes them out |
| **Portrait** | The face on the scroll of a request. Empty: the first standing frame |
| **Lines** | What the person says, in sets. See below |
| **Requests** | The requests this person gives. **Open** shows one, **+ Request** makes a new one |
| **Goods for sale** | Gear this person sells, in shop order. With something here, the hero gets the choice **TRADE** or **LEAVE** at the end of the talk. It needs a gear list; see [Gear](gear.md) |
| **Where this person stands** | The rooms, each with **Show**. **Place in a room** opens the Room page with this person on the brush |

The first name also makes the person's id. Later names leave the id, so rooms and saves keep the person.

People show their pictures as they are, so set each picture's **Texture Type** to **Sprite**, **Pixels Per Unit** to 16, **Filter Mode** to **Point** and the **Pivot** to the feet in the Inspector.

## Lines

A set of lines has a condition and one or more pages. The game reads the sets from the top and says the first one that fits. Put special sets first and **Always** last.

| When | The set fits |
|---|---|
| **Always** | At any time |
| **First Meeting** | The hero has not spoken to this person in this save |
| **Has Ability** | The hero has the ability you pick |
| **Boss Beaten** | The boss you pick is beaten |
| **Request Done** | The request you pick is finished |
| **Ending Seen** | This save has reached the ending |

- **+ Page** adds a page to the set, **+ Set of lines** adds a set. The arrows move a set up or down, ✕ removes it.
- A speech bubble holds 3 lines of 27 letters. A longer page goes on in a second bubble by itself; the line under the field counts the letters and says so.
- The game shows all text in capitals.

You do not write lines about a request here. The person offers it, asks how it goes and says thanks by themselves, with the words on the request.

## A request

| Card | Fields |
|---|---|
| **Request** | **Title**, shown in the player's list. **Given by**, the person who gives it and takes the report. **After**, another request that has to be finished first |
| **What to do** | **Kind**: **Bring** or **Defeat**. **How many**. For Bring: **Item name** and **Item picture**. For Defeat: **Enemy**, one of the kit's, a boss or one of [your own](own-enemies.md) |
| **Where the items lie** | Bring only: how many items are placed and where. **Place in a room** opens the Room page with the item on the brush |
| **What the giver says** | **Offer**, **Under way** and **Thanks** |
| **Reward** | **Gold**, **Gear** and **Vessel** (a Heart Vessel or a Mana Vessel), in any mix or none |

Requests of one person are offered in the order of the list. How they play is described in [People and requests](../world/people-and-requests.md).

## Workflow

1. Press **+ Person** and type a name.
2. Drop a folder of frames on **Standing frames** and a face on **Portrait**.
3. Write one page under **Lines**.
4. Press **Place in a room**, pick a room and click a floor.
5. Back on the People page, press **+ Request** on the person's **Requests** card. Write the title and the offer, and set a reward.
6. Press **Place in a room** on the **Where the items lie** card and put the item somewhere else in the world.
7. Press **▶ Play Test Room** and talk to the person.

## Figure

![The People page with the Shrine Keeper picked: identity, standing frames, portrait and lines.](../../assets/studio-people.png)

A person of the sample world.

![The People page with the request The Stolen Bell picked: what to do, where the item lies and what the giver says.](../../assets/studio-request.png)

A request of the sample world.

## Check your result

The Check page lists no problem about the person or the request. A request that is impossible to finish shows there as an error, with the reason.

## Related pages

- [People and requests](../world/people-and-requests.md)
- [Room](room.md)
- [Gear](gear.md)
- [Making your own enemies](own-enemies.md)
- [Problems list](../reference/problems.md)
