# Wilderness threat system

Bron: https://runescape.wiki/w/Wilderness_threat_system (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37201749 · 2026-10-10

{{Deleted content|update=Wilderness Ninja Strike! - This Week In RuneScape}}
{{Infobox Activity
|image = no
|release = 1 August 2022
|update = Wilderness Reborn & New Quest - This Week In RuneScape
|removal = 13 March 2023
|removalupdate = Wilderness Ninja Strike! - This Week In RuneScape
|areas = Wilderness
|members = No
}}
The Wilderness threat system was added to Wilderness on 1 August 2022 as part of a massive update. Following the conclusion of the battle with Zamorak, the Wilderness has become an increasingly dangerous place. A threat level was the measurement of the system, which slowly accumulates over time, or faster if the player performs various activities in the Wilderness. To prevent the area from being completely AFK, various threats were added in the form of damaging projectiles and flash mobs that increase in frequency the higher the player's threat is.

Regardless if the player opts in or out of PvP, whenever the player was in the Wilderness, a threat level would begin building up while being active or even idle. The threat level would increase based on the following:

* Spending time in the Wilderness (one level every 10 minutes inside)
* Killing monsters in the Wilderness
* Gathering resources using certain Wilderness nodes
** Fishing, hunting black salamanders, and Smithing in the Wilderness don't increase the threat.
* Completing a Wilderness Flash Event increases the threat by two to eight levels (even if the player does not gain experience directly and instead receives a lamp)

Threat level increases by one every time one of the above criteria is met. When killing monsters, every three or four kills equates to one threat level gained, regardless of the monster's combat level - e.g rats still provide the same contribution as a revenant dragon. There were a few exceptions to this - on a slayer task, it required twice as many monsters to increase one level. In Wilderness Flash Events, the levels only applied in combat events after the event ends - e.g the King Black Dragon adds two or three levels, while pyrefiends could add up to five levels per event.

For skilling, threat increased depending on the skill being trained and the resource that was being gathered. For example, cutting bloodwood trees would increase threat for every 4 actions that provided a log, but hunting charming moths increased threat with every 14 catches. Additionally, threat was not increased for skilling in the Wilderness that did not involve the nodes directly. Cutting the logs from a bloodwood tree would generate threat, but fletching the logs gathered would not.

