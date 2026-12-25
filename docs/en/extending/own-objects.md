# Your own objects and events

Add new objects, new enemies and new game rules without opening a single kit file. Your scripts live in your own folder; the Studio finds them, gives each one a brush, saves them in the world and spawns them in play. A kit update leaves your folder untouched.

There are two parts:

- **Game events**: the moments of a game (a room entered, an enemy killed, a boss beaten and more) your scripts listen to.
- **Your own objects**: a class with a `MakerObject` attribute becomes a brush on the Room page, like the kit's own objects.

## What you need

- A code editor and basic C# knowledge.
- Your own folder under `Assets`, with an assembly definition that references `PixelMetroidvania.Runtime`. The example folder below shows one.

## Where it is

| File | What it holds |
| --- | --- |
| `Runtime/Game/GameEvents.cs` | `GameEvents`: every event, with what it hands to your listener. |
| `Runtime/Game/MakerObjects.cs` | The `MakerObject` attribute and the `CustomObject` base class. |
| `Runtime/Game/GameCustom.cs` | How the game spawns your objects, `ShowToast` and `MetroidvaniaGame.Current`. |
| `Assets/PixelMetroidvania/Examples/Extensions` | Three working examples: a hint statue, a hopping enemy and a kill counter. |

An enemy that walks and strikes with a weapon needs no script: see [Making your own enemies](../studio/own-enemies.md).

## Game events

Subscribe to an event in `OnEnable` and unsubscribe in `OnDisable`. A listener that throws an error is logged and skipped, and the game goes on.

```csharp
using PixelMetroidvania;
using UnityEngine;

public class BossBell : MonoBehaviour
{
    void OnEnable()  { GameEvents.BossDefeated += OnBoss; }
    void OnDisable() { GameEvents.BossDefeated -= OnBoss; }
    void OnBoss(BossEnemy boss) { Debug.Log(boss.DisplayName + " is down"); }
}
```

| Event | Hands over | When |
| --- | --- | --- |
| `GameStarted` | `bool` | A new game (true) or a continue (false) starts. |
| `RoomEntered` | `RoomData` | The hero enters a room, the first room of a game included. |
| `Saved` | `RoomData` | The hero saves at a save stone. |
| `AbilityGained` | `Ability` | A relic is taken. |
| `ItemTaken` | save id, `EntityKind` | A relic, heart vessel, sword shard, mana vessel, key or one of your saved objects is taken. |
| `EnemyKilled` | `Enemy` | An enemy dies. Bosses count too. |
| `BossDefeated` | `BossEnemy` | A boss is beaten. |
| `PlayerHurt` | damage, health left | The hero takes a hit. |
| `PlayerDied` | nothing | The hero's health reaches zero. |
| `GoldGained` | amount, new total | Gold is picked up. |
| `PersonTalked` | `PersonData` | A talk with a person begins. |
| `RequestAccepted` | `RequestData` | The hero takes a request. |
| `RequestDone` | `RequestData` | A request is finished and paid. |
| `EndingReached` | nothing | The hero reaches the Ending Altar. |

The kit drops every listener when play mode starts, so none are left over from an earlier run. A script with no object in the scene hooks in with `[RuntimeInitializeOnLoadMethod]`, as the kill counter example does.

## Your own objects

Put the `MakerObject` attribute on a class that derives from `CustomObject` (an object) or from `Enemy` or one of the kit's enemies (an enemy).

```csharp
[MakerObject("my_spring", Label = "Spring", Icon = "Assets/MyGame/Art/spring.png", Color = "#7AD7F0")]
public class Spring : CustomObject
{
    public override void Spawned() { ShowSprite(Resources.Load<Sprite>("spring")); }   // Assets/MyGame/Resources/spring.png
    void Update() { if (HeroTouches(1f, 0.5f)) Game.player.body.vel.y = 18f; }
}
```

| Attribute field | Use |
| --- | --- |
| key (first value) | The name the world saves. Keep it unique and never change it once a world uses it. |
| `Label` | The brush name on the Room page. The class name when empty. |
| `Group` | The palette group the brush goes in: `Custom` by default, or a kit group such as `Enemies`. A new name makes a new group. |
| `Icon` | The asset path of a sprite for the Studio's room picture. A coloured box when empty. |
| `Color` | The brush colour, as `#RRGGBB`. |
| `Saved` | True gives each placed object a save id, so `MarkTaken` remembers it across saves. |

| `CustomObject` member | Use |
| --- | --- |
| `Spawned()` | Called once when the room loads, after the fields below are set. |
| `Game` | The running game: the hero (`Game.player`), the room (`Game.Grid`) and the save (`Game.Save`). |
| `Data` | The object as placed: its tile, its key and the side panel's **Text** (`Data.item`). |
| `Feet` | The world position of the bottom middle of its tile. |
| `ShowSprite(sprite, order)` | Shows a sprite lit by the room's light, standing on its tile. |
| `HeroTouches(width, height)` | True while the hero overlaps a box of that size on the object's tile. |
| `MarkTaken()`, `Taken` | Remember in the save that the object is used up; a taken object stays gone. Needs `Saved = true`. |
| `Game.ShowToast(title, line, seconds)` | Shows a message at the top of the screen, like the kit's pickups. |

An enemy class gets the kit's health bar, hits, drops, elites and saves. Override `Think` to change how it moves, as the Hopper example does. A boss needs a kind of its own, with its seal, bar and save; see [Adding an enemy](new-enemy.md#a-new-boss).

## The example folder

`Assets/PixelMetroidvania/Examples/Extensions` holds three examples in their own assembly, `PixelMetroidvania.Examples`. Copy the folder as a start for your own, or delete it; the kit does not need it.

| Example | Shows |
| --- | --- |
| `HintStatue` | An object with a picture that shows the side panel's **Text** when the hero stands at it. A vertical bar splits the title from the line under it. |
| `Hopper` | A new enemy made from `Crawler`: same art, health and gold, plus a hop every second and a half. Its brush is in the **Enemies** group. |
| `KillCountAchievement` | A script with no object that listens to `EnemyKilled` and shows a message after ten kills. |

## Workflow

1. Make a folder for your scripts, for example `Assets/MyGame/Scripts`, and add an assembly definition that references `PixelMetroidvania.Runtime`.
2. Write a class with the `MakerObject` attribute, as above.
3. Back in the Studio, open the Room page: the brush is in its group. Place it like any other object.
4. Pick the object to type its **Text** in the side panel. The **Key** row shows which class makes it.
5. Press **▶ Play Test Room**.

The Check page warns when a world holds an object whose key no class has, for example after a class was renamed or deleted. The game leaves such an object out, and the Room page marks it in red as **Missing**.

## Figure

![The Room page with the example hint statue picked](../../assets/extend-objects.png)
The Room page with the Custom group open and the example hint statue picked: its key and its text in the side panel.

## Check your result

1. The project compiles with no errors in the Console.
2. The Room page shows your brush in its group.
3. Place the object, press **▶ Play Test Room**, and the object appears and acts. Your event listeners run in the same play.

## Related pages

- [Adding an enemy](new-enemy.md)
- [Adding an ability](new-ability.md)
- [Room page](../studio/room.md)
- [Save data](save-data.md)
- [Problems list](../reference/problems.md)
