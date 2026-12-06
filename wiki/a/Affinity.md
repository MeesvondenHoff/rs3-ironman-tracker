# Affinity

Bron: https://runescape.wiki/w/Affinity (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37318976 · 2026-12-02
Categorieën: Mechanics

Affinity, also known as base hit chance, is a multiplier in the hit chance calculations that contributes significantly to the accuracy of an attack. It is a number which normally ranges between 0 and 100 and is effectively a percentage modifier to attack accuracy; higher affinity means higher accuracy.

Monsters and players have affinity values for each combat style. Monster affinities are fixed, but player affinities are determined by worn equipment, represented in the worn equipment interface by style bonus. Monster affinities also affect the hit chance of summoned familiars.

Affinity does not always matter: if the player has a very high attack accuracy and the monster has a low defence bonus, the player may always have a 100% hit chance regardless of style used.

==Monster affinity==
The affinities of a monster are relatively simple. By default, they have the following affinities:
* 90, against their explicit weakness
* 70, against their explicit weakness's style
* 60, against the style they are neutral to
* 50, against the style they are strong against
For example, a monster weak to fire spells would have an affinity of 90 for fire spells; 70 for other magic spells; 60 for melee; and 50 for ranged.

When a monster's weakness is a general style, this generally means that their affinity for the style is 70, and the highest affinity (90) is unused. Certain monsters have their affinities hard-coded; for example, many bosses have an affinity for every style set to 40.

Some monsters have deceptive weaknesses: even if the tool tip states that they have no weakness, it does not always mean that their affinities are equal. Refer to the monster's page for their affinity values.

==Player affinity and style bonus==
All armour has a related affinity, which determines how accurate attacks done against it in each style are. This is represented as style bonus in the equipment stats menu, as a positive number for stronger defence (that style has a lower hit chance), a negative number for weaker defence (that style has a higher hit chance), or zero (that style has a neither boosted nor reduced hit chance).

Armour has affinity 70 to the style it is weak to, 60 to the same style, and 50 to the style it is strong to; hybrid armour has 60 affinity to all styles. In summary:

{| class="wikitable" style="text-align:right;"
! rowspan="2" | Armour class
! colspan="4" | Affinities
|-
! {{sc|Attack}}
! {{sc|Ranged}}
! {{sc|Magic}}
! {{sc|Necromancy}}
|-
| Melee
| class="sg-yellow" | 60
| class="sg-red" | 50
| class="sg-green" | 70
| class="sg-yellow" | 60
|-
| Ranged
| class="sg-green" | 70
| class="sg-yellow" | 60
| class="sg-red" | 50
| class="sg-yellow" | 60
|-
| Magic
| class="sg-red" | 50
| class="sg-green" | 70
| class="sg-yellow" | 60
| class="sg-yellow" | 60
|-
| Hybrid/Necromancy
| class="sg-yellow" | 60
| class="sg-yellow" | 60
| class="sg-yellow" | 60
| class="sg-yellow" | 60
|}

A style bonus of 0 is the same as an affinity of 55, but other style bonuses vary with your total armour, as discussed below.

====Variables====
In all formulae below:
* <math>A</math> is your armour value and <math>Aff</math> is your affinity value of:
** <math>A_{Melee}</math> or <math>Aff_{Melee}</math> - melee
** <math>A_{Ranged}</math> or <math>Aff_{Ranged}</math> - ranged
** <math>A_{Magic}</math> or <math>Aff_{Magic}</math> - magic
** <math>A_{Necro}</math> or <math>Aff_{Necro}</math> - necromancy
** <math>A_{Hybrid}</math> - hybrid
** <math>A_{Worn} = A_{Melee} + A_{Ranged} + A_{Magic} + A_{Necro} + A_{Hybrid}</math> - total armour of equipped items
** <math>A_{Total} = A_{Worn} + A_{Def}</math> - total armour including natural armour from Defence level
*** <math>A_{Def} = 0.0008 L^3 + 4L + 40</math>, where L is Defence level including boosts - natural armour from Defence level (visible when hovering the 'total armour' bonus in worn equipment; see also hit chance)
* <math>\Delta Aff_a</math> is a difference in affinities, where <math>a</math> is one of the above subscripts.
* <math>S_a</math> is your style bonus, where <math>a</math> is one of the above subscripts.
* The <math>\text{trunc}( X )</math> function is the truncation function, which removes all digits following the decimal point. For example, <math>\text{trunc}( 8.2 ) = 8</math>, <math>\text{trunc}( -3.8 ) = -3</math>

====Calculating affinity and style bonus from armour====
Your affinity to each style is a weighted average (necromancy is given here, but always results in 60 affinity):

