# Wilderness/Player versus player

Bron: https://runescape.wiki/w/Wilderness/Player_versus_player (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37207187 · 2026-10-14
Categorieën: Guides, Wilderness

The Wilderness is a very large and potentially, a dangerous player-versus-player area. When opt-in to PvP, dying will cause a player to lose all of their items. This guide aims to help players to safely navigate their way around the dangers of the Wilderness.

If you have accidentally opted into PvP, then talk to Vala in Edgeville to opt out.

==Skull status==
{{Main|Skull (status)#PvP Skull}}

Players are initially opted out of PvP and cannot engage in risky combat against other players in the dangerous area of the Wilderness. When opted into PvP, players will always be skulled while in the dangerous area of the Wilderness, indicated by a skull icon () above their character.

Players may be skulled by asking Vala in Edgeville to opt into PvP.

Having a skull is required to:
* Attack other players who are opted into PvP
* Use the hellfire bow
* Make the bandits at Wilderness Bandit Camp tolerant and access the camp's shop

==Death when skulled==
Death in the dangerous area of the Wilderness works differently if the player is skulled. Skulled players who die in the area will not be given a grave and will not be able to reclaim their items from Death. 

If a player dies with a skull in the Wilderness (and dungeons linked to the Wilderness, excluding the King Black Dragon's lair), they will drop all of their unprotected items upon death, unless activating the Protect Item prayer, scattering powder of item protection, or consuming a fury shark), in which they keep their most valuable item with them, up to three items if they are combined.

When killed by another player, the killer can pick up the victim's items, after which whatever they do not pick can be collected by other players, including the killed player. If the player dies while skulled, whether to a player or monster, they will respawn in Edgeville instead of Death's Office.

==Skulled restrictions==
While in the dangerous area of the Wilderness and skulled:
* Teleport restrictions apply.
* Coins cannot be put in the money pouch.
* Cosmetics are disabled unless it is a retro override of what the player currently has equipped.
* Disassembly is disabled.
* Tradeable dropped items are instantly available to be picked up by anyone.
* Sign of life, sign of death, portent of death, portent of life, or the Defence cape perk will not work.

==Wilderness levels==

Entering the dangerous area of the Wilderness while skulled provides restrictions based on the Wilderness level. The Wilderness level rises as one runs north and it is usually displayed in the area status interface, by default it is in the upper right portion of the screen.

The level represents the potential combat level difference between players that can engage in combat. For example, a Wilderness level of 1 means the player can attack and be attacked by players within one combat level of their own. Carrying the hellfire bow allows the player to be attacked by any level player.

{{Calc use|Calculator:Template/Combat/Wilderness}}
This calculator finds the range of combat levels that you can attack while in the Wilderness.
<pre class="jcConfig">
 template  = Calculator:Template/Combat/Wilderness
 form      = wildForm
 result    = wildResult
 param     = clevel|Combat level|3|int|3-152
 param     = wlevel|Wilderness level|1|int|1-75
</pre>
{| cellspacing="15" cellpadding="0"
| valign="top" width="300" | <div id="wildForm">This text will disappear if the form is loaded properly.</div>
| valign="top" | <div id="wildResult"> </div>
|}

==PvP combat restrictions==
Any player skulled within a particular level range of the player's combat level can be attacked in the dangerous area of the Wilderness. The range is calculated by taking the player's current combat level and adding or subtracting the current Wilderness level they are in. 

For example, a level 90 player in level 20 Wilderness means that any player within a combat level range of 70-110 can attack the player. 

Familiars in the dangerous area of the Wilderness also affect the player's combat level. If the player has no familiar following them, then their combat level is used, regardless of their Summoning level. For example, if a level 138 player enters the area without a familiar, then they will be considered a level 126 player. However, if they summon a familiar in the area, their combat level is returned to the standard 138 until the familiar dies or is dismissed.

In some cases, carrying specific items will remove this restriction, allowing players of any level to attack that player if they meet the requirements. One such item is the hellfire bow.

Combat levels that are different than the player's own level is displayed as a different colour. These colours range from ±10 of your combat level, from shades of green for levels that are slightly lower than the player's to red for levels slightly higher than the player's; 9 unique colours exist for this purpose.

{| class="wikitable"
! Level
! Colour
! Hex code
|-
| <nowiki>&ge; 10</nowiki>
| {{RSChat|(level+10)|colour=#ff0000|bg=#1d1d1d|shadow=no}}
| #ff0000
|-
| <nowiki>+9</nowiki>
| {{RSChat|(level+9)|color=#ff3000|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #ff3000
|-
| <nowiki>+8</nowiki>
| {{RSChat|(level+8)|color=#ff3000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+7</nowiki>
| {{RSChat|(level+7)|color=#ff3000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+6</nowiki>
| {{RSChat|(level+6)|color=#ff7000|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #ff7000
|-
| <nowiki>+5</nowiki>
| {{RSChat|(level+5)|color=#ff7000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+4</nowiki>
| {{RSChat|(level+4)|color=#ff7000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+3</nowiki>
| {{RSChat|(level+3)|color=#ffb000|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #ffb000
|-
| <nowiki>+2</nowiki>
| {{RSChat|(level+2)|color=#ffb000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+1</nowiki>
| {{RSChat|(level+1)|color=#ffb000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>&plusmn;0</nowiki>
| {{RSChat|<nowiki>(level&plusmn;0)</nowiki>|color=#ffff00|bg=#1d1d1d|shadow=no}}
| #ffff00
|-
| <nowiki>-1</nowiki>
| {{RSChat|(level-1)|color=#c0ff00|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #c0ff00
|-
| <nowiki>-2</nowiki>
| {{RSChat|(level-2)|color=#c0ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-3</nowiki>
| {{RSChat|(level-3)|color=#c0ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-4</nowiki>
| {{RSChat|(level-4)|color=#80ff00|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #80ff00
|-
| <nowiki>-5</nowiki>
| {{RSChat|(level-5)|color=#80ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-6</nowiki>
| {{RSChat|(level-6)|color=#80ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-7</nowiki>
| {{RSChat|(level-7)|color=#40ff00|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #40ff00
|-
| <nowiki>-8</nowiki>
| {{RSChat|(level-8)|color=#40ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-9</nowiki>
| {{RSChat|(level-9)|color=#40ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>&le; -10</nowiki>
| {{RSChat|(level-10)|color=#00ff00|bg=#1d1d1d|shadow=no}}
| #00ff00
|-
| Cannot attack
| {{RSChat|(level: ??)|color=#ffffff|bg=#1d1d1d|shadow=no}}
| #ffffff
|}

In the Wilderness, levels outside the combat range or in a safe area will appear white.

==PvP combat zones==

Throughout the dangerous area of the Wilderness there are two types of combat zones—single and multi-way zones. Most multi-way combat zones are indicated with a pile of markers with crossed swords as a visual indicator. When the player steps into a multi-way combat zone, crossed swords will also appear on their screen.

In single-way zones, two players in combat with each other will be unable to attack other players as long as they are in combat with each other. This also applies to summoning familiars; the owner(s) of the familiar(s) cannot intervene in the fight; although they will still attempt to attack, a game message will appear informing the owner that the familiar cannot attack in such a location.

In multi-way zones, there is no limit as to how many players and familiars can attack a single target as long as they are in that area. If a player is dragged from a single-way to multi-way area by a lava whip's special attack, there is a 10 second delay before the dragged player can be attacked by others (the dragged player in turn can only attack the player who dragged them in).

Similarly to combat level restrictions, carrying the hellfire bow removes the combat zone restriction, so a player carrying it will be treated as if they are in a multi-way zone.

==Team capes==
{{Main|Team cape}}
A team cape can help determine if someone is an ally or an enemy in PvP situations. If two players wear the same team cape, the other player will show up as a blue dot on the minimap rather than white, and the left-click "Attack" option will be moved to a right-click. If two players are wearing different team capes, then the "Attack" option for each other will both be left-click, regardless if one player has a higher combat level. These capes can be bought from cape merchants.

Players can also access their bank at a cape merchant as long as they are not in combat.

==Teleportation==
===Teleport restrictions===
While skulled, unknown magic in the dangerous areas of the Wilderness will cause most forms of teleportation to be intercepted, preventing the player from teleporting out safely. These typical teleports will only work at level 20 or lower dangerous Wilderness.

If the player is struck by a Teleport Block spell, then all forms of teleportation are disabled for five minutes (halved if applied when Protect from Magic/Deflect Magic is active).

Items that allow players to teleport up to level 30 Wilderness if skulled:
{| class="wikitable"
|-
| {{plinkt|Amulet of glory}}
|-
| {{plinkt|Combat bracelet}}
|-
| {{plinkt|Grand seed pod}}
|-
| {{plinkt|Pharaoh's sceptre}}
|-
| {{plinkt|Ring of life}}
|-
| {{plinkt|Ring of Wealth}}
|-
| {{plinkt|Ring of Fortune}}
|-
| {{plinkt|Luck of the Dwarves}}
|-
| {{plinkt|Skills necklace}}
|-
| {{plinkt|Saradominist token|pic=Dragon Saradominist token}}
|-
| {{plinkt|Zamorakian token|pic=Dragon Zamorakian Token}}
|-
| {{plinkt|Armadylean token|pic=Dragon Armadylean token}}
|-
| {{plinkt|Bandosian token|pic=Dragon Bandosian token}}
|-
| {{plinkt|Wilderness sword 4}}
|-
| {{plinkt|Obelisk shard}}
|-
| {{plinkt|Portable fairy ring}}
|-
| {{plinkt|Portable obelisk}}
|}

Methods that allow players to remotely teleport items up to level 30 Wilderness if skulled:
* Casting the Winter Storage special move
* Using the banking ability from an imp-in-a-box

The following teleport options entirely ignore the Wilderness level restrictions if skulled:
* Wilderness obelisks can be used to teleport to other obelisks randomly. After completing the hard Wilderness achievements, players are able to choose their destination.
* Players who have completed Spirit of Summer can use Jennica's ring to access several areas of the Spirit Realm. Extra locations are added with completion of Summer's End. However, players cannot teleport into the Spirit Realm if teleport blocked or in combat.

No teleport restrictions apply if the player is not skulled.

===Teleport recommendation===
These items are recommended to use as a level 20-30 teleport:

{| class="wikitable"
|+ Recommended level 20-30 teleportation methods
! colspan="2" | Item
! Value or reclaim cost
|-
| {{plinkt|Amulet of glory}}
| {{coins|{{GEP|Amulet of glory}}}}
|-
| {{plinkt|Combat bracelet}}
| {{coins|{{GEP|Combat bracelet}}}}
|-
| {{plinkt|Grand seed pod}}
| {{coins|{{GEP|Grand seed pod}}}}
|-
| {{plinkt|Ring of life}}
| {{coins|{{GEP|Ring of life}}}}
|-
| {{plinkt|Ring of Wealth}}
| {{coins|{{GEP|Ring of Wealth}}}}
|-
| {{plinkt|Skills necklace}}
| {{coins|{{GEP|Skills necklace}}}}
|-
| {{plinkt|Wilderness sword 4}}
| {{coins|100000}}
|-
| {{plinkt|Portable fairy ring}}
| {{coins|{{#expr: (5*{{Matcost|organic|raw}} + 2 * {{Matcost|healthy|raw}} + 2 * {{Matcost|fungal|raw}}) / 10 round 0}}}} 
|-
| {{plinkt|Portable obelisk}}
| {{coins|833334}} 
|-
| {{plinkt|Obelisk shard}}
| {{coins|{{GEP|Obelisk shard}}}}
|}

===Teleport Block===

{{Main|Teleport Block}}
Teleport Block is a spell that requires a Magic level of 85 and can only be cast on another player. If successful, it will prevent that player from using almost all forms of teleportation (both through spellbooks and through enchanted items) for 5 minutes. If the cast is successful but the target had Protect from Magic or Deflect Magic active when it was cast, the spell will only last for 2 minutes and 30 seconds. The spell will also wear off upon leaving the Wilderness by any means. 

The animation for teleport block is very small, spins quickly, and is dark purple so it is hard to see it in many places. Therefore, many players do not realise they have been teleport blocked, until they attempt to teleport. Players receive the message "A teleport block has been cast on you!" in their chatbox when they are hit with the teleport block spell.

==Useful items and effects ==
{| class="wikitable"
! colspan="2" | Item or effect
! style="width: 60ch" | Effect
! style="width: 60ch" | Notes
|-
| {{plinkt|Gorajian mushroom}}
| Heals 10% of the player's maximum health, and for 10 seconds afterwards, damage in PvP is reduced by a flat 15%.
| 60 seconds cooldown.
|-
| {{plinkt|Portent of restoration|pic=Attuned portent of restoration X}}
| Heals you when you drop below 50% health in combat.
|
|-
| {{plinkt|Wilderness sword|pic=Wilderness sword 4}}
| Offers several teleports into the wilderness. Wilderness sword 4 allows teleportation from level 30 wilderness.
|
|-
| {{plinkt|Hard Wilderness Tasks|pic=Wilderness Tasks|size=30}}
| Ability to choose your arrival destination when using Wilderness obelisk, portable obelisk, and obelisk shard.
|
|-
| {{plinkt|Enhanced Excalibur}}
| Heals the player over time.
| 5 minute cooldown
|-
| {{plinkt|Fury shark}}
| Heals the player and grants the ability to protect one additional item for up to one minute after being consumed.
| Player-killers may wait a minute for its effect to run out; bring more than one if relied upon. Stacks with Protect Item and/or powder of item protection for a maximum of five items protected while unskulled or three if skulled.
|-
| {{plinkt|Protect Item|size=30}}
| Protect an additional item.
| Stacks with fury shark and/or powder of item protection for a maximum of five items protected while unskulled or three if skulled.
|-
| {{plinkt|Powder of item protection}}
| Protect an additional item for up to thirty minutes after being scattered.
| Stacks with fury shark and/or Protect Item for a maximum of five items protected while unskulled or three if skulled.
|-
| {{plinkt|Phoenix necklace}}
| Automatically restores the wearer's life points by 30% of maximum if they drop below 20% of the maximum.
| Destroyed after use. 
|-
| {{plinkt|Ring of life}}
| Automatically teleport the wearer to their respawn point if they have less than 10% of their life points remaining.
| Phoenix necklace is activated first. Destroyed after use.
|-
| {{plinkt|Ogre flask (salt water)}}
| rowspan="4" | Provides infinite run energy.
|
|-
| {{plinkt|Stamina potion}}
|
|-
| {{plinkt|Salt-water spring|size=30}}
|
|-
| {{plinkt|Globetrotter boots}}
|
|-
| {{plinkt|Adrenaline potion}}
| Gives 25% adrenaline, useful for getting to the adrenaline requirement for threshold or ultimate abilities. 
| 120 seconds cooldown.
|-
| {{plinkt|Pack yak|pic=Pack yak pouch}} or other Beasts of Burden
| Allows the player to carry additional items and its special move allows you to bank items at level 30 Wilderness or below.
| If used on a stack of items, it will only bank one.
|-
| {{plinkt|Imp-in-a-box}}
| Allows you to bank items at level 30 Wilderness or below. Cannot be used while in combat.
| Can bank stacks of items at once.
|-
| {{plinkt|Mobile}}
| Halves the cooldown of Surge, Escape, Barge and Dive.
|
|-
| {{ilinkt|Disruption Shield}}
| The next hit you receive from a player or NPC is negated.
| 60 seconds cooldown
|-
| {{plinkt|Camouflage potion}}
| When consumed, the potion removes the player's minimap dot for 1 minute.
|-
| {{plinkt|Persistent Rage|size=30}}
| Generates adrenaline when outside of combat at a rate of 5% every 1.2 seconds.
| 
|}

==Preventing exposure==
You may choose a world with a low population of players or a world with lots of other players training in the Wilderness, to reduce the chance of being targeted by a player killer.

You can also avoid being attacked by switching worlds if you see a player killer approaching. Turn the Private Chat to "Friends" or "Off" to prevent player killers from using the online status to follow you from one world to another.

One of the best strategies to identify a player killer before they get close to you is to restrict the "entry path" to your location. Player killers may be identified if they have combat gear equipped, though equipment may be unequipped (overrides do not work with PvP enabled), or if they have a combat familiar such as a steel titan, ripper demon, or pack yak summoned. The player killers may be able to invade from the dungeon below, therefore the dungeon entrance is another potential risk.

==Escape strategies==
Escaping an enemy attacking you can be rather simple depending on the skill of the other player. Firstly you should enable protection prayers corresponding with the enemies' attack style, this will ensure you take less damage while you're trying to get away. Be aware that the enemy can remove your over-head protections with Sacrifice. After 4.8 seconds, be sure to enable your prayers again to reduce the damage taken again.

While running away be sure to use Surge or Dive when it's off cooldown to put distance between you and the enemy player. Having the Mobile perk equipped on an augmented piece of gear will let you surge every 10 seconds instead of the default 20. Running between solid objects that players cannot attack through will give you time for you to leave combat and lobby or hop world. 

Mobile will not be as effective against melee attackers, as they also have access to Barge/Greater Barge, which acts as a pseudo-Mobile. They do not share a cooldown with Mobile/Escape/Dive, essentially allowing a melee attacker to cover twice as much space in the less than or the same amount of time as you would have from a single use of Surge or Dive, with or without Mobile. The best bet in this case is to hope to catch the attacker off-guard with a well-timed Surge/Dive and a bind.

If skulled, try to keep prayer as high as possible as the attacker is more inclined to use Smite or Soul Split, which drains prayer. Neglecting your prayer might cause you to get smited, losing your +1 item on death and adding substantial risk if you're risking more in the first place.

You may wish to bring along a cheap and effective player killing weapon to defend yourself. A viable strategy is to bring a blisterwood staff and some air and nature runes, and provided that standard spells are enabled, you will have some casts of Snare, which should help them defend against melee player killers. Antipoison potions may also be helpful. Food, prayer restoring potions, and a Beast of Burden familiar for more food and potions are very useful to escape from them.

Immortality may be used to revive oneself upon death within 30 seconds of activation. In the Wilderness, any teleblock previously cast on the player will be cleared upon revival.

{{Minigames}}
