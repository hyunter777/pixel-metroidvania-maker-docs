# First world in ten minutes

This tutorial builds a three-room world from nothing: an entrance with a save stone, a corridor with a relic, and a boss room behind a Dash gate. Then you play it from the start.

## What you need

- The kit installed (see [Installation](installation.md)).

## 1. Make the world

1. Open **Tools > Pixel Metroidvania Maker > Studio**.
2. Press **New World** on the top bar, type `MyWorld` and press **Save**.

The world has one room, **Entrance**, with a Player Start, and the Map page shows it.

## 2. Add two rooms from templates

1. On the Map page choose the **Add Room** tool. The template list opens on the left.
2. Click **Corridor** in the list.
3. Move the mouse over the cell to the right of Entrance. The outline is green: click. A two-screen corridor appears, joined to Entrance by a doorway.
4. Click **Boss Room** in the list, then click the cell to the right of the corridor. The boss room appears with the Gate Warden in it, joined to the corridor.
5. Press `F` to see all three rooms.

## 3. Place a save stone and a relic

1. Double-click **Entrance**. The Room page opens.
2. Open the **Objects** group and choose **Save**.
3. Click the tile just above the floor, a few tiles right of the hero's start. A save stone appears.
4. Press `1` to go back to the map and double-click the corridor.
5. Open the **Relics** group, choose **Dash relic** and click a tile just above one of the ledges.

## 4. Lock the boss room

1. Press `1` for the Map page and choose the **Link / Gate** tool.
2. Click once on the border between the corridor and the boss room. The doorway mark turns the Dash gate colour: a crystal wall now blocks the way until the hero has the Dash.

## 5. Check the world

1. Press `4` for the Check page.
2. The route reads `3/3 rooms, 1 ability: Dash`: a new game finds the Dash before the gate.
3. The list holds one warning: `There is no Ending Altar, so the game has no ending.` The world plays without one. To finish the game, double-click the boss room, open the **Objects** group, choose **Ending altar** and click a tile just above the floor behind the boss. The list then reads `No problems: ready to play.`

## 6. Play it

1. Press **▶ Play from Start** on the top bar.
2. Save at the stone, take the Dash relic in the corridor, break the crystal wall with a dash and fight the Gate Warden.
3. Stop Play Mode. Press `Ctrl+S` to save the project; the play test already saved the world asset.

## Figure

![The new three-room world on the Map page with a Dash gate between the corridor and the boss room.](../../assets/first-world.png)

The finished world: Entrance, Corridor and Boss Room.

## Check your result

The Check page shows the route `3/3 rooms` and no errors (the top bar badge reads **Ready**, or **1 warning** without the altar), and the game opens the crystal wall only after the Dash relic is taken.

## Next steps

- Paint your own rooms on the [Room](../studio/room.md) page.
- Add enemies from the [Enemies and bosses](../world/enemies-and-bosses.md) list.
- Give the world more abilities and gates: [Abilities and gates](../world/abilities-and-gates.md).
