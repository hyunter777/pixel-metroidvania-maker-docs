# Sample game

The kit ships with a finished sample world. Play it to see every feature at work, then open it in the Studio to see how it is built.

## What is in it

| Item | Count |
|---|---|
| Rooms | 41, in the Keep, Cave, Ruins, Forest, Bamboo and Temple biomes |
| Save stones | 8 |
| Relics | 5: Dash, Air (double jump), Claw (wall jump), Strike (down slam), Bolt (Spirit Bolt) |
| Heart vessels | 5 |
| Sword shards | 2 |
| Mana vessels | 2 |
| Secret walls | 5 |
| Shortcut doors | 3 |
| Rune seals | 2 |
| Bosses | 3: the Gate Warden, the Cinder Harrier and the Banner Captain |
| Ending Altar | 1, in the Dawn Altar |
| Gear | 11 pieces: 4 weapons, 2 sub-weapons, 5 charms; 13 chests, 2 merchants, 2 elites. See [Combat and gear](../world/combat-and-gear.md) |
| People | 5, all in the Lantern Village, with 2 requests. See [People and requests](../world/people-and-requests.md) |
| Your own enemy | 1, the Dusk Ronin, made from the Samurai. See [Making your own enemies](../studio/own-enemies.md) |

A new game starts in the Ruined Gate. The route check of the sample world reads `41/41 rooms, 5 abilities: Dash > DoubleJump > WallJump > Slam > Bolt`.

## Places to find

| Room | Where | What is there |
|---|---|---|
| Spirit Hollow | Above Lantern Rest | The Bolt relic, with a rune seal beside it |
| Rune Cache | Behind the Spirit Hollow's rune seal | A sword shard |
| Ink Archive | West of the Sunken Library, behind a rune seal | A mana vessel behind a secret wall |
| Whispering Wood | West of the Ruined Gate | An outdoor room six screens long and two high, with a chest on the treetop route |
| Hollow Oak | The west end of the Whispering Wood | A chest inside the old trunk |
| Lantern Village | East of the Mountain Temple, above the Bamboo Grove | Five people, a merchant, a sign, a save stone and two requests. A hatch in the eastern lane drops into Grove's End |
| Grove's End | West of the Bamboo Grove | A Samurai, a chest on the roof, and a hatch down to the Whispering Wood |
| Temple Steps | West of the Mountain Temple, behind a Dash gate | The way up to the Banner Court and down to the Raiders' Camp. The Dusk Ronin stands here |
| Lantern Vigil | At the top of the Temple Steps | A save stone before the fight |
| Banner Court | West of the Lantern Vigil | The Banner Captain |
| Banner Treasury | Behind the Banner Court | A heart vessel, and a shortcut door to the camp |
| Raiders' Camp | West of the foot of the Temple Steps | Axe Raiders with other enemies, a chest on a roof, and the bell the Shrine Keeper asks for |
| Dawn Altar | East of Ember Summit, past the Gate Warden and the Cinder Harrier | The Ending Altar |

The five secret walls hide a mana vessel in a niche of the Ruined Gate, a heart vessel in a niche of the Wind Gallery, a sword shard above the ceiling of the Root Tunnel, the Iron Heart chest behind a cracked face in the Root Tunnel's low rock, and a mana vessel in the Ink Archive.

The six rooms around the Banner Court are optional: the Dash relic opens them, and the ending does not need them.

The three shortcut doors lead from the Sunken Vault back to the Echo Well (it opens from the vault side), from the Banner Treasury to the Raiders' Camp (it opens from the treasury side), and from the Ivy Nook down to the Ruined Gate (a down slam from above opens it).

## Play it

1. Open `Assets/PixelMetroidvania/Scenes/SampleGame.unity` and press Play.
2. Choose **NEW GAME**, then a slot.
3. Follow the doorways. A doorway that is sealed needs an ability you have not found yet.

## Open it in the Studio

1. Open **Tools > Pixel Metroidvania Maker > Studio**.
2. Drop `Assets/PixelMetroidvania/Data/SampleWorld.asset` on the world field if another world is open.
3. Press `F` on the Map page to see all 41 rooms.

Make a copy of `SampleWorld.asset` before you change it, so the original stays as a reference.

## Figure

![The Studio Map page showing the 41 rooms of the sample world.](../../assets/sample-map.png)

The sample world on the Map page.

## Check your result

The Check page of the sample world reads `No problems: ready to play.`, and the top bar badge reads **Ready**.

## Related pages

- [Controls](controls.md)
- [Abilities and gates](../world/abilities-and-gates.md)
- [Map](../studio/map.md)
- [Secrets, shortcuts and the ending](../world/secrets-and-ending.md)