Threat was retained for as long as the player remains within the Wilderness and resets when leaving to a non-Wilderness zone or upon death. Areas that were in the Wilderness but were not considered such (e.g. the Corporeal Beast's Lair, Mage arena bank, Spirit Realm) would reset the threat level. The threat level caped at level 10. Trail-be-gone and Trail-be-gone (max strength) reduced the threat level by 1 and all levels respectively when used. Obsidian palmstones would prevent the build-up of threat, being consumed whenever the player would have obtained a threat level.

Every threat level increased the damage the player dealt and took by 1%. Higher threat levels increased the Slayer points awarded by Mandrith from completing Slayer tasks. Mandrith awarded players (15 + player's threat level) slayer points after completing every task. On every 10th task, players were awarded with (15 + player's threat level) x 5. On every 50th task, players gained (15 + player's threat level) x 15. In addition, it increased the frequency of which the player would obtain Wilderness events.

Two random Wilderness events could occur at any time while the player was in the Wilderness. While each event had a minimum cooldown time, the code had various variables which could further increase the time for the event to occur:

* The main volcano would launch a shard (Ranged) or magical ember (Magic) towards the player. These projectiles could appear even when the player was in an underground dungeon (even though this does not logically make sense). The damage dealt and frequency was based on the threat level. While the damage was hard typeless, successfully praying against the attack (or having volcanic protection) would significantly reduce incoming damage; activating the correct prayer reduced the damage by approximately 75% while selecting an incorrect prayer (either Protect from Missiles against a Magic projectile or vice versa) seemed to give a 25% damage reduction. Protect from Melee was completely ignored. Prayer flicking did work but has to be precisely timed as the damage was calculated one tick before the hitsplat appears. Disruption Shield and other defensive abilities did not negate either type of damage. 
** When a projectile from the volcano appeared, the player got the following message: 
*** {{RSFont|You sense the magical embers of the volcano, hurtling towards you.|color=#eb2f2f}} if it is in magic, along with a flaming ball.
*** {{RSFont|You sense a shard of the volcano, shooting towards you like an arrow.|color=#eb2f2f}} if it is in ranged, along with a green projectile.
** The damage scaled with threat and the player's maximum health - Constitution levels and armours that gave a health bonus, such as Cryptbloom armour - temporary boosts like sailfish did not count.
::: {| class="wikitable"
! Threat !! Base damage
|-
| 0 || 4% of the player's maximum life points
|-
| 1 || 815
|-
| 2 || 12.72% of the player's maximum life points
|-
| 3 || 1,726
|-
| 4 || 22.4% of the player's maximum life points
|-
| 5 || 2,732{{NamedRef|damage|t}}
|-
| 6 || 
|-
| 7 || 4,203
|-
| 8 || 
|-
| 9 || 50.8% of the player's maximum life points
|-
| 10 || 57.2% of the player's maximum life points
|}

* Monsters would form flash mobs to ambush the player; a game message appeared stating: {{RSFont|The creatures of the Wilderness disapprove of your continued stay...|color=red}}. These monsters will initially be aggressive to the player they were intended for and spawn around them, but will attack other players should the targeted player run out of range, die or are provoked by another player. They would despawn in roughly a minute regardless if they're in combat or not. The monsters that appeared were set on specific combat brackets and weighting:
** Mobs could spawn in constricted areas (even in spots where they would be unable to move due to surroundings), but cannot spawn on elevated levels, mostly due to a lack of space to position them.
** The amount of monsters spawned corresponds to the player's threat level, which assigned "weight" to them. The higher the threat level, the more weight was added, resulting in larger mobs.
*** At no threat, the player can expect a single monster from the normal weight table, while at max threat, the player can expect 0-3 monsters from the hard weight table (0 being rare) and 4-7 from the normal weight table.
** Killing the monsters that spawned would reward drops as usual, although clearing the whole mob (which was completely unfeasible due to the randomness and time limit) did not give any additional rewards.
** The monsters that appeared did not factor in the player's Slayer level, so it was possible to get a mob that they can't kill.
** The monsters that spawned appeared in four combat brackets based on which one the player's combat level fell in. Bolded text indicates if the monster had high weight:
*** Combat bracket 3-39: Skeleton, giant skeleton, revenant imp, revenant goblin, revenant icefiend, lesser demon, green dragon, revenant werewolf
*** Combat bracket 40-79: greater demon, lesser demon, blue dragon, revenant cyclops, revenant hellhound, greater demon pyromancer, greater demon savage, dragonstone dragon, revenant demon
*** Combat bracket 80-109: black demon, greater demon, lesser demon, dragonstone dragon, black dragon, abyssal savage, abyssal beast, abyssal lord, hellhound (Wilderness), dark beast (Wilderness), revenant demon, revenant ork, revenant dark beast, greater demon brute, greater demon sage, onyx dragon, revenant knight, revenant dragon
*** Combat bracket 110+: black demon, greater demon, dragonstone dragon, onyx dragon, abyssal savage, abyssal beast, abyssal lord, dark beast (Wilderness), hellhound (Wilderness), revenant demon, revenant ork, revenant dark beast, revenant knight, revenant dragon, greater demon berserker, greater demon ash lord, Ripper Demon, acheron mammoth, hydrix dragon
** Elite variants of the monsters (that have them) can spawn, however it is not confirmed whether or not these appear as an individual spawn or when the preceding monster was killed.
*** Due to the mammoth's combat mechanics, the mammoth would not initiate combat until attacked.
*** Due to how ripper demons worked in the Wilderness, they would be unable to use their adrenaline-gaining mechanics unless struck first.
*** The Zamorakian Undercity demons, ripper demons and acheron mammoths have a larger aggression range compared to other monsters.

After an event, a cooldown timer activated which prevented the player from getting the event again for a set amount of time. This timer decreased by 1 for every extra threat level. Volcano attacked occur twice as frequently compared to flash mobs. At no threat, the player could expect a volcano attack after 18+ minutes pass of in-game time and a flash mob every 36+. At max threat, the player could expect a volcano attack after 8+ minutes pass, and the subsequent decreased in volcano time in turn caused the mob timer to drop to 16+ minutes.

==Update history==
{{UH|
* {{UL|type=ninja|update=Wilderness Ninja Strike! - This Week In RuneScape|date=13 March 2023}}
** The Threat system has been removed from the Wilderness.
*** Items related to the Threat system have lost their effect, become untradeable and can now be high alched.

* {{UL|type=patch|update=Double XP & Retro Dragon Claws - This Week In RuneScape|date=20 February 2023}}
** Wilderness threat monsters will no longer spawn inside the Fort Forinthry safe area.

* {{UL|type=update|update=Double XP Continues! - This Week In RuneScape|date=15 August 2022}}
** Wilderness Ambushes now drop loot and count for Slayer Tasks.

* {{UL|type=patch|update=300 Million Party & DXP! - This Week In RuneScape|date=8 August 2022}}
** Additional sound effects have been added for the following:
*** Wilderness Volcano random event (projectile)
*** Wilderness ambushes (spawn sound)
** Fixed an issue where creatures spawned in via the Wilderness threat system could appear at higher mapping levels, making it look like they are floating.

* {{UL|type=update|update=Wilderness Reborn & New Quest - This Week In RuneScape|date=1 August 2022}}
** A threat system has been introduced. Your threat level now increases while completing activites in the Wilderness. As the threat level rises:
*** You will deal more damage and take more damage.
*** Ambushes will occur more often, with larger groups of enemies and more difficult monsters.
*** The Volcano will hit you harder and more often.
}}

{{Wilderness}}
