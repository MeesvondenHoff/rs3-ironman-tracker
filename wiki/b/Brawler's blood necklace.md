# Brawler's blood necklace

Bron: https://runescape.wiki/w/Brawler's_blood_necklace (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37251282 · 2026-11-13
Categorieën: Items that have passive effects, Healing

{{Infobox Item
|version1 = new
|version2 = used
|version3 = empty
|name1 = Brawler's blood necklace
|name2 = Brawler's blood necklace
|name3 = Brawler's blood necklace (empty)
|image1 = 
|image2 = 
|image3 = 
|release = 10 November 2014
|update = Prifddinas - Lost City of the Elves - Part 2
|members = Yes
|quest = No
|tradeable = No
|stacksinbank = No
|stacksinbank1 = 
|equipable = Yes
|stackable = No
|disassembly = No
|actions1 = Wear, Check charges, Use, Drop, Examine
|actions2 = Wear, Check charges, Use, Drop, Examine
|actions3 = Wear, Use, Drop, Examine
|actions_equipped1 = Remove, Check charges, Examine
|actions_equipped2 = Remove, Check charges, Examine
|actions_equipped3 = Remove, Examine
|actions_bank = Wear
|value = 600000
|alchable = No
|destroy = Drop
|kept = reclaimable
|ikod = 4000000
|examine = The energy from this necklace is channelled into melee power. It has blood necklace capabilities.
|weight = 0.02
|configname1 = rand_reward_melee_blood_necklace_new
|id1 = 32700
|configname2 = rand_reward_melee_blood_necklace_used
|id2 = 32701
|configname3 = rand_reward_melee_blood_necklace_empty
|id3 = 32702
}}
{{Synced switch
|version1 = 
|version2 = 
|version3 = 
}}
The brawler's blood necklace is a melee necklace, created by combining a brawler's knockout necklace with a blood necklace shard. This requires 80 Crafting, awards 200 Crafting experience, can be assisted, and cannot be reversed. When created, it is fully charged.

This item has the following effect:

* When damaged and on damaging attack:
** 33.3% chance to deal 200–500 damage to your target and heal you by the same amount.
** 12-second cooldown.

The necklace has a passive effect that activates every 12 seconds and damages monsters in combat with the wearer for 200 to 500 life points, while healing the wearer for the same amount. The necklace will target the monster that last damaged the wearer or the monster the wearer last damaged (whichever was most recent), and any other nearby monsters (even if they aren't in combat with the wearer).

The maximum the necklace can heal per activation is 1,200 life points. If the necklace was intended to do more damage than its target had left (e.g. the target had 240 life points, and the necklace rolled to hit a 500), then the necklace will still heal the full amount to its wearer.

If you die in the Wilderness with the brawler's blood necklace, it will drop 50,000 coins instead of the item.

==Combat stats==
{{Infobox Bonuses
|bucketname = new
|requirements = {{sc|attack|80}}
|class = none
|slot = neck
|tier = n/a
|armourTier = n/a
|armourDamageTier = 80
|degrades = 60000
|repair_cost = 1000000
|strength = 46.0
|meleeaccuracy=84
|image = Brawler's blood necklace equipped.png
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
|skill1boostable = 
|skill1exp = 200.0
|mat1 = Brawler's knockout necklace
|mat1cost = no
|mat2 = Blood necklace shard
|output1 = Brawler's blood necklace
|output1cost = no
}}

==Degradation and repair==
The necklace degrades in combat, and lasts for 60,000 charges before it becomes empty. Even after the necklace runs out of charge, it retains its combat bonuses and may be equipped and used, but without the healing effect. A full recharge costs:
* 3,000 blood runes (effective cost {{NoCoins|{{GEP|Blood rune|3000}}|c}})
** If recharged in Drakan's crypt south of Burgh de Rott, this is reduced to 2,400 blood runes (effective cost {{NoCoins|{{GEP|Blood rune|2400}}|c}})
* {{NoCoins|1000000|c}} at a Repair NPC
* {{NoCoins|1000000|c}} with a 0.5% discount per Smithing level of the repairer at an armour stand
** The Smithing level at which the cost is equal is {{#expr:{{#vardefineecho:lv|{{#expr: (1 - {{GEP|Blood rune|3000}}/1000000)/0.005}}}} round 1}}; thus, using blood runes is {{#ifexpr:{{#var:lv}} > 0|cheaper for level {{#expr:ceil({{#var:lv}})-1}} Smithing and lower, and using an armour stand is cheaper for level {{#expr:floor({{#var:lv}})+1}} Smithing and higher|never cheaper}}.
** Within Drakan's crypt, the crossover level increases to {{#expr: (1 - {{GEP|Blood rune|2400}}/1000000)/0.005 round 1}}.

Unlike most other items repairable on an armour stand, the repair of blood necklaces is rounded up to the nearest 1% of the charge (e.g. repairing a necklace with 52.5% charge remaining will charge for a 48% repair).

==Usage cost==
{{Usage Cost Combat Charge
|charges = 60000
|method1desc = Repair NPC, armour stand, whetstone
|method1item1 = Coins
|method1qty1 = 1000000
|method1smithing = true
|method2desc = Backpack
|method2item1 = Blood rune
|method2qty1 = 3000
|method3desc = Drakan's crypt
|method3item1 = Blood rune
|method3qty1 = 2400
}}

==Comparison with other neckwear==
{{Main|Comparison of combat amulets and necklaces}}

==Update history==
{{UH|
* {{UL|type=patch|update=Daemonheim Drift - Hiscores now live!|date=18 May 2026}}
** Given a +84 melee accuracy bonus, to match the non-blood version.

* {{UL|type=hidden|update=Dungeoneering Remastered: Dive in Today!|date=11 May 2026}}
** Empty variant renamed from "Brawler's knockout necklace (empty)" to "Brawler's blood necklace (empty)".

* {{UL|type=update|update=Combat Style Refinements & March Marketplace Drop|date=9 March 2026}}
** Equipment damage values made consistent with their tier over all equipment
*** Damage bonus: 44.1 → 46.0

* {{UL|type=ninja|update=Patch Notes (13 July 2015)|date=13 July 2015}}
** The blood necklace's healing effect's top-end damage has been reduced.

* {{UL|type=patch|update=Patch Notes (13 July 2015)|date=13 July 2015}}
** Blood necklaces will no longer interrupt single-way PvP.

* {{UL|type=patch|update=Patch Notes (5 May 2015)|date=5 May 2015}}
** Hardmode Commander Zilyana can no longer be killed from the blood necklace effect.

* {{UL|type=patch|update=Patch Notes (13 April 2015)|date=13 April 2015}}
** Blood necklaces will no longer interrupt single way PvP.

* {{UL|type=patch|update=Patch Notes (19 January 2015)|date=19 January 2015}}
** Players can no longer attempt to repair a blood necklace at 100% durability.

* {{UL|type=update|update=Prifddinas - Lost City of the Elves - Part 2|date=10 November 2014}}
** Added to game.
}}

{{Dungeoneering rewards}}
{{Blood necklaces}}
{{Necklace}}
