# Average damage

Bron: https://runescape.wiki/w/Average_damage (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36971624 · 2026-03-18
Categorieën: Mechanics

This page contains information for calculating the average damage for both auto and (most) non-bleed abilities as well as the average damage for bleed abilities. There are two calculators in total as well as a description for each. The following are the major differences between non-bleeds and bleeds:
* Bleeds have a damage cap of 10,000 as they cannot land critical hits. Autos and non-bleeds can go above this damage cap for critical hits. 
* Many bleeds have an unusually high chance to land their minimum hit.
* Bleeds are unaffected by most damage modifying perks as well as many other damage modifiers.

Below are the two buttons that allow usage of both calculators.
<tabber>
Autos and non-bleed abilities=
{{HasCalculator|Calculator:Combat/Average damage}}
The average damage for most non-bleed abilities and auto-attacks can be calculated by:
* Finding the minimum and maximum hit (Precise and Eruptive perks included)
* The rank of Biting perk used (and if it is on level 20 gear)
* Whether or not Erethdor's grimoire has been activated
* Whether the attack comes after a critical boosting ability, such as Concentrated Blast, Fury, or Greater Fury

A quick way of finding the minimum and maximum hit of an ability is to use a Training dummy at the Dummy area in War's Retreat under any and all damage modifiers desired, including but not limited to:

* Use of scrimshaws such as the Scrimshaw of the elements, Scrimshaw of cruelty, or their respective superior versions
* Use of ultimates such as Berserk, Sunshine, and Death's Swiftness
* Special attacks that modify damage from weapons such as the Zaros godsword or Dragon battleaxe
* Damage boosting prayers and ancient curses
* Use of potions such as overloads, holy overload potions, supreme overload potions, or elder overload potions
* Use of the vulnerability spell
* Damage boosting abilities, such as Needle Strike

Once the minimum hit and maximum hit are known for a specific hit of an ability (this means, for example, the calculation will be different for the first hit of hurricane as compared to the second), the average damage can be calculated. This calculator assumes the hit chance is 100%. This result of this calculator is meant to be a good approximation due to how the variables are stored (has an effect on the natural critical hit chance as well as the range of the critical hits).

{{Reflist|group=exceptions}}

* The same calculator along with documentation can be found at the top of this section.
{{Calculator:Combat/Average damage}}

===Calculations===
::<math>
\begin{align}
\text{avgdmg} &= \text{p}^\text{forced}_\text{crit} \cdot \bigg[\max(0,\min(1-\text{z}_{1},1)) \times \text{crit}_{\text{cap}} \\
			& \qquad\qquad\quad + \min(\max(0,\text{z}_{1}),1) \times \frac{\min(\text{crit}_{\text{cap}},\text{crit}^{\text{forced}}_{\text{min}})+\min(\text{crit}_{\text{cap}},\text{hit}_{\text{max}})}{2}\bigg] \\
			& \quad + (1-\text{p}^\text{forced}_\text{crit}) \cdot \bigg\{\text{p}^\text{nat}_\text{crit}\cdot\bigg[\max(0,\min(1-\text{z}_{2},1)) \times \text{crit}_{\text{cap}} \\
			& \qquad\qquad\qquad\qquad\qquad\quad + \min(\max(0,\text{z}_{2}),1) \times \frac{\min(\text{crit}_{\text{cap}},\text{crit}^{\text{nat}}_{\text{min}})+\min(\text{crit}_{\text{cap}},\text{hit}_{\text{max}})}{2}\bigg] \\
			& \qquad\qquad\qquad\qquad + (1-\text{p}^\text{nat}_\text{crit})\cdot\bigg[\max(0,\min(1-\text{y},1)) \times \text{dmg}_{\text{cap}} \\
			& \qquad\qquad\qquad\qquad\qquad\qquad\qquad + \min(\max(0,\text{y}),1) \times \frac{\min(\text{dmg}_{\text{cap}},\text{hit}_{\text{min}})+\min(\text{dmg}_{\text{cap}},\text{crit}^{\text{nat}}_{\text{min}})}{2}\bigg]\bigg\}
