# Combat Stats

Bron: https://runescape.wiki/w/Combat_Stats (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37032361 · 2026-05-02

{{otheruses|the meaning of the bonuses|a tabulation of values|Armoury}}

Combat Stats (or simply stats or bonuses) are bonuses found in the Worn Equipment section of the interface which are determined by a player's equipment and skills. Combat bonuses are split into two categories: Offensive Stats and Defensive Stats.

All main- and off-hand weapon bonuses are found in the Offensive Stats section and all armour bonuses are found in the Defensive Stats section. All armour and weapons give a value for each bonus, with the strongest equipment giving the highest bonuses. 

==Offensive stats==
{{Main|Attack types}}
A player's offensive stats determine how the player will attack in combat.
* Damage - Determines the maximum damage dealt with each hit. A player's Strength, Ranged, Magic and Necromancy contribute to damage, as does some armour and jewellery.
<span id="Accuracy"></span>
* Accuracy - Determines the chance to land a successful hit. A player's Attack, Ranged, Magic, and Necromancy contribute to accuracy.
** Hybrid Nerf - Contributes negatively to a player's accuracy. It is a result of wearing armour of a combat class that does not match the wielded weapon.
* Type - Specifies the weapon's attack type. Available types are stabbing, slashing, and crushing for melee; arrows, bolts, and thrown for ranged; and air, water, earth, and fire for magic.
* Speed - Determines the rate, in seconds, at which one will attack a foe. See Attack rate.

Note: In general, a weapon's damage is a function of its equipment tier and its speed - slower weapons have higher damage. (Its accuracy is a function of its tier only.) If the damage is adjusted for speed, such as when calculating ability damage, weapons of the same tier have the same damage. This means, in general, a higher tier weapon is always more effective than a lower tier one, with higher damage output over time and higher accuracy. The difference between weapons of the same tier is minor, usually coming down to attack type, aesthetics, cost, practicality, or other bonuses (e.g. prayer bonus) and special attacks. This effect (weapons of the same tier having the same averaged damage over time) applies in all combat modes (Full Manual, Revolution, and Classic) - though not necessarily when comparing two different combat modes.

==Defensive stats==
A player's defensive stats determine their character's endurance.
* Armour rating - Determines the chance to block an enemy attack. A player's Defence level contributes to their armour rating.
* Life Bonus - The amount of life points that is added to a player's base life points. Life bonus is only found on certain high-level armour.
* Style Bonus - A modifier that affects how your armour rating is used against magic, melee, ranged, and necromancy attacks, according to the combat triangle. It is based on the combat class of worn armour.
* Prayer Bonus - Determines the rate at which prayer points are drained. The higher a player's prayer bonus is, the slower the drain. See Prayer#Prayer bonus.
* Damage reduction - Reduces damage received by the shown percentage. The reduction is determined by a player's Defence level and their worn armour. There are two different percentages, one against monsters and the other against players.

==Hit and block chance==
{{Main|Hit chance}}

==Formulae==
{{otheruses|def=no|a full set of tables for every value|Calculator:Combat stats}}
The bonuses on nearly all equipment in the game are derived via formula, and thus one can determine the bonuses of any item, whether it exists or not.

The tier variable is the level of the item. As an example, the rune dagger requires 50 Attack and is tier 50.

The bonuses for armour of many tiers can be found here.

===Stats===
====Accuracy====
Accuracy is the sum of weapon accuracy, Skill Bonus and Hybrid Nerf:
* The accuracy of a weapon can be seen by hovering over it or over the Accuracy value in the Combat Stats interface, with the value labelled as "Weapon".
* The Skill Bonus for Accuracy from Attack/Ranged/Magic: <math>\frac{L^3}{1250} + 4L + 40</math> where <math>L</math> is your level in the respective skill.
* Hybrid Nerf: <math>-(1.5A + 0.8B)</math> where:
** <math>A</math> is the sum of armour bonus of the worn armour belonging to the combat class weakest to the wielded weapon (for example, the armour bonus of melee armour when wielding a magic weapon).
** <math>B</math> is the sum of armour bonus of the worn armour belonging to all combat classes excluding the class weakest to the wielded weapon and the class of the weapon (for example, the armour bonus of ranged and necromancy armour when wielding a magic weapon).

====Armour====
* Armour bonus from Defence level: <math>\frac{D^3}{1250} + 4D + 40</math>

====Damage====
Damage stat for main-hand and off-hand is a sum of Weapon, Skill Bonus, and Strength Bonus stats.

