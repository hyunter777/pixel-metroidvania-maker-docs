# Problems list

The Studio checks the world after every change and lists each mistake it finds. This page gives every error and warning message, what it means and how to fix it.

## What you need

- A world open in the Studio (`Tools > Pixel Metroidvania Maker > Studio`).

## Where it is

- The Problems list is in the problems panel at the bottom of the Studio and on the [Check](../studio/check.md) page.
- The badge on the top bar shows the counts: **Ready**, `n warnings` or `n errors`. Clicking it shows or hides the problems panel.
- Code: `Assets/PixelMetroidvania/Runtime/Data/WorldCheck.cs`, with `StoryCheck.cs` for people and requests and `OwnEnemyCheck.cs` for your own enemies.

## Reading the list

| Part | Meaning |
|---|---|
| `No problems: ready to play.` | The world has no errors and no warnings. |
| `PROBLEMS (3)` | The panel's title: the number of problems. The top bar badge splits it into errors and warnings. |
| Red line | An error. Something is broken: the world loads, but a part of it does not work. **▶ Play from Start** asks "The world has errors (see Problems). Play anyway?" |
| Orange line | A warning. The world plays, but a rule of good design is broken. |
| Click a line | A doorway problem shows the doorway on the map; an object problem opens the room and picks the object; a room problem opens the room. The place blinks yellow. A line about the whole world has no place to show. |

In the messages below, `'...'` stands for a room name, `<Kind>` for an object kind such as `DashRelic` or `Warden` (see [Tiles and objects](tiles-and-objects.md)), and `X` for an ability name: Dash, Double Jump, Wall Jump, Down Slam or Spirit Bolt.

## Errors

