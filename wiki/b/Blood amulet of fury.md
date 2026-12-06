# Blood amulet of fury

Bron: https://runescape.wiki/w/Blood_amulet_of_fury (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37251371 · 2026-11-13
Categorieën: Items that have passive effects, Healing

{{External|os=Amulet of blood fury}}
{{redirect|Blood amulet|other blood neckwear|Blood necklace (disambiguation)}}
{{Infobox Item
|version1 = new
|version2 = used
|version3 = empty
|name1 = Blood amulet of fury
|name2 = Blood amulet of fury
|name3 = Blood amulet of fury (empty)
|image1 = 
|image2 = 
|image3 = 
|release = 10 November 2014
|update = Prifddinas - Lost City of the Elves - Part 2
|members = Yes
|quest = No
|tradeable = No
|stacksinbank = No
|gimstorage = Yes
|stacksinbank1 =
|equipable = Yes
|stackable = No
|disassembly = No
|options1 = Wear, Check charges
|options2 = Wear, Check charges
|options3 = Wear
|options_equipped1 = Check charges	
|options_equipped2 = Check charges
|options_equipped3 = N/A
|value = 202000
|alchable = No
|destroy = Drop
|kept = reclaimable
|ikod = {{#expr:1000000+{{GEP|Amulet of fury}}}}
|tooltip = passive
|examine = A very powerful onyx amulet with blood necklace capabilities.
|weight = 0.01
|configname1 = enchanted_onyx_blood_amulet_new
|id1 = 32703
|configname2 = enchanted_onyx_blood_amulet_used
|id2 = 32704
|configname3 = enchanted_onyx_blood_amulet_empty
|id3 = 32705
|calcvalue = {GETotal¦Amulet of fury¦Blood necklace shard}
}}
{{Synced switch
|version1 = 
|version2 = 
|version3 =  
}}
A blood amulet of fury is a neck slot item made by combining an amulet of fury with a blood necklace shard. This process requires 80 Crafting, which can be assisted, and awards 200 experience. However, the process cannot be reversed, and the amulet permanently becomes untradeable. When created, it is fully charged.

This item has the same combat stats as a normal amulet of fury, but also has the following effect:
*When damaged and on damaging attack:
**33.3% chance to deal 200-500 damage to your target and heal you by the same amount.
**12 second cooldown.

This amounts to an average of 1400 damage per minute. The amulet will target the monster that last damaged the wearer or the monster the wearer last damaged (whichever was most recent), and any other nearby monsters (even if they aren't in combat with the wearer). The maximum the amulet can heal per activation is 1,200 life points. If the amulet was intended to do more damage than its target had left (e.g. the target had 240 life points, and the amulet rolled to hit a 500), then the amulet will still heal the full amount to its wearer.

The blood amulet of fury shares its passive effect with the brawler's, farsight, arcane, and occultist's blood necklaces. Although the blood amulet of fury has weaker individual bonuses compared to the other four necklaces, it is the most well-rounded of the five by providing a style bonus to all combat styles, and the only one to provide a Prayer bonus. Therefore, it is the recommended amulet if the healing effect is desired when using multiple different combat styles.

If the blood amulet of fury is lost on death in a PvP situation, it is valued at 50,000 coins and will be dropped for that.

{{clear|left}}
==Combat stats==
{{Infobox Bonuses
|bucketname = new
|requirements = None
|class = none
|slot = neck
|tier = n/a
|armourTier = n/a
|armourDamageTier = 65
|degrades = 60000
|repair_cost = 1000000
|prayer = 3
|strength = 37.3
|ranged = 37.3
|magic = 37.3
|necromancy = 37.3
|image = Blood amulet of fury equipped.png
}}

==Passive effect==
* When damaged and on damaging attacks: 33.3% chance to deal 200-500 damage to your target and heal you by the same amount.
* 12 second cooldown.

===Exceptions===
The passive effect does not work against most boss monsters, specifically ones that are immune to reflect damage (i.e. Deflect curses, etc). The exceptions to this (i.e. the passive effect will work) are:
* The Dagannoth Kings
* The Corporeal Beast
* The Kalphite Queen
* The Kalphite King
* Beastmaster Durzag
* Yakamaru
* The main 4 God Wars Dungeon generals: Commander Zilyana, K'ril Tsutsaroth, General Graardor, and Kree'arra
* The main 4 Heart of Gielinor generals: Helwyr, Gregorovic, Vindicta and Gorvek, and the Twin Furies

==Creation==
{{Infobox Recipe
|members = Yes
|ticks = 1
|skill1 = Crafting
|skill1lvl = 80
|skill1boostable = Yes
|skill1exp = 200.0
|mat1 = Amulet of fury
|mat2 = Blood necklace shard
|output1 = Blood amulet of fury
|output1cost = no
}}

==Degradation and repair==
The amulet degrades in combat, and lasts for 60,000 charges before it becomes empty. Although the amulet has a wear option when the amulet runs out of charge, it cannot be equipped. A full recharge costs:
* 2,000 blood runes (effective cost {{NoCoins|{{GEP|Blood rune|2000}}|c}}) (recharge by simply "use" the blood runes on the amulet)
** If recharged in Drakan's crypt south of Burgh de Rott, this is reduced to 1,600 blood runes (effective cost {{NoCoins|{{GEP|Blood rune|1600}}|c}})
* {{NoCoins|1000000|c}} at a Repair NPC
* {{NoCoins|1000000|c}} with a 0.5% discount per Smithing level of the repairer at an armour stand, which is {{NoCoins|450,000|c}} at level 110 Smithing
** The level at which the cost is equal to blood runes is {{#expr:{{#vardefineecho:lv|{{#expr: (1 - {{GEP|Blood rune|2000}}/1000000)/0.005}}}} round 1}} Smithing; thus, using blood runes is {{#ifexpr:{{#var:lv}} > 0|cheaper for level {{#expr:ceil({{#var:lv}})-1}} Smithing and lower, and using an armour stand is cheaper for level {{#expr:floor({{#var:lv}})+1}} Smithing and higher|never cheaper}}.
** Within Drakan's crypt, the crossover level increases to {{#expr: (1 - {{GEP|Blood rune|1600}}/1000000)/0.005 round 1}} Smithing.

{{Repair cost|1000000|round=up}}

==Usage cost==
{{Usage Cost Combat Charge
|charges = 60000
|method1desc = Repair NPC, armour stand, whetstone
|method1item1 = Coins
|method1qty1 = 1000000
|method1smithing = true
|method2desc = Backpack
|method2item1 = Blood rune
|method2qty1 = 2000
|method3desc = Drakan's crypt
|method3item1 = Blood rune
|method3qty1 = 1600
}}

==Comparison with other neckwear==
{{Main|Comparison of combat amulets and necklaces}}

==Update history==
{{UH|
* {{UL|type=update|update=Combat Style Refinements & March Marketplace Drop|date=9 March 2026}}
** Equipment damage values made consistent with their tier over all equipment
*** Damage bonuses: 32.7 → 37.3

* {{UL|type=update|update=Shooting Star Refresh - This Week In RuneScape|date=16 December 2024}}
** Blood amulet of fury can now be stored in Group Ironman storage.

* {{UL|type=update|update=New Skill: Necromancy - This Week In RuneScape|date=7 August 2023}}
** Given a 32.7 Necromancy damage bonus.

* {{UL|type=patch|update=This Week In RuneScape: War's Reckoning|date=7 February 2022}}
** Addressed feedback regarding the combat item tooltips from last month's Ninja Strike:
*** Fleshed out the Blood Amulet(s) tooltip with more details regarding damage, cooldown and chance of activation.

* {{UL|type=patch|update=Patch Notes (8 June 2020)|date=8 June 2020}}
** Fixed a problem that was causing the Blood Amulet of Fury to appear the wrong colour if compressed textures were turned on.

* {{UL|type=patch|update=Patch Notes (10 August 2015)|date=10 August 2015}}
** It is no longer possible to pick up blood fury amulets after a PvP death.

* {{UL|type=patch|update=Patch Notes (13 July 2015)|date=13 July 2015}}
** Blood necklaces will no longer interrupt single-way PvP.

* {{UL|type=ninja|update=Patch Notes (13 July 2015)|date=13 July 2015}}
** The blood necklace's healing effect's top-end damage has been reduced.

* {{UL|type=patch|update=Patch Notes (5 May 2015)|date=5 May 2015}}
** Hardmode Commander Zilyana can no longer be killed from the blood necklace effect.

* {{UL|type=patch|update=Patch Notes (13 April 2015)|date=13 April 2015}}
** Blood necklaces will no longer interrupt single way PvP.

* {{UL|type=patch|update=Patch Notes (19 January 2015)|date=19 January 2015}}
** Players can no longer attempt to repair a blood necklace at 100% durability.

* {{UL|type=update|update=Prifddinas - Lost City of the Elves - Part 2|date=10 November 2014}}
** Added to game.
}}

==Trivia==
* When using 2000 blood runes to recharge the amulet, players can first choose to charge it with 1 blood rune to get 0.1% charge leaving 1999 blood runes left. Using the remaining runes on the amulet will let players choose 1980 runes to be use on the amulet instead of 1999. Choosing 1980 will charge the amulet to 100%, leaving behind 19 blood runes extra. It is currently unknown whether this is a bug.

{{Amulet}}
