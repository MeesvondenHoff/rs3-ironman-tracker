# Powder of penance

Bron: https://runescape.wiki/w/Powder_of_penance (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37261534 · 2026-11-13
Categorieën: Prayer powder

{{Infobox Item
|name = Powder of penance
|image = 
|release = 4 January 2022
|update = This Week In RuneScape: Het's Oasis
|members = Yes
|quest = No
|restriction = surface
|tradeable = Yes
|equipable = No
|stackable = Yes
|disassembly = Yes
|value = 1000
|destroy = Drop
|actions = Scatter, Use, Drop, Examine
|kept = reclaimable
|exchange = gemw
|examine = A powder that can be used to restore Prayer upon taking damage.
|weight = 0
|configname = duel_arena_removal_scarab_powder_golden
|id = 52806
}}

Powder of penance is a prayer powder that restores prayer points equal to 2.5% of any damage received for 30 minutes when scattered, destroying the powder in the process. It can be created by grinding one dazzling whirligig shell.

This powder does not work in player killing situations.

The maximum amount of prayer points that can be received with the powder from a single hit caps at 100, equal to 2.5% of 4,000 damage. {{#vardefine:totalRestore|30*100/4*100}}Assuming a player receives the maximum 4,000 damage on average every 4 ticks, the powder would restore {{formatnum:{{#expr:{{#var:totalRestore}}}}}} total prayer points over its 30-minute duration. At 99 Prayer, this is equivalent to {{#expr:{{#var:totalRestore}}/327 round 0}} doses of super restore, which would cost {{NoCoins|{{#expr:{{GEP|Super restore (4)}}*({{#var:totalRestore}}/327/4) round 0}}|c}} to buy.

The prayer points received via powder of penance are calculated before the hellhound familiar, Conjure Phantom Guardian, and Animate Dead reduce the damage. The powder of penance restores the player's prayer points before the spirit shields' effect drains it. This results in the player's prayer turning off upon reaching 0 prayer points.

The behaviour of powder of penance is identical to the Penance aspect, but it is half the restoration percentage compared to the penance aspect.

Scattering the powder awards 0.5 Prayer experience.

==Creation==
{{Switch infobox
|text1 = Pestle and mortar
|item1 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|tool = Pestle and mortar
|skill1 = Herblore
|skill1lvl = 1
|skill1exp = 50.0
|mat1 = Dazzling whirligig shell
|mat1qty = 1
|output1 = Powder of penance
}}
|text2 = Telekinetic Grind
|item2 =
{{Infobox Recipe
|members = Yes
|ticks = 1
|process = Telekinetic Grind
|skill1 = Magic
|skill1lvl = 85
|skill1boostable = Yes
|skill1exp = 89
|skill2 = Herblore
|skill2lvl = 1
|skill2exp = 3000.0
|mat1 = Dazzling whirligig shell
|mat1qty = 60
|mat2 = Astral rune
|mat2qty = 2
|mat3 = Law rune
|output1 = Powder of penance
|output1qty = 60
}}
}}

==Update history==
{{UH|
* {{UL|type=update|update=Game Jam Farming Strike - This Week In RuneScape|date=6 May 2025}}
** By default, incense sticks and prayer powders are no longer cleared upon death.

* {{UL|type=patch|update=Summer Sanctum Patch Week - This Week In RuneScape|date=5 August 2024}}
** Fixed typo in the examine text of the Powder of Penance.
*** Changed from "A powder that can be used restore Prayer upon taking damage." to "A powder that can be used to restore Prayer upon taking damage."

* {{UL|type=patch|update=This Week In RuneScape: War's Reckoning|date=7 February 2022}}
** Prayer Powders now have tooltips stating their effects.

* {{UL|type=patch|update=This Week In RuneScape: Scattershot Ninja Strike|date=17 January 2022}}
** The warning given when attempting to stack a Prayer powder will now state the correct amount of time left.

* {{UL|type=patch|update=This Week In RuneScape: Eye of Het II & Oasis Restoration Continues!|date=10 January 2022}}
** Prayer Powders will now correctly disappear from the Buff Bar when depleted.

* {{UL|type=update|update=This Week In RuneScape: Het's Oasis|date=4 January 2022}}
** Added to game.
}}

{{Het's Oasis}}