| Message | Meaning | Fix |
|---|---|---|
| `No world.` | The Studio has no world asset to check. | Pick a world asset or press **New World**. |
| `The world has no rooms.` | The world asset holds no room. | Add a room with **Add Room** on the Map page. |
| `No start room is set.` | The world's start room id names no room, for example after the start room was removed by hand. | Select a room and press **Make start room** in the side panel, pick **Start room** on the Settings page, or place a **Start** object. |
| `Room '...' has a missing or repeated id.` | A room has an empty id or the same id as another room. Doorways, saves and the start room find rooms by id. | Press **Show World File** on the Settings page and give the room a unique `id` in the Inspector, or delete the copy. |
| `Room '...' has no size.` | The room is zero screens wide or tall. | Set **Width** and **Height** in the side panel (1 or more). |
| `Rooms '...' and '...' overlap.` | Two rooms cover the same cell. | Click the problem and move one room to free cells with **Select / Move**. |
| `<Kind> in '...' is outside the room.` | An object sits past the room's border. | Click the problem, then move the object inside the room with its **X** and **Y** fields, or delete it. |
| `<Kind> in '...' has no id, so the save does not remember it.` | A relic, boss, heart vessel, sword shard, mana vessel or chest has no save id, so the save has no way to mark it as taken, beaten or opened. | Delete it and place it again with the palette (the palette gives it an id), or type a unique id in the Inspector. |
| `Room '...' is behind a X gate, but the X relic is out of reach before it.` | The only way into the room passes an `X` gate, and the relic that opens it lies beyond that gate. | Move the relic in front of the gate, or add a path to the relic that does not pass the gate. |
| `Room '...' is behind a X gate, but the X relic is out of reach before it (it is inside).` | As above, and the relic sits in that same room. | Move the relic out of the room, in front of the gate. |
| `A rune seal sits in a floor or ceiling doorway; a spirit bolt flies level and can never reach it. Use a side doorway.` | A Rune gate sits between stacked rooms. The Spirit Bolt flies level, so it never hits the seal. | Click the doorway with **Link / Gate** to set another gate, or put the rune seal in a side doorway. |
| `A cracked floor sits in a side doorway; a strike only breaks floors. Use a floor or ceiling doorway.` | A Strike gate sits between rooms side by side. The down slam breaks only a floor under the hero. | Click the doorway with **Link / Gate** to set another gate, or put the cracked floor in a floor or ceiling doorway. |
| `The chest in '...' holds gear '...', which is not in the world's gear list.` | The chest names a piece that the gear list does not have, for example after the piece was removed by hand. | Pick the chest on the Room page and choose a piece or **Gold** in **Holds**. |
| `Two chests hold gear '...': one in '...' and one in '...'.` | One piece is in two chests; the second chest would give nothing new. | Give one of the chests another piece or **Gold**. |
| `The merchant in '...' sells nothing.` | A merchant with an empty stock. | Add pieces with **Add to the shop…** in the side panel or on the Gear page, or delete the merchant. |
| `The merchant in '...' has an empty item in its stock.` | A blank row in the stock, for example after a hand edit. | Remove the row with ✕. |
| `The merchant in '...' sells gear '...', which is not in the world's gear list.` | The stock names a piece the gear list does not have. | Remove the row with ✕, or add the piece back on the Gear page. |
| `Gear id '...' is used twice, so a save would mix the two up.` | Two pieces in the gear list share an id. | Give one of them a new **Id** on the Gear page. |
| `The red door in '...' never opens: there is no red key.` | A locked door (red, blue or gold) has no key of its colour anywhere in the world. | Place a **Key** of that colour, or change the door's **Colour**. |
| `The iron door '...' in '...' never opens: no lever names it.` | No lever lifts the iron door. | Place a **Lever** and pick the door in its **Opens** list. |
| `The lever in '...' names no iron door.` | The lever's **Opens** is empty. | Pick an iron door in **Opens**. |
| `The lever in '...' names '...', which is not an iron door.` | The lever names a door that was removed or is something else. | Pick an iron door in **Opens**. |
| `The moving platform in '...' runs out of the room.` | The platform's run takes it past the room's border. | Shorten **Run X** or **Run Y**. |
| `Run mode is on, but no room is marked as a run template.` | Run mode has no rooms to make floors from. | Tick rooms on the [Run](../studio/run.md) page, or turn Run mode off. |
| `No run template opens on both sides, so no floor can be longer than two rooms.` | No marked room has open doorways on its left and right. | Mark rooms that open on both sides. |
| `No run template opens to the right, so no floor has a first room.` | No marked room can be a floor's first room. | Mark a room with an open doorway on its right side. |
| `No run template opens to the left, so no floor has a last room.` | No marked room can be a floor's last room. | Mark a room with an open doorway on its left side. |
| `Run upgrade '...' has a missing or repeated id.` | Two upgrades share an id, or one has none, so the profile mixes them up. | Give each upgrade its own id on the Run page. |
| `Run upgrade '...' names an unknown ability '...'.` | An Ability upgrade names no ability the game knows. | Pick the ability in the upgrade's row. |
| `Run upgrade '...' names gear '...' that is not in the world's gear.` | A Gear upgrade names a piece the gear list does not have. | Pick a piece in the upgrade's row. |
| `The person '...' has no id, so no room can place it.` | A person has an empty id. | Give the person a **Name** on the People page, or delete the entry. |
| `The person id '...' is used twice; the second one is never seen.` | Two people share an id. | Duplicate one on the People page (the copy gets a new id) and delete the old one. |
| `The person '...' sells gear '...', which is not in the world's gear list.` | The goods name a piece the gear list does not have. | Remove the row on the person's **Goods for sale** card, or add the piece on the Gear page. |
| `A person in '...' has the id '...', which is not in the world's list of people; nobody stands there.` | A placed person was deleted from the People page. | Click the problem, then pick someone else in **Who** or delete the object. |
| `A request item in '...' belongs to the request '...', which the world does not have.` | The request was deleted. | Pick another **Request** in the side panel or delete the item. |
| `Two request items share the save id '...', so only one of them can be found. Erase one and place it again.` | Two items have the same save id. | Erase one and place it again. |
| `The request '...' has no id, so a save can never remember it.` | A request has an empty id. | Give it a **Title** on the People page. |
| `The request id '...' is used twice; the second one is never offered.` | Two requests share an id. | Duplicate one (the copy gets a new id) and delete the old one. |
| `The request '...' has nobody to give it.` | **Given by** is empty. | Pick a person in **Given by**. |
| `The request '...' is given by '...', who is not in the world's list of people.` | The giver was deleted. | Pick another person in **Given by**. |
| `The request '...' can never be taken: '...' stands in no room.` | The giver is not placed. | Press **Place in a room** on the person's page. |
| `The request '...' can never be finished: it needs n items, but ... placed.` | Fewer items are placed than **How many** asks for. | Place more items, or lower **How many**. |
| `The request '...' can never be finished: no ... is placed in any room.` | The enemy to defeat is in no room. | Place the enemy, or pick another one. |
| `The request '...' can never be finished: it needs n ..., but only n ... placed, and a beaten boss does not come back.` | It asks for more bosses than the world holds. | Lower **How many**. |
| `The request '...' asks for your own enemy '...', which the world does not have.` | The enemy was deleted from **Your fighters**. | Pick another **Enemy**. |
| `The request '...' asks to defeat a ..., which is no enemy.` | The request names something else than an enemy. | Pick an **Enemy**. |
| `The request '...' pays gear '...', which is not in the world's gear list.` | The reward names a missing piece. | Pick another piece in **Gear**, or **None**. |
| `The request '...' comes after the request '...', which the world does not have, so it is never offered.` | The earlier request was deleted. | Pick another one in **After**, or **From the start**. |
| `The request '...' is never offered: the requests it comes after wait for each other.` | The **After** fields form a circle. | Set one of them to **From the start**. |
| `Your fighter '...' has no id, so no room can use it.` | One of your enemies has an empty id. | Open **Your fighters** on the Enemies page and press **Repair ids**. |
| `Your fighter '...' has the id '...', which another one has too, so rooms only find the first.` | Two of your enemies share an id. | Open **Your fighters** on the Enemies page and press **Repair ids**. |