\end{align}
</math>

;Notes
* The damage range is defined by <math>[\text{hit}_{\text{min}},\text{hit}_{\text{max}}]</math> with the condition that the <math>\text{hit}_{\text{min}} \leq \text{hit}_{\text{max}}</math>.
* The damage cap, <math>\text{dmg}_{\text{cap}}</math>, is the maximum damage possible in the non-critical range. This is 10000 damage.
* The critical cap, <math>\text{crit}_{\text{cap}}</math>, is the maximum damage a critical hit can be. This is 12000 damage unless Erethdor's grimoire is active, in which case it is 15000 damage.
* A forced critical hit are criticals hits that come from the Biting perk, Erethdor's grimoire, Concentrated Blast, Fury, etc.
** <math>\text{crit}^{\text{forced}}_{\text{min}}</math> is the minimum hit of the critical range from forced critical hits. 
** <math> \text{crit}^{\text{forced}}_{\text{min}} = \text{hit}_{\text{min}} + \lfloor .95\cdot\left(\text{hit}_{\text{max}}-\text{hit}_{\text{min}}\right) \rfloor </math>
* A natural critical hit are criticals that come from landing a critical hit that does not come from forced criticals.
** <math>\text{crit}^{\text{nat}}_{\text{min}}</math> is the minimum hit of the critical range from natural critical hits.
* The purpose of <math>\text{z}_{1}</math> is to calculate how much of the forced critical hit range is above the critical cap.
** <math> \text{z}_{1} = \frac{\text{crit}_{\text{cap}}-\text{crit}^{\text{forced}}_{\text{min}}}{\text{crit}^{\text{forced}}_{\text{max}}-\text{crit}^{\text{forced}}_{\text{min}}} </math>
* The purpose of <math>\text{z}_{2}</math> is to calculate how much of the natural critical hit range is above the critical cap.
** <math> \text{z}_{2} = \frac{\text{crit}_{\text{cap}}-\text{crit}^{\text{nat}}_{\text{min}}}{\text{hit}_{\text{max}}-\text{crit}^{\text{nat}}_{\text{min}}} </math>
* The purpose of <math>\text{y}</math> is to calculate how much of the non-critical hit range is above the damage cap.
** <math> \text{y} = \frac{\text{dmg}_{\text{cap}}-\text{hit}_{\text{min}}}{\text{crit}^{\text{nat}}_{\text{min}}-\text{hit}_{\text{min}}} </math>
* The probability of landing a forced critical hit, <math>\text{p}^\text{forced}_\text{crit}</math>, is taken to be the sum of the probabilities from each source. Note: The sum of the probabilities is an assumption. If it is confirmed that the probabilities combine in some other way, this will be changed.
** <math> \text{p}^\text{forced}_\text{crit} = \min\left(\text{p}_\text{biting} + \text{p}_\text{grimoire} + \cdots,1\right) </math>
|-|
Bleed abilities=
{{HasCalculator|Calculator:Combat/Average damage (bleeds)}}
The average damage for bleedabilities can be calculated by:

* Finding the minimum and maximum hit (Lunging perk included)

A quick way of finding the minimum and maximum hit of an ability is to use a Training dummy at the Dummy area in War's Retreat under any and all damage modifiers desired, including but not limited to:

* Use of scrimshaws such as Scrimshaw of the elements, Scrimshaw of cruelty, or their respective superior versions
* Special attacks that modify damage from weapons such as the Dragon battleaxe (stat boost)
* use of potions such as overloads, holy overload potions, supreme overload potions, or elder overload potions
* Use of the vulnerability spell

Once the minimum hit and maximum hit are known, the average damage can be calculated. This calculator only needs the minimum and maximum damage for the first hit of any bleed . This calculator assumes the hit chance is 100%.

{{Reflist|group=m}}

* The same calculator along with documentation can be found at the top of this section.
{{Calculator:Combat/Average damage (bleeds)}}
</tabber>