:<math>\begin{align}
Aff_{Melee} & = \frac{50 A_{Magic} + 70 A_{Ranged} + 60 A_{Melee} + 60 A_{Necro} + 60 A_{Hybrid}}{A_{Worn}} \\
\\
Aff_{Ranged} & = \frac{50 A_{Melee} + 70 A_{Magic} + 60 A_{Ranged} + 60 A_{Necro} + 60 A_{Hybrid}}{A_{Worn}} \\
\\
Aff_{Magic} & = \frac{50 A_{Ranged} + 70 A_{Melee} + 60 A_{Magic} + 60 A_{Necro} + 60 A_{Hybrid}}{A_{Worn}} \\
\\
Aff_{Necro} & = \frac{60 A_{Ranged} + 60 A_{Melee} + 60 A_{Magic} + 60 A_{Necro} + 60 A_{Hybrid}}{A_{Worn}} \\
& = 60
\end{align}</math>

This can then be used in hit chance calculation.

From here, to calculate the displayed style bonus, we calculate the difference from 55 affinity.

:<math>\begin{align}
\Delta Aff_{Melee} & = 55 - \text{trunc}( Aff_{Melee} ) \\
\\
\Delta Aff_{Ranged} & = 55 - \text{trunc}( Aff_{Ranged} ) \\
\\
\Delta Aff_{Magic} & = 55 - \text{trunc}( Aff_{Magic} ) \\
\\
\Delta Aff_{Necro} & = 55 - \text{trunc}( Aff_{Necro} ) \\
& =  -5 \\
\end{align}</math>

These values are used as a percentage of your total armour to find your style bonus:

:<math>\begin{align}
S_{Melee} & = \frac{\Delta Aff_{Melee} \times A_{Total}}{100} \\
\\
S_{Ranged} & = \frac{\Delta Aff_{Ranged} \times A_{Total}}{100} \\
\\
S_{Magic} & = \frac{\Delta Aff_{Magic} \times A_{Total}}{100} \\
\\
S_{Necro} & = \frac{\Delta Aff_{Necro} \times A_{Total}}{100} \\
\end{align}</math>

====Calculating affinity from style bonus====
Working in the opposite direction to the above is fairly simple:
:<math>\begin{align}
\widehat{Aff_{Melee}} & = 55 - \frac{100 S_{Melee}}{A_{Total}} \\
\\
\widehat{Aff_{Ranged}} & = 55 - \frac{100 S_{Ranged}}{A_{Total}} \\
\\
\widehat{Aff_{Magic}} & = 55 - \frac{100 S_{Magic}}{A_{Total}} \\
\\
\widehat{Aff_{Necro}} & = 55 - \frac{100 S_{Necro}}{A_{Total}} \\
\end{align}</math>

Where <math>\widehat{Aff}</math> is the truncated affinity (we cannot work back to the true affinity).

;Rule of thumb
The easiest comparison is to compare your melee/magic/ranged style bonuses with your necromancy style bonus. Your necromancy style bonus is always reflective of 60 affinity, so a more negative number is a higher affinity, and a less negative (or positive) number is lower affinity.

If you prefer to consider 55 affinity as neutral, you should compare to 5% increments of your total armour. 0 style bonus is be 55 affinity, +5% of your armour is 50 affinity, -5% is 60 affinity, -10% is 65 affinity, and -15% is 70 affinity.

===Notes===

==Affinity modifiers==
The following items and abilities increase the target's affinity, thereby making it easier to hit them. Only one of each can be active at once (but using it again will refresh the timer) and they stack additively with each other (i.e. using Claws of Guthix twice won't apply a +4 debuff, but Claws of Guthix plus Sunder0.5 would be +6 affinity) up to a maximum of +10. 

{| class="wikitable align-right-2 align-right-4"
! Effect
! Debuff<br>amount
! Duration
! Adrenaline<br>cost
|-
! colspan="4" | Special attacks
|-
| Claws of Guthix (Guthix staff)
| +2
| 1 minute
| 25%
|-
| Obliterate (Statius's warhammer)
| +5
| 1 minute
| 35%
|-
| Clobber (Dragon and Crystal hatchet)
| +3
| 1 minute
| 30%
|-
| Sunder (Barrelchest anchor)
| +4
| 1 minute
| 50%
|-
| Backstab (Bone dagger)
| +2
| 1 minute
| 75%
|-
! colspan="4" | Passive effects
|-
| (Illuminated) Bandos's Book of War
| +3
| 12 seconds
| {{N/A}}
|}

{{Combat articles}}
