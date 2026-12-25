# People and requests

People stand in rooms, talk, trade and ask the hero for help. This page explains how a talk, a sign and a request play in the game, and how to build a story from them.

## What you need

- A room with a floor where nothing attacks the hero.
- People and requests made on the [People](../studio/people.md) page.

## Where it is

- Brushes: the **Story** group on the [Room](../studio/room.md) page: **Person**, **Sign** and **Request item**.
- Code: `Assets/PixelMetroidvania/Runtime/Data/StoryData.cs` (the data and its rules) and `Assets/PixelMetroidvania/Runtime/Game/GameTalk.cs` (the talk in play).

## Talking

| Step | What happens |
|---|---|
| The hero stands in front of a person | `UP  TALK` shows over them |
| Press Up | The talk opens and the game waits until it ends |
| Confirm, Jump or Attack | The first press shows the whole page, the next one turns it |
| Dash or Pause | Closes the talk |

Everyday lines show in a speech bubble over the person. Words about a request show on a paper scroll with the person's portrait, so the player sees at once that something is asked of the hero.

A person with goods asks **TRADE** or **LEAVE** at the end of the talk. **TRADE** opens the shop under the person's name.

## Signs

A sign is read the same way, with `UP  READ`. Pick a placed sign on the Room page and write its **Text** in the side panel. Each line of the text is a page.

## Requests

| Stage | What the player sees |
|---|---|
| Offered | A yellow mark over the giver. The scroll shows the offer and the reward, with **ACCEPT** and **NOT NOW** |
| Under way | `REQUEST ACCEPTED`. The giver says the **Under way** words with the count so far |
| Ready | A message with `GO BACK TO` and the giver's name, and another mark over the giver |
| Done | The scroll with the thanks, the reward, and `REQUEST COMPLETE` |

| Kind | How it counts |
|---|---|
| **Bring** | The hero walks into the items you placed. Items found before the request was accepted count too |
| **Defeat** | Enemies beaten after the request was accepted. Bosses count even when they were beaten before |

- A reward is paid once. A piece of gear the hero owns already is paid in gold.
- A vessel works like one found in a room: one more heart, or more mana. It does not count for the completion percentage.
- A request with **After** set is offered once that other request is done.
- Accepting, progress and rewards are written to the save slot at once, so a fall takes nothing back.

The pause menu has a **REQUESTS** row in a world with requests. It lists every request taken with its giver and its state: a count such as `0/1`, `READY` or `DONE`.

## Building a story

- Put a person near a save stone the player comes back to. A new set of lines after each boss makes the place feel alive.
- Give the first person a **First Meeting** set, and an **Always** set for later visits.
- Place a request's item behind a gate the hero opens next, so the way back leads past new things.
- Chain requests with **After** to tell a longer story in steps.
- Give a quiet place its own **Music** in the side panel of the room.

## The sample world

The **Lantern Village** lies east of the Mountain Temple, above the Bamboo Grove. It has five people, a merchant, a sign and a save stone, and its own music. A hatch in its eastern lane drops into Grove's End.

| Request | From | What to do | Reward |
|---|---|---|---|
| The Stolen Bell | The Shrine Keeper, at the east end of the lane | Bring back the temple bell from the Raiders' Camp | 60 gold and a mana vessel |
| The Dusk Ronin | The Old Swordsman, near the gate | Defeat the Dusk Ronin at the Temple Steps | 120 gold |

## Workflow

1. Make a person on the [People](../studio/people.md) page and place them in a room.
2. Give them an **Always** set of lines.
3. Add a request with **Defeat** and an enemy that is in the world.
4. Press **▶ Play Test Room**, accept the request, beat the enemy and report back.

## Figure

![Four game screens: a speech bubble, the scroll of a request, the message after accepting it and the list of requests.](../../assets/world-people.png)

A talk, an offer, the message after it, and the list in the pause menu.

![The Lantern Village with its inn, stall and people.](../../assets/world-village.png)

The Lantern Village of the sample world.

## Check your result

- The mark over the giver changes when the request is ready.
- After the report, the reward shows and the request reads `DONE` in the pause menu.
- The Check page reports no problem about people or requests.

## Related pages

- [People page](../studio/people.md)
- [Making your own enemies](../studio/own-enemies.md)
- [Combat and gear](combat-and-gear.md)
- [Menus, saves and settings](../game/menus-and-saves.md)
- [Your own objects and events](../extending/own-objects.md)