Weapon stat is the damage stat of the weapon equipped in the corresponding slot.

Skill Bonus is calculated as follows, where <math>L</math> is your level in the respective skill (Strength, Ranged, or Magic):
* Damage bonus from skill (main-hand weapon, Fastest speed): <math>2.5L</math>
* Damage bonus from skill (main-hand weapon, Fast speed): <math>3.125L</math>
* Damage bonus from skill (main-hand weapon, Average speed): <math>3.75L</math>
* Damage bonus from skill (off-hand weapon, Fastest speed): <math>1.25L</math>
* Damage bonus from skill (off-hand weapon, Fast speed): <math>1.5625L</math>
* Damage bonus from skill (off-hand weapon, Average speed): <math>1.875L</math>
* Damage bonus from skill (two-hand weapon, Fastest speed): <math>3.75L</math>
* Damage bonus from skill (two-hand weapon, Fast speed): <math>4.6875L</math>
* Damage bonus from skill (two-hand weapon, Average speed): <math>5.625L</math>
* Damage bonus from skill (shieldbow, Average speed): <math>3.75L</math>

Strength Bonus is the sum of either Strength Bonus, Ranged Bonus, or Magic Bonus (depending on the combat style used) from equipped items or other sources such as Reaper Crew, scaled with handedness and speed as follows:

<math>D_{X,\mathrm{scaled}} = D H S</math>

Where
* <math>D_{X,\mathrm{scaled}}</math> is the Strength Bonus used to calculate the damage.
* <math>D</math> is the unscaled Strength Bonus, Ranged Bonus, or Magic Bonus from equipped items or other sources.
* <math>H</math> is the handedness multiplier, defined by:
{|
! Handedness
! <math>H</math>
|-
| Main-hand
| 1
|-
| Off-hand
| 0.5
|-
| Two-hand
| 1.5
|}

* <math>S</math> is the speed multiplier, defined by:
{|
! Speed
! <math>S</math>
|-
| Fastest
| 1
|-
| Fast
| 1.2
|-
| Average
| 1.5
|}

For the damage stat of abilities, see ability damage.

===Weapons===

====Accuracy====
* Accuracy: <math>\frac{t^3}{500} + 10t + 100</math>

<math>t</math> is the weapon's equipment tier; in most cases, this is the level required to wield it.

====Damage====
Melee and thrown weapons:

Where <math>t</math> is the weapon's tier:
* Damage (main-hand, Fastest speed): <math>\lfloor 9.6t \rfloor</math>
* Damage (main-hand, Fast speed): <math>\lfloor 12.25t \rfloor</math>
* Damage (main-hand, Average speed): <math>\lfloor 14.9t \rfloor</math>
* Damage (off-hand, Fastest speed): <math>\lfloor 4.8t \rfloor</math>
* Damage (off-hand, Fast speed): <math>\lfloor 6.125t \rfloor</math>
* Damage (off-hand, Average speed): <math>\lfloor 7.45t \rfloor</math>
* Damage (two-handed, Fastest speed): <math>\lfloor 14.4t \rfloor</math>
* Damage (two-handed, Fast speed): <math>\lfloor 18.375t \rfloor</math>
* Damage (two-handed, Average speed): <math>\lfloor 22.35t \rfloor</math>

Ranged weapons:

Where:

<math>t</math> is the weapon's tier

<math>t_\text{min}</math> is the lesser of the weapon and the ammunition's tier
* Damage (main-hand, Fastest speed): <math>\lfloor 9.6t_\text{min} \rfloor</math>
* Damage (off-hand, Fastest speed): <math>\lfloor 4.8t_\text{min} \rfloor</math>
* Damage (two-handed, Fastest speed): <math>\lfloor 14.4t + 9.6t_\text{min} \rfloor</math>
* Damage (shortbow, Fast speed): <math>\lfloor 8.775t + 9.6t_\text{min} \rfloor</math>
* Damage (shieldbow, Average speed): <math>\lfloor 5.3t + 9.6t_\text{min} \rfloor</math>
* Damage (two-handed, Average speed): <math>\lfloor 12.75t + 9.6t_\text{min} \rfloor</math>

Magic weapons:

<math>t</math> is the weapon's tier

<math>t_\text{min}</math> is the lesser of the spell's max tier or the player's magic level
* Damage (main-hand, Fastest speed): <math>\lfloor 9.6 \times \min(t, t_\text{min}) \rfloor</math>
* Damage (off-hand, Fastest speed): <math>\lfloor 4.8 \times \min(t, t_\text{min}) \rfloor</math>
* Damage (two-handed, Average speed): <math>\lfloor 22.35 \times \min(t, t_\text{min}) \rfloor</math>

