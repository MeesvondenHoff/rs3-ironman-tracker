# Ripper Demon (familiar)

Bron: https://runescape.wiki/w/Ripper_Demon_(familiar) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36968541 · 2026-03-16

{{Otheruses|def=no|the Slayer monster|Ripper Demon}}
{{HasCalculator|Calculator:Combat/Ripper demon passive}}
{{Infobox Monster
|version1=Interact
|version2=Attack
|name=Ripper Demon
|image = Ripper demon.png
|release = 30 March 2020
|update = Game Update: The New Skill Archaeology is here!
|members= Yes
|options1= Interact
|options2 = Interact, Attack
|race= Demon
|examine=Skilled demonic slasher.
|level=124
|lifepoints=11000
|experience=
|aggressive= No
|poisonous= No
|max_melee=1341.0
|max_ranged=0.0
|max_magic=0.0
|max_necromancy=0.0
|max_spec=4291
|style=melee
|primarystyle=melee
|speed=6
|attack= 99
|ranged= 1
|magic= 1
|necromancy= 0
|acc_melee=3031
|acc_ranged=0
|acc_magic=0
|acc_necromancy=0
|abilities=
|armour=1924
|defence= 80
|weakness=Earth
|susceptibility=
|aff_weakness=90
|aff_melee=60
|aff_ranged=50
|aff_magic=70
|immune_to_poison=No
|immune_to_deflect=
|immune_to_stun=
|immune_to_drain=
|restriction=familiar
|id1=26879
|id2=26880
}}

A ripper demon is a level 131 combat familiar summoned by a binding contract (ripper demon). It requires level 96 Summoning to summon.

It uses melee attacks, with an occasional chance to hit 2 or 3 times per attack like their monster variants. They have a passive effect that increases the damage of the player's attacks by 0-5%, scaling with the percentage of their target's remaining life points.

The familiar can cast the special move by consuming a Ripper Demon scroll (Death From Above), which jumps up in the air and then strikes with their next attack (200%-320% of their max hit).

The ripper demon is one of the strongest familiars in the game, stronger than the Steel titan (even if the titan is using scrolls, but the demon isn't). Players that use magic attacks with high-tier weapons such as the Fractured Staff of Armadyl may be better off with a Kal'gerion demon. However, it is limited to only one form of combat, although this should not be an issue in most cases.

In order to understand its dialogue, the player's Summoning level must be boosted to 106.

==Familiar info==
{{Infobox Summoning familiar
|name = Ripper Demon
|level = 96
|summon_point = 100
|duration = 64
|basic = Summons a level 131 combat familiar.<br>Allows you to deal more damage to your target the fewer life points they have.
|special = Jumps up in the air and then strikes with their next attack (200%-320% of their max hit).
|special_name = Death From Above
|special_point = 20
|autofire = Familiar attacks
|combat_mode = Aggressive
|summon_xp = 4.9
|cast_xp = 42.2
|type = Ancient
|speciality = Combat
|skill = Constitution
|pouch = Binding contract (ripper demon)
|scroll = Ripper Demon scroll (Death From Above)
|id = 2796
}}

==Passive effect==
The ripper demon familiar has a passive effect that increases the damage output of the player based on the percentage of their target's remaining life points. This does not apply to abilities dealing damage over time.

The effect is a multiplier, and it scales with the target's remaining life points from 0% to 5% in the following way:

<math>
M = 1 + 0.05\left(\frac{ \text{LP}_{\text{max}} - \text{LP}_{\text{current}} }{ \text{LP}_{\text{max}} } \right)
</math>

where <math>M</math> is the damage multiplier, <math>\text{LP}_{\text{max}}</math> is the target's maximum life points, and <math>\text{LP}_{\text{current}}</math> is the target's current life points.<br/>
The current life points can be written as a fraction of the maximum life points, <math>\text{LP}_{\text{current}} = f\cdot \text{LP}_{\text{max}}</math> (where <math>0 \leq f \leq 1</math>)

and the relation can also be rewritten:

<math>
\begin{align}
M &= 1 + 0.05\left( 1 - \text{LP}_{\text{current}}/\text{LP}_{\text{max}} \right)\\
&= 1 + 0.05 \left( 1 - f \right)
\end{align}
</math>

===Calculator===
{{Calculator:Combat/Ripper demon passive}}

==Dialogue==
{{Hasdialogue|Familiar}}

==Update history==
{{UH|
* {{UL|type=update|update=Patch Notes: Part 2 - Combat Style Modernisation|date=2 March 2026}}
** Default base hit chances increased:
*** Magic ('weak'): 65 → 70
*** Melee ('same'): 55 → 60
*** Ranged ('strong'): 45 → 50

* {{UL|type=patch|update=January Patch Week - This Week In RuneScape|date=20 January 2025}}
** If a Summoning familiar from a binding contract is overridden by a recolourable pet, its colours will now be correct.

* {{UL|type=patch|update=Patch Notes (27 April 2020)|date=27 April 2020}}
** Multiple changes have been made to the ripper demon ancient familiar:
*** Special attack has been reduced to 1 hit.
*** Damage from special attack has changed to 200%-320% of the base attack.
*** Attack speed has been reduced slightly.
*** The passive effect on the player has been halved.
*** Max hit increased from 864 to 1341.

* {{UL|type=hidden|update=Patch Notes (6 April 2020)|date=6 April 2020}}
** Players can now renew an ancient familiar's timer by sacrificing a binding contract, just as they would with a pouch for a normal summoning familiar.

* {{UL|type=update|update=Game Update: The New Skill Archaeology is here!|date=30 March 2020}}
** Ancient Summoning was released with Archaeology.
}}

==Trivia==
* When dismissed, the demon uses its last-ditch struggle attack as its animation.

{{Summoning familiars}}
{{Demons}}
