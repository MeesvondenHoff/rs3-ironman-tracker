# Nemi Forest

Bron: https://runescape.wiki/w/Nemi_Forest (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37299991 · 2026-11-28

{{Redirect|NF|the Fort Forinthry quest|New Foundations}}
{{Infobox Location
|name = Nemi Forest
|image = Nemi Forest.png
|release = 13 July 2015
|update = Raids - The Liberation of Mazcab
|members = Yes
|location = Mazcab
|music = None
|map = {{Map|mapID=682|x=4187|y=793}}
|leagueRegion = Desert
}}

Nemi Forest is an area on Mazcab. It is randomly generated, similar to Dungeoneering floors. It will reset as soon as no players are in the previous instance.

While most of the edge of the forest comprises impassable terrain, it can be accessed by walking into the depression found near the Mazcab guides, marked on the map with transportation icons. There is no interactable element to enter the forest; players must physically walk into the opening.

You are able to find various tools to help explore additional areas of the forest. Each tool is used to remove a specific obstacle. Over time, the forest changes if no one is in the instance, and you will have to remove these obstacles again. If the obstacles are removed, they will disappear for everyone. Removing obstacles does not give experience or reputation. When leaving the forest, any tools will be removed from your inventory. Tools are also destroyed upon use. Logging out in the forest will place you outside of it.

The forest shelters an ancient goebie in a clearing accessible during the Call of the Ancestors quest, and afterward by speaking to a ranger. Hidden, until recently, from the airut the goebie directs the player to the temple where three young Goebies undergo trials to learn powerful magic.

A traitor may occasionally spawn in the forest. Killing him is one of the possible tasks given by Trinks.

Extremely rarely (once a week per world, or less){{CitePodcast|episode=o65}}, a wild Krar Jnr will spawn in the forest, which is then broadcast to all players currently in the forest with the message {{RSFont|You hear a howling in the distance!}} The first player to interact with the wild Krar Jnr will claim it as a pet in the pet interface.

==Getting there==
Nemi Forest is located in the northwest of Mazcab. It covers most of the western portion of the map.

From the world window, head north, and down the hill. Then, head west at the gates of the Liberation of Mazcab.

==Obstacles==
Obstacles require various tools to pass. Some obstacles block off large areas, some have an object that grants experience beyond them, while many are dead ends where 1-5 monsters may spawn at a time. Up to 25 total monsters may spawn this way per forest instance, and monsters can spawn from the same location multiple times.

{| class="wikitable"
! Source
! Tool
! Barrier
|-
| Fire pit
| Burning log
| Web
|-
| Mysterious weapon
| Mysterious axe
| Barricade
|-
| {{na}}
| Lightning
| Pillars
|-
| Axe in stake
| Raider axe
| Bound logs
|-
| Mysterious statue
| Mysterious staff
| Mysterious statues
|-
| {{na}}
| Goebie
| Portal
|}

==Experience rewards==
{{Whitelisted FC|FC Nemi}}

Throughout the forest, there are random activities that grant experience as well as 5 reputation each. A total number of 45 reputation can be earned each day. They are not limited to a single person, but you are limited to doing each activity once per day; e.g., you can do multiple Prayer activities, but you can't pray at the Obelisk twice in one day. It does not stack with any bonus experience.

Skillers attempting to use the Prayer activities would be asked if they wish to gain prayer experience if they have level 1 Prayer; otherwise experience is awarded automatically. They will still gain 5 reputation even if they select no. 

{| class="wikitable lighttable align-center-1" width="auto"
|-
!Skill
!Action
|-
|{{Skill clickpic|Prayer}}||Pay respects at an obelisk
|-
|{{Skill clickpic|Prayer}}||Cleanse a water pool
|-
|{{Skill clickpic|Prayer}}||Heal an explorer
|-
|{{Skill clickpic|Prayer}}||Free a dead monk's spirit
|-
|{{Skill clickpic|Farming}}||Cure a fungal growth
|-
|{{Skill clickpic|Dungeoneering}}||Open a chest
|-
|{{Skill clickpic|Farming}}||Check health mushrooms
|-
|{{Skill clickpic|Mining}}||Mine the corruption from red rocks
|-
|{{Skill clickpic|Farming}}||Check health mysterious flowers
|}

The experience gained from the action is based on your level, according to the following formula, where X is the experience you gain and L is the level in the relevant skill.

<math>X=\frac{2}{3}(L^2 -2L +100)</math>

<pre class="jcConfig">
 template  = Template:Nemi Forest calc
 form      = nfc
 result    = reward
 param     = level|Skill level|1|int|1-120
</pre>
{{calc use|Template:Nemi Forest calc}}
{| class="wikitable"
!Nemi Forest experience calculator
|-
| <span id="nfc">Calculator failed to load</span>
|-
!Result
|-
| align="center" | <span id="reward">0 Experience Points</span>
|}

==Mechanics==
Nodes in the forest are generated according to a list. Initially, the forest picks one initial node, and the next node placed in the forest will be the node next on the list. Once the last node on the list is used, the next node will be the first node. The map is generated from the south-west in rows going east and each next row will be a bit more north than the previous row. Nodes are also placed in this order, which means that if one single row contains an Obelisk and an explorer it must have a pool in between.

===Ordering of node placement===
* Obelisk
* Water pool
* Explorer
* Dead monk
* Fungal growth
* Chest
* Mushrooms
* Red rocks
* Mysterious flowers

==Update history==
{{UH|
* {{UL|type=update|update=This Week In RuneScape: Premier Club & Daily Challenge Upgrades|date=15 November 2021}}
** Daily challenges have been reworked. There are no longer specific challenges that must be completed in the Nemi Forest.

* {{UL|type=patch|update=This Week In RuneScape - 05/10/20#Patch Notes|date=5 October 2020}}
** You can no longer skip the Nemi Forest loading area using the Surge ability.

* {{UL|type=patch|update=Patch Notes (25 April 2016)|date=25 April 2016}}
** Players no longer disconnect if they attempt to mine with a skillchompa equipped.

* {{UL|type=patch|update=Patch Notes (1 September 2015)|date=1 September 2015}}
** Some grammar errors have been corrected.

* {{UL|type=patch|update=Patch Notes (20 July 2015)|date=20 July 2015}}
** The pet NPC in the forest has been given the correct name.
** A number of daily challenges based around Nemi Forest have been added.

* {{UL|type=update|update=Raids - The Liberation of Mazcab|date=13 July 2015}}
** Added to game.
}}

==Trivia==
* It is possible for multiple instances of the same node to spawn in one forest. They are all connected, so the duplicates cannot grant extra experience or reputation. Duplicate nodes will not spawn unless every node is present in the forest.
* Like the Dungeoneering and Dominion Tower instances, player text can be seen throughout the forest, regardless of proximity.

==References==
{{Reflist}}

{{Nemi Forest}}
{{Mazcab}}
{{Call of the Ancestors}}