===Armour===
(Medium helms, chainbodies, and square shields are calculated using their tier two levels below; to demonstrate, the dragon chainbody is calculated at tier 58.)

====Armour bonus====
These formulas are for Tank armour and PvP armour. If calculating Power armour, subtract 5 equipment tier; if calculating Hybrid armour, subtract 15 tiers.

* Base: <math>f(t) = \frac{t^3}{500} + 10t + 100</math>, rounded to the nearest integer.
<math>t</math> is the armour's equipment tier; in most cases, this is the level required to equip it.
* Head: <math>0.2 f(t)</math>
* Body: <math>0.23 f(t)</math>
* Legs: <math>0.22 f(t)</math>
* Shield: <math>0.2 f(t)</math>
* Gloves: <math>0.05 f(t)</math>
* Boots: <math>0.05 f(t)</math>
* Cape: <math>0.03 f(t)</math>
* Ring: <math>0.02 f(t)</math>
All rounded down to the first decimal.

====Life bonus====
Note that Life bonus is only found on shields at tiers 70 and above, or Tank armour at tiers 80 and above in the head, body, and leg slots.

Where <math>t</math> is the armour's tier:
* Head: <math>20 (t - 69)</math>
* Body: <math>40 (t - 69)</math>
* Legs: <math>30 (t - 69)</math>
* Shield: <math>35 (t - 69)</math>

====Damage bonus====
Only Power armour and PvP armour have a Strength, Ranged, or Magic bonus that is determined by equipment tier.

Where <math>t</math> is the armour's tier:
* Head: <math>0.25 t</math>
* Body: <math>0.375 t</math>
* Legs: <math>0.3125 t</math>
* Gloves: <math>0.15625 t</math>
* Boots: <math>0.15625 t</math>

Damage bonus is also found on many other items, notably jewellery.

===Totals===
;Accuracy
The displayed accuracy is the sum of the accuracy from stats and weapon accuracy. Accuracy is not scaled to speed or hand.

;Damage
The damage bonus displayed in the loadout interface is the sum of the damage from stats, weapon damage, and damage bonus.

Note: the damage bonuses calculated here use the unrounded values of the damage, which are not displayed in-game. This results in the damage usually appearing slightly higher than it should.

Hovering over the damage bonus in loadout gives a breakdown of what comes from where ("Weapon" is the damage from the weapon, "Skill Bonus" is the bonus from the corresponding combat level and "Strength Bonus" is bonuses from other equipment and ammunition). Note that for chargebows the weapon damage is split between "Weapon" and "Strength bonus" as it uses no ammunition. For magic weapons and spells it is unclear how the damage is split between "Weapon" and "Strength Bonus".

===Affinity and style bonus===
{{Main|Affinity}}
All armour has a related affinity, which determines how accurate attacks done against it in each style are. This is represented as style bonus in the equipment stats menu, as a positive number for stronger defence (that style has a lower hit chance), a negative number for weaker defence (that style has a higher hit chance), or zero (that style has a neither boosted nor reduced hit chance).

==Graphical updates==
{{GU|subject=interface
|{{GUL|date=|update=|img=Combat Stats interface old1.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old2.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old3.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old4.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old5.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old6.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old7.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old8.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old9.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Combat Stats interface old10.png|name=Combat Stats interface}}
|{{GUL|date=|update=|img=Hero (Loadout) interface.png|name=Combat Stats interface}}
}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (12 March 2013)|date=12 March 2013}}
** Recently added weapons have had their accuracy value fixed.

* {{UL|type=patch|update=Patch Notes (4 March 2013)|date=4 March 2013}}
** Players can no longer open the Equipment Stats tab when transformed as a goblin.
}}

==Trivia==
* There was a rest glitch found by resting and then opening up the Equipment Stats interface. This could cause you to stand up but your character still rested in the Equipment Stats interface. It was first noticed on 23 November 2010 and it was patched after the release of the Evolution of Combat.
* When the Evolution of Combat was first released, the armour rating of most equipment varied linearly with level requirement, equal to <math>S L</math> where L is the level requirement and S is the slot factor (S=20 for helm/shields, 23 for bodies, 22 for legs, 5 for gloves/boots and 3 for capes).

{{Combat articles}}
{{Interface}}
