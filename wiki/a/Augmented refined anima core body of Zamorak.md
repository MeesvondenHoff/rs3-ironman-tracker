# Augmented refined anima core body of Zamorak

Bron: https://runescape.wiki/w/Augmented_refined_anima_core_body_of_Zamorak (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37255333 · 2026-11-13

{{Variant|augmented=refined anima core body of Zamorak|refined=Augmented anima core body of Zamorak}}
{{Infobox Item
|version1 = charged
|version2 = uncharged
|name1 = Augmented refined anima core body of Zamorak
|name2 = Augmented refined anima core body of Zamorak (uncharged)
|image1 = 
|image2 = 
|release = 13 June 2016
|update = Ninja Fixes to Invention - Live Stream Info - Other News
|members = Yes
|quest = No
|tradeable = No
|stacksinbank = No
|gimstorage = Yes
|equipable = Yes
|stackable = No
|disassembly = Yes
|actions = Wear, Check, Use, Disassemble, Examine
|actions_equipped = Remove, Check, Examine
|actions_bank = Wear
|value = 500000
|destroy = You must augment another one using an augmentor. In addition, you will lose all the item's XP and gizmos.
|kept = reclaimable
|examine = Armour infused with the might of Zamorak.
|weight = 9.979
|configname1 = gwd2_ranged_body_upgraded_augmented
|id1 = 37551
|configname2 = gwd2_ranged_body_upgraded_augmented_uncharged
|id2 = 37552
|calcvalue = {#expr: {GETotalqty¦name1=Augmentor¦qty1=1¦name2=Divine charge¦qty2=36} + {CVP¦Refined anima core body of Zamorak} }
}}

The augmented refined anima core body of Zamorak is created by using an augmentor and divine charges on a refined anima core body of Zamorak.

{{Augmented perks|type=armour}}

{{Augmented degrade|d2d=y|refac=y|level=85|slot=torso}}

{{Clear|left}}
==Combat stats==
{{Infobox Bonuses
|bucketname = charged
|requirements = {{sc|defence|85}}
|class = ranged
|slot = body
|tier = 85
|invtier = 85
|type = power
|degrades = 100000
|repair_cost = -1
|armour = 442.5
|ranged = 31.8
|image = Augmented refined anima core body of Zamorak equipped.png
}}

==Creation==
{{Infobox Recipe
|members = Yes
|ticks = 5
|facility = Inventor's workbench
|skill1 = Invention
|skill1lvl = 16
|skill1boostable = 
|skill1exp = 100
|misc1 =  Discover: Augmented armour
|misc2 =  Discover: Augmentor
|mat1 = Refined anima core body of Zamorak
|mat1cost = calcvalue
|mat2 = Augmentor
|mat3 = Divine charge
|mat3qty = 36
|output1 = Augmented refined anima core body of Zamorak
|output1cost = no
}}

==Usage cost==
{{Usage Cost Combat Charge
|charges = 100000
|method1item1 = Serenic essence
|method1qty1 = 3
|method1item2 = Sliskean essence
|method1qty2 = 3
|method1item3 = Zamorakian essence
|method1qty3 = 3
|method1item4 = Zarosian essence
|method1qty4 = 3
|method1item5 = Augmentor
|method1item6 = Divine charge
|method1qty6 = 36
}}

==Disassembly==
Disassembling this item also returns the anima core body of Zamorak.
{{Disassembly
|level = 85
|category = ranged body
|special = Avernic[1]
|alwaysgivesaspecialmaterial = yes
|returnsitems = Anima core body of Zamorak
|augmented = yes
|recurcost=<nowiki>{{GETotalqty|name1=Augmentor|qty1=1|name2=Divine charge|qty2=36}} + {{CVP|Refined anima core body of Zamorak}} - {{GEP|Anima core body of Zamorak}}</nowiki>
}}

{{Augmented levelling|85}}

==Transcript==
{{Hastranscript|item}}

==Update history==
{{UH|
* {{UL|type=update|update=Combat Style Refinements & March Marketplace Drop|date=9 March 2026}}
** Equipment damage values made consistent with their tier over all equipment
*** Damage bonus: 32.5 → 31.8

* {{UL|type=patch|update=Update:Winter Patch Week - This Week In RuneScape|date=15 December 2025}}
** Removed all visuals of invention cogs from augmented items.

* {{UL|type=update|update=Ninja Fixes to Invention - Live Stream Info - Other News|date=13 June 2016}}
** Added to game.
}}

{{Ranged bodies}}
