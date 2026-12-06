# Precise

Bron: https://runescape.wiki/w/Precise (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37188208 · 2026-09-27

{{Otheruses|the invention perk|the invention material|Precise components}}
{{Infobox Perk
|name = Precise
|update = New Skill - Invention
|release = 25 January 2016
|desc = Increases your minimum damage by 1.5% per rank of your maximum damage.
|gizmo = Weapon
|max rank standard = 5
|max rank ancient = 6
|id = 525
}}
Precise is a perk made with Invention that increases the minimum hit of most abilities by a percentage of their maximum hits. It can be created in regular and ancient weapon gizmos.

Damage-over-time abilities (except Bloat) and conjured spirits are not affected by Precise. 

==Calculations==
;Average hit formula
* Without Precise:
::<math>\frac{M + m}{2} = a</math>
* With Precise:
::<math>\frac{M + (m + (r \cdot 1.5\% \cdot M))}{2} = A</math>
* Average hit increase formula: 
::<math>\frac{A - a}{a} = a_{increase}</math>

;Notes
* <math>m</math> = Minimum ability damage
* <math>M</math> = Maximum ability damage
* <math>r</math> = rank of the precise perk
* <math>a_{increase}</math> = Average hit increase

;Examples
* Average hit increase for Melee basic attack (damage range 110–130%) with Precise 6:
::<math>a = \frac{130\% + 110\%}{2} = 120\%</math>
::<math>A = \frac{130\% + (110\% + (6 \cdot 1.5\% \cdot 130\%))}{2} = 125.85\%</math>
::<math>a_{increase} = \frac{125.85\% - 120\%}{120\%} = 4.875\%</math>

==Optimal ancient gizmo combinations==
An ideal ancient weapon gizmo for main-hand (or off-hand) and two-handed weapons contains one of the following perk combinations:
* Precise 6 and Eruptive 2 (P6E2) {{Perk calclink|Precise|Precise|Precise|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Timeworn|gizmo=weapon|potion=extreme|perks=Precise[6],Eruptive[2]|text=Probability: 2.1%}}
* Precise 6 and Eruptive 1 (P6E1) {{Perk calclink|Precise|Precise|Precise|Precise|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|gizmo=weapon|potion=extreme|perks=Precise[6],Eruptive[1]|text=Probability: 45.81%}}
* Precise 6 and Aftershock 1 (P6AS1) {{Perk calclink|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Ilujankan|Ilujankan|gizmo=weapon|potion=extreme|perks=Precise[6],Aftershock[1]|text=Probability: 59.53%}}
* Precise 6 and Ruthless 1 (P6R1) {{Perk calclink|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Timeworn|Timeworn|gizmo=weapon|potion=extreme|perks=Precise[6],Ruthless[1]|text=Probability: 56.39%}}
* Precise 6 and Ultimatums 4 (P6U4) {{Perk calclink|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic|gizmo=weapon|potion=extreme|perks=Precise[6],Ultimatums[4]|text=Probability: 1.06%}}

These combinations give approximately 1% more damage than a common Precise 6 and Genocidal (P6Geno) gizmo {{Perk calclink|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic|gizmo=weapon|potion=extreme|perks=Precise[6],Genocidal|text=Probability: 18.95%}}. 
* P6E1 is slightly better than P6R1. 
* P6AS1 is ideal for maintaining aftershock stacks.
* P6R1 is ideal for large amounts of weak monsters.

Since these gizmos are very rare (and thus expensive), it is recommended to attain level 120 Invention and to drink an extreme invention potion (or super invention for players with lower Herblore) before attempting them. As the damage increase is small, it may be more cost effective to improve gear in other areas before pursuing these combination gizmos.

==Regular gizmo combinations==
An ideal weapon gizmo for main-hand (or off-hand) and two-handed weapons contains one of the following perk combinations:
* Precise 4 and Eruptive 2 (P4E2) {{Perk calclink|Precise|Precise|Precise|Precise|Precise|gizmo=weapon|potion=extreme|perks=Precise[4],Eruptive[2]|text=Probability: 0.16%}}
* Precise 5 and Eruptive 1 (P5E1) {{Perk calclink|Precise|Precise|Armadyl|Armadyl|Armadyl|gizmo=weapon|potion=extreme|perks=Precise[5],Eruptive[1]|text=Probability: 1.5%}}

These combinations give approximately 1% more damage than a common Precise 5 or Precise 3 and Eruptive 2 gizmos.
* P5E1 is ideal for Ranged and melee.

