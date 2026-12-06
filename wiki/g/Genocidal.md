# Genocidal

Bron: https://runescape.wiki/w/Genocidal (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37293211 · 2026-11-24

{{Infobox Perk
|name = Genocidal
|update = New Skill - Invention
|release = 25 January 2016
|desc = Deal up to +5% extra damage to your current Slayer target proportional to progress through your current task.
|gizmo = Weapon, Armour
|max rank standard = 1
|max rank ancient = 1
|id = 501
}}
Genocidal is a perk that allows the player to deal up to 5% extra damage with their weapon, depending how far through their Slayer assignment they are. It can be created in weapon and armour gizmos. 

Contrary to the description, the perk actually caps at 4.9% rather than 5%. The bonus damage scales linearly in 0.1% increments, although only 1% increments are shown on the buff bar. This is unaffected by preferring or extending a task, or the Trophy-taker's perk. This results in an average damage improvement of 2.5% over the course of the task.

==Calculation==
The damage modifier that Genocidal provides, from 0% to 4.9% in 0.1% increments, can be calculated in the following way:

<math>
M = \frac{1}{10} \left\lfloor 5\left(1 - \frac{ A }{ A_{0} } \right) \cdot 10 \right\rfloor \%
</math>

where <math>M</math> is the damage multiplier, <math>A_{0}</math> is the original amount assigned by the Slayer Master, and <math>A</math> is the current amount remaining taking on integer values between <math>0 < A \leq A_{0}</math>. This will never give a boost of 5% since that would only occur when <math>A = 0</math> (when the task is over). Therefore, the highest possible boost is 4.9%.

Genocidal does not work on bleeds and burns.

==Sources==
{{PerkCreation|Genocidal}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Bandos|Bandos|Vintage|Vintage|Vintage|Vintage|Vintage|Vintage|Vintage
|gizmo = armour
|perks = Relentless[5],Genocidal
|ancient = y
|potion = extreme
|level = 120
|comment = 
}}
{{Perk suggestion
|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic
|gizmo = weapon
|perks = Genocidal,Precise[5-6]
|ancient = y
|potion = extreme
|level = 120
|comment = 
}}
{{Perk suggestion
|Powerful|Powerful|Powerful|Powerful|Powerful|Powerful|Powerful|Powerful|Powerful
|gizmo = armour,weapon
|perks = trophy-taker's[1-6],Genocidal
|ancient = y
|potion = extreme
}}
{{Perk suggestion
|Bandos|Direct|Direct|Direct|Powerful
|gizmo = armour,weapon
|perks = Genocidal,Biting[2]
|potion = extreme
}}
{{Perk suggestion
|Powerful|Healthy|Healthy|Evasive|Bandos
|gizmo = armour
|perks = Genocidal,Venomblood
|level = 86
|comment = 69.54% chance at level 86 or above.
}}
{{Perk suggestion
|Undead|Bandos|Living
|gizmo = armour,weapon
|perks = Genocidal,Undead slayer
|level = 86
|comment = Guaranteed at level 86 and above.
}}
{{Perk suggestion
|Bandos|Living|Living|Living|Powerful
|gizmo = weapon
|perks = Genocidal,Undead slayer
}}
{{Perk suggestion
|Powerful|Bandos|Living|Living|Living
|gizmo = armour
|perks = Genocidal,Undead slayer
}}
{{Perk suggestion
|Dragonfire|Dragonfire|Spiked|Powerful|Bandos
|gizmo = weapon
|perks = Dragon slayer,Genocidal
|level = 86
|comment = 93.86% chance above level 86.
}}
{{Perk suggestion
|Powerful|Spiked|Bandos|Dragonfire|Dragonfire
|gizmo = armour
|perks = Dragon slayer,Genocidal
|level = 86
|comment = 93.86% chance above level 86.
}}
{{Perk suggestion
|Bandos|Bandos|Dextrous|Dextrous|Dextrous
|gizmo = weapon
|perks = Genocidal,Demon slayer
}}
{{Perk suggestion
|Dextrous|Dextrous|Dextrous|Bandos|Powerful
|gizmo = armour
|perks = Genocidal,Demon slayer
}}
{{Perk suggestion
|Bandos|Bandos|Dextrous|Dextrous|Connector
|gizmo = weapon
|perks = Mobile,Genocidal
}}
{{Perk suggestion
|Powerful|Flexible|Flexible|Dextrous|Bandos
|gizmo = armour
|perks = Mobile,Genocidal
}}
{{Perk suggestions footer}}

==Update history==
{{UH|
* {{UL|type=patch|update=April Patch Week - This Week In RuneScape|date=29 April 2024}}
** The Genocidal perk bonus will now show the exact damage increase on the buff icon.

* {{UL|type=patch|update=September Game Jam - This Week In RuneScape|date=18 September 2023}}
** Reworked a number of damage buffs that previously only affected 'random damage' to affect all damage.
*** Genocidal (Rebalanced from 7% random damage to 5% total damage when fully stacked).

* {{UL|type=patch|update=Continued Necromancy Improvements - This Week In RuneScape|date=21 August 2023}}
** Genocidal no longer works while having a Slayer Wildcard in the Inventory and killing a monster that's not the current Slayer Task.

* {{UL|type=hidden|update=Patch Notes (4 December 2017)|date=4 December 2017}}
** A status effect for the Genocidal perk has been added, displayed when the player attacks their Slayer target with the perk active.

* {{UL|type=patch|update=Patch Notes (22 February 2016)|date=22 February 2016}}
** The Genocidal perk has been buffed to deal up to 7% extra damage, up from 5%.

* {{UL|type=update|update=New Skill - Invention|date=25 January 2016}}
** Added to game.
}}

{{Perks}}
