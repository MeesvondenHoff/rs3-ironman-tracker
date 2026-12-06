# Absorbative

Bron: https://runescape.wiki/w/Absorbative (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37185326 · 2026-09-23

{{HasCalculator|Calculator:Combat/Combined Lucky and Absorbative}}
{{Infobox Perk
|name = Absorbative
|update = New Skill - Invention
|release = 25 January 2016
|desc = 20% chance to reduce an attack by 5% per rank.<br>This perk has an increased chance to activate on level 20 items.
|gizmo = Armour
|max rank standard = 3
|max rank ancient = 4
|id = 530
}}
Absorbative is an Invention perk that gives a 20% (22% on a level 20 item) chance of reducing damage by 5% per rank. It can be created in armour gizmos.

Absorbative effectively provides a 1% damage reduction per rank. However, Absorbative does not reduce hard typeless damage (typeless damage that is unaffected by defensive abilities). Additionally, Absorbative does not work in PvP combat.

It can synergise very well with cryptbloom armour and the Animate Dead spell when in encounters where multiple different sources of incoming damage are present, increasing the player's survivability significantly.

There is no visual indication when this perk triggers.

{| class="wikitable" style="text-align:center;"
! Rank
! Reduction per hit
! Average damage reduction
! Level 20 gear
|-
| 1 || 5% || 1% || 1.1%
|-
| 2 || 10% || 2% || 2.2%
|-
| 3 || 15% || 3% || 3.3%
|-
| 4 || 20% || 4% || 4.4%
|}

{| class="wikitable mw-collapsible mw-collapsed"
|-
!Calculations
|-
|
;Notes
* A calculator for this is at the top of this page.
* Assumption : 
** The enemy is dealing damage with anything that is not hard typeless. 
* <math>R</math> is the rank of the Absorbative perk.
* <math>p</math> is the proc chance of Absorbative to activate (.2 normally, .22 if the Absorbative perk is on level 20 gear).
* <math>\textstyle\sum_{n=0}^{\infty}\left(1-p\right)^{n}p = 1</math> when <math>0 \leq p < 1</math> or <math> \left|1 - p\right| < 1</math>. This represents summing over all possibilities where integer <math>n \in [0,\infty)</math> represents the amount of hits prior to the proc of Absorbative. The probability of Absorbative proccing on hit <math>{n+1}</math> is therefore <math>\left(1-p\right)^{n}p</math>.
* <math>d^{(j)}_{n,i}</math> is the <math>i^{th}</math> random value uniformly sampled between the enemy's minimum  hit and maximum hit. The <math>j</math> describes different sets of hits.  The sets are regenerated for every new value of <math>n</math>.
** <math>d^{(0)}_{n,i}</math> has <math>n</math> elements with integer <math>i \in [1,n]</math>. This is the damage taken before the perk procs.
*** Clarification : This does mean that for <math>n=0</math> that there are no elements in this set.
** <math>d^{(1)}_{n}</math> is the damage taken from a single hit when Absorbative procs.
** The set of values in <math>d^{(j)}_{n}</math> for integer <math>j \in [0,1]</math> is the same in both the numerator and denominator of the ratios for any given <math>n</math>.

;Damage reduction
* The average ratio of damage taken, <math>r_{avg}</math>, from Absorbative to that of without Absorbative is
::<math>r_{avg} = \frac{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\left[\left(\sum\limits_{i=1}^{n}d^{(0)}_{n,i}\right) + \lfloor{\left(1 - .05 \times R \right)\times d^{(1)}_{n}}\rfloor\right]}{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\left[\left(\sum\limits_{i=1}^{n}d^{(0)}_{n,i}\right) + d^{(1)}_{n}  \right]}</math>
* The average damage reduction is then, after some rearranging,
::<math>1-r_{avg} = \frac{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\left[d^{(1)}_{n} - \lfloor{\left(1 - .05 \times R \right)\times d^{(1)}_{n}}\rfloor\right]}{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\left[\left(\sum\limits_{i=1}^{n}d^{(0)}_{n,i}\right) + d^{(1)}_{n} \right]}</math>

;Simplifications
* This can be simplified if the assumption is that every value <math>d_{n,i}^{(0)}</math> <math>\forall</math> integer <math>i \in [1,n]</math>, <math> d_{n}^{(1)}</math> <math>\forall</math> integer <math>n \in [0,\infty)</math> is taken to be the same <math>\left(d_{n,i}^{(0)} = d_{n}^{(1)} \rightarrow d\right)</math>.  In this scenario, there is no random element and the above <math>r_{avg}</math> is then only dependent on the proc chance. This simplification is increasingly accurate in the limit of large <math>d</math>. A table is provided at the top of the page.

Using these simplifications, the damage reduction reduces to 
::<math> 1 - r_{avg} = .05\cdot pR</math>
|}

==Sources==
{{PerkCreation|Absorbative}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal|Subtle
|gizmo = armour
|perks = Absorbative[4],Crystal Shield[1]
|level = 120
|potion = extreme
|comment = 2.685% chance to get this gizmo.
}}
{{Perk suggestion
|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal|Dextrous|Subtle
|gizmo = armour
|perks = Absorbative[3],Mobile
|level = 120
|potion = extreme
}}
{{Perk suggestion
|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal|Fungal
|gizmo = armour
|perks = Absorbative[4]
}}
{{Perk suggestion
|Fungal|Fungal|Fungal|Fungal|Fungal
|gizmo = armour
|perks = Absorbative[2-3]
}}
{{Perk suggestion
|Fungal|Fungal|Fungal|Healthy|Evasive
|gizmo = armour
|potion = extreme
|perks = Absorbative[2],Venomblood
}}
{{Perk suggestion
|Fungal|Fungal|Fungal|Dextrous|Dextrous
|gizmo = armour
|potion = extreme
|perks = Absorbative[2],Mobile
}}
{{Perk suggestions footer}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (22 February 2016)|date=22 February 2016}}
** The Absorbative perk no longer uses the 30 seconds of charge.

* {{UL|type=update|update=New Skill - Invention|date=25 January 2016}}
** Added to game.
}}

{{Perks}}
