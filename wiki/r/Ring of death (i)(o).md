# Ring of death (i)(o)

Bron: https://runescape.wiki/w/Ring_of_death_(i)(o) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37293264 · 2026-11-24

{{variant|base ring=ring of death|imbued only=ring of death (i)|overcharged only=ring of death (o)}}
{{Infobox Item
|version1 = new
|version2 = broken
|name1 = Ring of death (i)(o)
|name2 = Ring of death (broken) (i) (o)
|image1 = 
|image2 = 
|release = 1 April 2019
|update = Combat Integrity - Patch Week
|members = Yes
|quest = No
|tradeable = No
|stacksinbank = No
|gimstorage = Yes
|equipable1 = Yes
|equipable2 = No
|stackable = No
|destroy = Drop
|disassembly = No
|actions = Wear, Check charges
|actions_equipped = Check charges
|value = 255000
|kept = reclaimable
|ikod = {{GEP|Ring of death}}
|examine1 = When wearing this ring, you will revive but take increasing damage over time, and have a chance to gain adrenaline upon killing your enemy.
|examine2 = You'll need to use an onyx on this ring to repair it before you can use it. This has been imbued and overcharged.
|weight = 0.006
|configname1 = mob_enchanted_hydrix_ring_overcharged_used
|id1 = 47739
|configname2 = mob_enchanted_hydrix_ring_overcharged_broken
|id2 = 47740
}}
{{Synced switch
|version1 = 
|version2 = 
}}
The ring of death (i)(o) is a ring of death that has been overcharged to provide it with more degradation charges and imbued to increase the damage bonuses for all styles by 3. The overcharged ring can be created from the regular ring by Death in exchange for 5 cut onyxes and 25 black stone hearts (worth {{NoCoins|{{GEP|Onyx|5}}+{{GEP|Black stone heart|25}}|c}} in total), after unlocking the ability to overcharge the ring for 150 Reaper points. The overcharge increases the maximum equipment charges from 100,000 to 500,000.

Other than the increased stats and charge capacity, the overcharged imbued ring is identical to the base ring. The per-charge repair cost is also the same ({{NoCoins|{{GEP|Onyx|0.3|round=0}}|c}}). This means that repairing the ring to full capacity requires 10 cut onyxes instead of 2.

The ring continues to provide the same passive effects as before:
* When a target is killed there is a 50% chance to restore the wearer's adrenaline by 1% per 1,500 of the target's maximum life points, to a maximum of 5% adrenaline.
* If the wearer dies, they will be revived at full life points and get a damage over time effect that lasts until death or return to a safe area. When this happens, the player receives the message: {{RSFont|Your ring of death protects you from death...but your life force is being drained.|color=green}}

Creating an overcharged ring only increases capacity, it does not add any additional charges (it must be still charged with additional cut onyx). For example, a ring that starts off fully charged (100,000 charges) will be at 20% charge after conversion.

==Combat stats==
{{Infobox Bonuses
|bucketname = new
|requirements = None
|class = hybrid
|slot = ring
|tier = 0
|armourTier = n/a
|armourDamageTier = 88
|degrades = 500000
|repair_cost = -1
|prayer = 3
|strength = 33.0
|ranged = 33.0
|magic = 33.0
|necromancy = 33.0
}}

==Creation==
{{Switch infobox
|text1 = From overcharged
|item1 = {{Infobox Recipe
|method = From overcharged
|members = Yes
|ticks = 1
|facility = Armoursmith
|skill = No
|mat1 = Ring of death (o)
|mat1cost = No
|mat2 = Teci
|mat2cost = No
|mat2qty = 15000
|output1 = Ring of death (i)(o)
|output1cost = No
}}
|text2 = From imbued
|item2 = {{Infobox Recipe
|method = From imbued
|members = Yes
|ticks = 1
|facility = Death
|skill = No
|misc1 =  Must have purchased the "Ring of Death (o)" unlock from Death's Store.
|mat1 = Ring of death (i)
|mat1cost = No
|mat2 = Onyx
|mat2qty = 5
|mat3 = Black stone heart
|mat3qty = 25
|output1 = Ring of death (i)(o)
|output1cost = No
}}
}}

==Comparison with other rings==
{{Main|Comparison of combat rings}}

==Usage cost==
{{Usage Cost Combat Charge
|charges = 500000
|method1item1 = Onyx
|method1qty1 = 10
}}

==Update history==
{{UH|
* {{UL|type=update|update=Combat Style Refinements & March Marketplace Drop|date=9 March 2026}}
** Equipment damage values made consistent with their tier over all equipment
*** Damage bonuses: 27.7 → 33.0

* {{UL|type=update|update=New Skill: Necromancy - This Week In RuneScape|date=7 August 2023}}
** Given a 27.7 damage bonus in Necromancy.

* {{UL|type=patch|update=Patch Week 2 - This Week In RuneScape|date=30 January 2023}}
** Ring of Death's cooldown is no longer removed during certain boss phase changes.
** The Ring of Death's effect now correctly applies to all Instakill mechanics.
** Dev note! Thanks for feedback on the Ring of Death since the recent update. You've told us that damage mitigation effects combined with healing abilities make the Ring of Death's effect too easy to survive, which trivialises many instakill mechanics.. Instakills were also confusing, as we had multiple forms with the same visual effects. These are now defined as:
*** Full instakill: No signs or Ring of Death allowed - will display the skull with 'Instant Kill' text.
*** Soft instakill: Signs and Ring of Death allowed - will display the skull without text.
*** High damage: Deals lots of damage but isn't technically an instakill.
*** The starting damage value will now be 20% of the killing blow, within the range of 150 to 2000. A soft instakill will automatically start at 2,000, so you can survive the mechanic, but it will still be tough to survive long enough for the kill. The timer will now last until you either die or return to a safe area, allowing higher-level players to survive longer... but not indefinitely.
*** Following these changes, the sign will now take priority over the Ring of Death and be the first to activate.

* {{UL|type=patch|update=Mobile Lobby Updates & Raptor's Rampage Continues - This Week In RuneScape|date=16 January 2023}}
** A Phoenix necklace will no longer reset the cooldown and effect of the Ring of Death.
** The Ring of Death's 'Return to Life' passive no longer prevents player from looting boss corpses and chests after the fight.

* {{UL|type=ninja|update=TWIR: Ninja Strike 15#Patch Notes|date=23 November 2020}}
** God Books, illuminated god books, and Erethdor's grimoire now toggle 'off' upon death while you have a ring of death equipped. This behaviour is in-line with scrimshaws and intended to prevent charges from being wasted while preparing for combat.

* {{UL|type=patch|update=Patch Notes (9 September 2019)|date=9 September 2019}}
** Item effects are no longer cleared from the buff bar when the Ring of Death activates.

* {{UL|type=patch|update=Patch Notes (15 April 2019)|date=15 April 2019}}
** Overcharged rings of death can now be worn via the action bar.

* {{UL|type=update|update=Combat Integrity - Patch Week|date=1 April 2019}}
** Added to game.
}}

==References==
{{Reflist}}

{{rings}}
{{Soul Reaper}}
{{Hydrix}}
{{Liberation of Mazcab}}