Since these gizmos are very rare (and thus expensive), it is recommended to attain level 120 Invention and to drink an extreme invention potion (or super invention for players with lower Herblore) before attempting them. As the damage increase is small, it may be more cost effective to improve gear in other areas before pursuing these combination gizmos.

==Analysis==
Typically, abilities have ability damage ranges from 90% to 110% of their average damage, this can be represented as a ratio of 9:11, with some abilities rounding to the nearest multiple of 5%. As an example, Dragon Breath's ability damage range is 110–130%, while Greater Sonic Wave's damage range is 115-135%. The latter uses approximately the same ratio, but rounds to a multiple of 5%. However, Defence abilities (Bash and Debilitate are the only ones that deal damage) have a 1:5 ratio and deal 20%-100% damage.

As such, Precise increases the ability damage of abilities with a 9:11 ratio as follows:
{| class="wikitable" style="text-align:right;"
! Rank
! Increase
! Avg hit
! Avg hit increase
|-
| {{na}} || 0.0%  || 100% || 0%
|-
| 1 || 1.5% || 100.825% || 0.825%
|-
| 2 || 3.0%  || 101.65% || 1.65%
|-
| 3 || 4.5%  || 102.475% || 2.475%
|-
| 4 || 6.0%  || 103.3% || 3.3%
|-
| 5 || 7.5%  || 104.125% || 4.125%
|-
| 6 || 9.0%  || 104.95%  || 4.95%
|}

{{Calculator:Combat/Precise}}

==Sources==
{{PerkCreation|Precise}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic
|gizmo = weapon
|perks = Precise[6],Ultimatums[4]
|potion = extreme
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Ilujankan|Ilujankan
|gizmo = weapon
|perks = precise[6],aftershock[1]
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Shadow|Shadow
|gizmo = weapon
|perks = Precise[6],Caroming[1]
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Avernic|Avernic
|gizmo = weapon
|perks = Precise[6],Lunging[1]
|ancient = y
|potion = extreme
|comment =
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Timeworn|Timeworn
|gizmo = weapon
|potion = extreme
|perks = Precise[6],Ruthless[1]
|comment = 
}}
{{Perk suggestion
|Armadyl|Armadyl|Ilujankan|Ilujankan|Ilujankan|Ilujankan|Ilujankan|Ilujankan|Historic
|gizmo = weapon
|perks = Precise[2],Aftershock[4]
|comment = 
}}
{{Perk suggestion
|Precise|Precise|Precise|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Timeworn
|gizmo = weapon
|perks = Precise[6],Eruptive[2]
|potion = extreme
}}
{{Perk suggestion
|Precise|Precise|Precise|Precise|Precise|Precise|Historic|Historic|Historic
|gizmo = weapon
|perks = Precise[4-5],Eruptive[2]
|potion = extreme
}}
{{Perk suggestion
|Precise|Precise|Precise|Precise|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl
|gizmo = weapon
|perks = Precise[6],Eruptive[1]
|potion = extreme
|level = 120
|comment = The highest chance for this perk is 45.68% with {{plinkp|Extreme invention}} and level 120.
}}
{{Perk suggestion
|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic|Historic
|gizmo = weapon
|Perks = Precise[6],Genocidal
|potion = extreme
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Dragonfire|Dragonfire
|gizmo = weapon
|perks = Precise[6],Dragon Slayer
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Dextrous|Dextrous
|gizmo = weapon
|perks = Precise[6],Demon Slayer
|comment = 
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Living|Undead
|gizmo = weapon
|perks = Precise[6],Undead Slayer
|comment = 
}}
{{Perk suggestion
|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Armadyl|Dextrous|Subtle
|gizmo = weapon
|Perks = Precise[6],Mobile
|potion = extreme
}}
{{Perk suggestion
|Precise|Precise|Precise|Armadyl|Armadyl
|gizmo = weapon
|potion = extreme
|perks = Precise[4],Eruptive[1]
}}
{{Perk suggestion
|Precise|Precise|Precise|Precise|Precise
|gizmo = weapon
|potion = extreme
|perks = Precise[3],Eruptive[2]
}}
{{Perk suggestions footer}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (29 February 2016)|date=29 February 2016}}
** Abilities no longer suffer the 10k damage cap when using the 'Precise' perk.

* {{UL|type=patch|update=Patch Notes (22 February 2016)|date=22 February 2016}}
** The Precise perk now has an increased minimum damage of 1.5% per rank of your maximum damage, up from 1%.

* {{UL|type=update|update=New Skill - Invention|date=25 January 2016}}
** Added to game.
}}

{{Perks}}