Run mode's errors keep **RUN** off the title screen and disable **▶ Play Test Run**. The Check page lists them as warnings, so an unfinished Run mode never stops the story game.

## Warnings

| Message | Meaning | Fix |
|---|---|---|
| `The start room has no Player Start; the player appears in its middle.` | A new game starts in the start room, but no Player Start marks the spot. The hero appears at the room's save stone, or else on open floor near the middle. | Place a **Start** object where the hero begins. |
| `A doorway is listed twice.` | Two doorway entries share one border. | Click the border with **Link / Gate** until no marker is left, then click it once more to add one doorway. |
| `A doorway leads to an empty cell (x, y).` | One side of the doorway has no room, for example after a room was removed by hand. The cell is given in map cells. | Add a room on that cell with **Add Room**, or move the room one cell and back with **Select / Move** (a move drops doorways that lead out of the moved rooms) and link its real neighbours again. |
| `A doorway sits inside room '...' and does nothing.` | Both cells of the doorway belong to the same room, for example after rooms were joined by hand. | Change the room's **Width** or **Height** and back: a resize removes doorways between the room's own cells. |
| `<Kind> in '...' is buried in rock at x,y.` | The object stands on a Rock tile, so the hero never reaches it. Torches and Flyers are not checked. | Erase the rock at that tile, or move the object to an open tile. |
| `<Kind> in '...' at x,y is out of jump reach: no floor the hero can get to is close enough below it. Move it lower or add a ledge.` | A relic, upgrade or the Ending Altar sits too high or too far from every floor the hero can stand on, with the abilities found before it. The Ending Altar needs a floor beside it. Wall Jump rooms and rooms with a moving or crumbling platform are not checked. | Move the object down onto a ledge, or add a ledge within one jump of it. |
| `<Kind> in '...' at x,y sits in a gap N tiles tall; the hero needs 3. Make the gap taller.` | A relic, upgrade or the Ending Altar is in a space under 3 tiles tall, here and on both sides. The hero is a little over 2 tiles tall and never fits in. | Erase a row of rock over the gap, or move the object to open ground. |
| `An object in '...' at x,y uses the key '...', but no class has that MakerObject key; the game leaves it out.` | A placed object of your own names a class that no longer exists, for example after a rename. | Put the old key back on the class, or delete the object (marked **Missing** in red on the Room page). |
| `There is more than one Player Start; the one in the start room is used.` | The world holds several Player Start objects. | Remove the extra **Start** objects. Placing one with the palette removes the others. |
| `There is no save point.` | The world has no save stone. A fall then sends the hero back to the start of the game. | Place at least one **Save** object. |
| `There is no boss.` | The world has no Gate Warden or Cinder Harrier. | Place **Boss** or **Boss 2** in a wide room. |
| `There is no Ending Altar, so the game has no ending.` | The world holds no Ending Altar, so a player never reaches the ending screen. | Place an **Ending altar** (group Objects) in the last room. |
| `A doorway has both an ability gate and a shortcut door; the door only shows once the gate is open.` | The doorway holds a gate and a shortcut door, for example after a hand edit of the world asset. The game shows the gate first. | Click the doorway with **Link / Gate** until its marker is gone, then click again until it shows the gate or the shortcut door you want. |
| `There are two X relics; the second does nothing.` | Two relics grant the same ability. | Keep one relic per ability. |
| `A X gate has no X relic anywhere in the world.` | A gate needs an ability that no relic in the world grants. | Place the relic that opens it, or set the doorway back to a plain doorway with **Link / Gate**. |
| `Room '...' has no doorway path from the start room.` | No chain of doorways leads from the start room to this room, even with every ability. A shortcut door counts only from the side it opens from. | Link the room to a room the hero reaches, or turn the shortcut door so it opens from the side the hero arrives on. |
| `The chest in '...' is in a room the new-game route never reaches.` | The chest's room is not on any path a new game can walk. | Link the room, or move the chest to a room the hero reaches. |
| `The merchant in '...' is in a room the new-game route never reaches.` | As above, for a merchant. | Link the room, or move the merchant. |
| `The red key in '...' opens nothing: there is no red door.` | A key has no locked door of its colour. | Place a **Locked door** of that colour, or remove the key. |
| `The red door in '...' is 2 tiles tall; it needs 4 open tiles above its floor to close the way.` | Rock, a ledge or spikes stop the door before it is 4 tiles tall, so the hero can jump over it. The same message names an iron door by its id. | Give the door a gap of 4 open tiles above its floor. |
| `The moving platform in '...' runs through rock.` | Rock lies on the platform's path. | Clear the path or change **Run X** and **Run Y**. |
| `The crumbling platform in '...' needs three open tiles under its top.` | There is too little room under the platform for the hero to fall. | Open the tiles under it, or move it. |
| `A gear item has no id, so a save can never remember it.` | A piece in the gear list has an empty id. | Type an **Id** on the Gear page. |
| `Gear '...' can never be found: no chest holds it and no merchant sells it.` | A piece that no chest, merchant or starting weapon hands out. The Gear page shows it as **Never found**. | Put it in a chest or on a merchant's stock, or remove it. |
| `Run template '...' opens only to the left; runs use it only as a floor's last room.` | The room has an open doorway on one side only (or only to the right: a first room). | Fine for an end room; open its other side to use it anywhere. |
| `Run template '...' has no open doorway on its left or right side; runs never use it.` | The room opens only up or down, or not at all. A boss room needs its left side open. | Open a side doorway, or untick the room. |
| `No boss room is a run template; the last floor ends at a way out instead of a boss.` | Runs have no boss to finish on. | Tick a boss room that opens on its left side. |
| `Only N run templates open on both sides; floors of M rooms will repeat rooms.` | Long floors use some rooms twice. | Mark more rooms, or make floors shorter. |
| `The sign in '...' says nothing.` | A sign has no text. | Pick the sign and write its **Text**. |
| `A request item in '...' belongs to the request '...', which asks to defeat enemies; the game leaves it out.` | The request's **Kind** was changed. | Delete the item, or set **Kind** back to **Bring**. |
| `A request item in '...' has no save id, so the save mixes it up with others. Erase it and place it again.` | The item has no id of its own. | Erase it and place it again. |
| `... in '...' is in a room the new-game route never reaches.` | A person, sign or request item is out of reach. | Open a way to the room, or move the object. |
| `Lines of '...' wait for the request '...', which the world does not have.` | A set's condition names a deleted request. | Pick another one in the set, or remove the set. |
| `Lines of '...' wait for the boss '...', which stands in no room.` | The boss of the condition is not placed. | Pick another boss, or place it. |
| `Lines of '...' wait for the ability '...', which does not exist.` | The condition names no ability of the kit. | Pick an ability in the set. |
| `The person '...' has an empty page or an empty set of lines.` | A page has no text. | Write it, or remove it with ✕. |
| `The person '...' has nothing to say.` | No lines, no goods and no request. | Add a set of lines. |
| `The request '...' asks for n; the game asks for 1.` | **How many** is below 1. | Set **How many** to 1 or more. |
| `The request '...' has empty lines (the offer, the waiting line or the thanks).` | One of the three texts is empty. | Write it on the **What the giver says** card. |
| `An enemy in '...' at x,y names no enemy of your own; the game leaves it out.` | A placed enemy of yours was deleted (`is '...', which is not one of your fighters` reads the same way). | Pick another one in **Fighter**, or delete the object. |
| `Your fighter '...' has no numbers and frames; the game uses the Samurai's built-in numbers and a stand-in picture.` | Its data file is gone. | Open it on the Enemies page and press one of the kit's fighters to start again. |
| `Your fighter '...' has no idle and walk frames; a stand-in picture shows instead.` | The **Idle** or **Walk** row is empty. | Choose a folder, or press **Use the original's**. |
| `Your fighter '...' never starts an attack: ...` | It has no attack, sees too short, or no attack fits. The end of the line says which. | Follow the line: add an attack, raise **Sight**, or set **Every** to 1, **Range** above 0 and **Follow Only** off on one attack. |
| `Your fighter '...', attack '...' has no frames; a stand-in picture shows instead.` | The **Blow** row is empty. | Choose a folder, or press **Use the original's**. |
| `Your fighter '...', attack '...': hit frame n is outside its frames (0 to n).` | The **Hit frame** or the **Hold frame** is past the last picture. | Pick a frame that exists. |

## Workflow

1. Open the **Check** page.
2. Fix the errors first, from the top of the list.
3. Click each line to see the place, then use the fix in the tables above.
4. Fix or accept each warning.
5. Read the route line: it counts every room when no doorway or relic is missing.

## Figure

![The Problems list on the Check page](../../assets/ref-problems.png)
The Problems list on the Check page and in the problems panel, with two rooms that no doorway reaches.

## Check your result

- The list reads `No problems: ready to play.`
- **▶ Play from Start** starts without the errors dialog.

## Related pages

- [Check](../studio/check.md)
- [Map](../studio/map.md)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Rooms and doorways](../world/rooms-and-doorways.md)
- [Tiles and objects](tiles-and-objects.md)
