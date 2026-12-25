# Built paths and structures

A room's path can be a building instead of rock: stone bases, wooden walkways on posts, tiled roofs to stand on, and halls, gates and bridges behind them. This page lists the three built tiles, how posts appear, the Structure object and the front backdrop layer.

## What you need

- A world open in the Studio.
- A biome with built pieces: the kit's **Bamboo** and **Temple** biomes have them. In other biomes the built tiles take the look of rock and ledges.

## Where it is

- Brushes: the **Built** group on the [Room](../studio/room.md) page: **Masonry**, **Walkway**, **Roof** and **Structure**.
- Pieces per biome: the **Built pieces** card of a biome on the [Biomes](../studio/biomes.md) page.
- Code: `Assets/PixelMetroidvania/Runtime/Data/Tiles.cs` (the tile characters) and `Assets/PixelMetroidvania/Runtime/Game/RoomView.cs` (how the pieces are laid).

## The built tiles

| Character | Brush | Collision | In the game |
|---|---|---|---|
| `b` | Masonry | Solid | A stone base. One picture cut into 16 x 16 pieces covers every masonry tile; its rim and tufts follow the open sides. |
| `_` | Walkway | One-way | A wooden floor: the hero jumps up through it and stands on it, like a ledge. The pieces at its two ends differ from the middle. |
| `r` | Roof | One-way | A tiled roof to stand on. Its eaves show under each roof tile. |

A run of walkway or roof tiles gets four pieces: the middle, the left end, the right end, and a single tile alone. Without these pieces in the biome, masonry looks like rock and walkways and roofs look like ledges.

## Posts

The game sets wooden posts under walkways and roofs by itself:

- A post stands under each free end, and under every fifth tile counted from the left end, except one or two tiles from the right end.
- It reaches down to the first tile below that is not air: rock, masonry, a ledge, another walkway or spikes. Its pieces are the top, the repeating shaft and the foot.
- An end that rests against a solid tile gets no post.
- Where the post would be longer than 12 tiles, there is none.

Posts have no collision. A built floor on posts gets no ledge bracket.

## Structures

A **Structure** is a picture of the room's biome placed like an object: a hall, a gate, a bridge arch, a lantern or a bell. It has no collision and nothing of it is saved.

| Field | Does |
|---|---|
| **Piece** | The picture, from the **Structures** list of the room's biome. |
| **In front** | Off: behind the floors, with the wall props. On: in front of the hero, as a dark shape close to the eye. |

- The picture stands with its bottom middle on the object's tile.
- A structure stands on rock or masonry as well as in air; the Check page gives it no `buried in rock` warning.
- Pick the piece above the canvas before placing, or pick a placed structure and change its **Piece** in the side panel.
- A piece placed on a bigger one goes in front of it, whichever was placed first.
- Lanterns and lit windows of the Temple biome light the hero and the floor near them.
- A piece missing from the biome shows as `(missing)` and draws nothing.

A built path reads best when the walkways and roofs sit where the structure's own floors and roof are: a 5-tile-high hall under a walkway, its upper storey under a roof.

The Temple biome has 29 pieces: halls and gates, and what a village needs, such as house fronts, an inn curtain, a market stall, a well, a shrine, a handcart, baskets, benches, banners, signs and strings of lanterns.

## The front layer

A backdrop layer with **In front** on shows in front of the hero and slides past faster than the room, like leaves close to the eye. It keeps its place up and down on screen. Keep the middle of its picture clear, so the hero stays in view.

## Jump reach

The hero rises about 5.6 tiles. Steps of 4 or 5 tiles between floors work well; a walkway 5 tiles above a floor is in reach with a plain jump. See [Rooms and doorways](rooms-and-doorways.md).

## The sample world

Above the Whispering Wood, ledges in the tree tops lead up to the built rooms, among them:

- **Bamboo Grove** (Bamboo, 2 screens wide): stone piers and an arched bridge over bamboo stakes, and a two-storey hall whose floor and roof are walkways.
- **Mountain Temple** (Temple, 2 x 2 screens): the way in under a stone gatehouse, terraces, a long gallery on posts, a summit with a bell and a hall whose roof holds a chest.
- **Lantern Village** (Temple, 3 screens wide): an inn, houses on two levels, a stall, a watch post and a shrine.

## Workflow

1. On the **Map** page, set the room's **Biome** to Bamboo or Temple.
2. On the **Room** page, open the **Built** group. Paint **Masonry** for the ground and bases.
3. Paint **Walkway** for floors in the air and **Roof** for the tops of buildings. The posts appear by themselves.
4. Choose **Structure**, pick a piece above the canvas, and click where its bottom middle stands.
5. Press **▶ Play Test Room** and climb the path.

## Figure

![The Bamboo Grove: a bridge and a two-storey hall made of built tiles and structures](../../assets/world-built-paths.png)
The Bamboo Grove of the sample world: the bridge, the hall floors and the roof are walkways and roof tiles; the hall walls are structures.

## Check your result

- With **Game tiles** on, the Room page shows posts under walkways and roofs, and the structures in place.
- In a play test, the hero stands on walkways and roofs and drops through them with Down + Jump.
- The Check page reports no problem for the structures.

## Related pages

- [Room](../studio/room.md)
- [Biomes page](../studio/biomes.md)
- [Biomes](biomes.md)
- [Tiles and objects](../reference/tiles-and-objects.md)
- [Replacing the art](../extending/art.md)
