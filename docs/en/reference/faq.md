# FAQ

Short answers to the questions that come up most when building a world with the kit. Each answer points to the page with the full details.

## What you need

- The kit imported and the Studio open (**Tools > Pixel Metroidvania Maker > Studio**).

## Where it is

The answers refer to the Studio pages (Map, Room, Enemies, People, Gear, Check, Play Test, Settings), the assets in `Assets/PixelMetroidvania/Data`, and the game's own menus.

## Questions

### Do I need to write code to make a world?

No. Rooms, doorways, gates, pickups, enemies, bosses, people and requests are all placed in the Studio, and the hero and boss numbers are fields on data assets. An enemy that walks and strikes with a weapon needs no code either; see [Making your own enemies](../studio/own-enemies.md). Code is needed for a new ability, a flying or shooting enemy and a new boss. See [First world in ten minutes](../getting-started/first-world.md).

### How large can a room be?

A room is 1 to 16 screens wide and 1 to 6 screens high, and the view scrolls through it without a break. One screen is 40x23 tiles. Set the size with the **Width** and **Height** sliders in the side panel. See [Rooms and doorways](../world/rooms-and-doorways.md).

### How do I choose where a new game starts?

Place the **Start** brush in a room: that room becomes the start room. The side panel's **Make start room** button and the **Start room** field on the Settings page set the start room too. See [Settings page](../studio/settings.md).

### Can I keep more than one world?

Yes. Each world is its own asset. Press **New World** for a new one, and pick the world to edit in the Studio's top bar. A normal Play uses the world on the **World** field of `Pixel Metroidvania Game`; a Studio play test uses the world shown in the Studio. See [Menus and assets](menus.md).

### How do I test a room behind a gate without playing up to it?

Open the **Play Test** page, tick the abilities the hero has, set the hearts and choose where the hero appears. Then select the room and press **▶ Play Test Room** (or P). **▶ Play from Start** always plays a new game with no abilities. See [Play Test page](../studio/play-test.md).

### Do play tests overwrite my save slots?

No. Play tests use slot 9, a scratch slot the title menu never shows. It starts fresh with every test. See [Save data](../extending/save-data.md).

### How do I clear my saves?

Press **Open Save Folder** on the Studio's Settings page and delete `slot0.json`, `slot1.json`, `slot2.json` and their `.bak` copies. In the game, NEW GAME on a used slot asks "OVERWRITE SLOT n?" and starts that slot over. See [Menus, saves and settings](../game/menus-and-saves.md).

### How do I change the number of starting hearts?

Set **Max Health** in the Damage group of `Assets/PixelMetroidvania/Data/FeelSettings.asset`. Each heart vessel the player takes adds one more. See [Hero feel](../extending/feel.md).

### How do I make a boss easier or harder?

Open the Enemies page and unfold **Numbers** under the boss card. Change health, speeds, wind-ups or damage, then press **▶ Fight** to try it. See [Boss numbers](../extending/boss-numbers.md).

### How is the completion percentage worked out?

Each room visited counts 1, each relic 3, each heart vessel, sword shard or mana vessel 2 and each boss 4. The percentage is the share of the world's total; it reads 100% only when everything is found. See [Save stones, hearts and relics](../world/pickups.md).

### Can I use my own art and sounds?

Yes. Replace files under `Assets/PixelMetroidvania/Art` with your own of the same name, then press **Rebuild Art Set**. Put your own sounds in on the Studio's **Sounds** page. See [Replacing the art](../extending/art.md) and [Sounds and music](../extending/sounds.md).

### How do I add a person who talks?

Open the **People** page, press **+ Person**, write their lines and press **Place in a room**. See [People page](../studio/people.md).

### Can players change the keys?

Yes. In the game, **SETTINGS > CONTROLS** rebinds every keyboard action. The binds are stored in `settings.json` next to the save slots. See [Controls](../getting-started/controls.md).

## Figure

![Studio window](../../assets/ref-faq.png)
The Studio window, where most answers on this page start.

## Check your result

Pick one answer and follow its steps in the Studio. The linked page has a "Check your result" step of its own.

## Related pages

- [Troubleshooting](troubleshooting.md)
- [Problems list](problems.md)
- [Studio overview](../studio/index.md)
- [Menus and assets](menus.md)
