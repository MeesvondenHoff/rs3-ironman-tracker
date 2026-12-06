# Lucky

Bron: https://runescape.wiki/w/Lucky (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37185918 · 2026-09-24

{{Otheruses|def=no|the equipment|Lucky equipment}} {{otheruses|def=no|Player-owned farm animal trait|Player-owned farm#Traits{{!}}Player-owned farm § Traits}}
{{HasCalculator|Calculator:Combat/Combined Lucky and Absorbative}}
{{Infobox Perk
|name = Lucky
|update = New Skill - Invention
|release = 25 January 2016
|desc = 0.5% chance per rank when hit that the damage dealt will be reduced to 1. Does not stack with the equivalent Warpriest effect.<br />This perk has an increased chance to activate on level 20 items.
|gizmo = Armour
|max rank standard = 5
|max rank ancient = 6
|id = 527
}}
Lucky is an Invention perk which has a 0.5% chance per rank when hit that the damage received will be reduced to 1. It can be created in regular and ancient armour gizmos.

This perk does not stack with Saradomin or Zamorak warpriest armour. Lucky works on all damage types, including soft typeless (excluding hard typeless) damage taken in combat. This means that it works on reflected damage and Helwyr's bleeds, but does not activate for Araxxor's cleave.{{Fact}} Lucky perk does not work in player killing situations.

When the perk triggers, it prompts the following message: {{RSFont|Your Lucky perk reduces the damage of this attack by [number].|colour=#00FF00}} 

Average damage reduction for the different ranks of the Lucky perk is listed as follows. All numbers in parentheses refer to gear with item level 20.
{| class="wikitable" style="text-align:center;"
! Rank
! Activation chance = Average damage reduction
|-
| 1 || 0.5% (0.55%)
|-
| 2 || 1.0% (1.10%)
|-
| 3 || 1.5% (1.65%)
|-
| 4 || 2.0% (2.20%)
|-
| 5 || 2.5% (2.75%)
|-
| 6 || 3.0% (3.30%)
|}

{| class="wikitable mw-collapsible mw-collapsed"
|-
!Calculations
|-
|
;Notes
* A calculator for this is linked at the top of this page.
* Assumption : 
** All hits that are taken have the possibility to proc Lucky.
* <math>R</math> is the rank of the Lucky perk.
* <math>p_{R}</math> is the proc chance of Lucky to activate (if the perk is on level 20 gear, then this value is multiplied by 1.1).
* <math>\textstyle\sum_{n=0}^{\infty}\left(1-p\right)^{n}p = 1</math> when <math>0 \leq p < 1</math> or <math> \left|1 - p\right| < 1</math>. This represents summing over all possibilities where integer <math>n \in [0,\infty)</math> represents the amount of hits prior to the proc of Lucky. The probability of Lucky proccing on hit <math>{n+1}</math> is therefore <math>\left(1-p\right)^{n}p</math>.
* <math>d^{(j)}_{n,i}</math> is the <math>i^{th}</math> random value uniformly sampled between the enemy's minimum  hit and maximum hit. The <math>j</math> describes different sets of hits.  The sets are regenerated for every new value of <math>n</math>.
** <math>d^{(0)}_{n,i}</math> has <math>n</math> elements with integer <math>i \in [1,n]</math>. This is the damage taken before the perk procs.
*** Clarification : This does mean that for <math>n=0</math> that there are no elements in this set.
** <math>d^{(1)}_{n}</math> is the damage taken from a single hit if the Lucky perk were to proc (without having it on gear).
** The set of values in <math>d^{(j)}_{n}</math> for integer <math>j \in [0,1]</math> is the same in both the numerator and denominator of the ratios for any given <math>n</math>.

;Damage reduction
* The average ratio of damage taken, <math>r_{avg}</math>, from Lucky to that of without Lucky is
::<math>r_{avg} = \frac{\sum\limits_{n=0}^{\infty}\left(1-p_{R}\right)^{n}p_{R}\left[\left(\sum\limits_{i=1}^{n}d^{(0)}_{n,i}\right) + 1  \right]}{\sum\limits_{n=0}^{\infty}\left(1-p_{R}\right)^{n}p_{R}\left[\left(\sum\limits_{i=1}^{n}d^{(0)}_{n,i}\right) + d^{(1)}_{n}  \right]}</math>
* The average damage reduction is then, after some rearranging,
::<math>1-r_{avg} = \frac{\sum\limits_{n=0}^{\infty}\left(1-p_{R}\right)^{n}p_{R}\left(d^{(1)}_{n} - 1  \right)}{\sum\limits_{n=0}^{\infty}\left(1-p_{R}\right)^{n}p_{R}\left[\left(\sum\limits_{i=1}^{n}d^{(0)}_{n,i}\right) + d^{(1)}_{n} \right]}</math>

;Simplifications
* This can be simplified if the assumption is that every value <math>d_{n,i}^{(0)}</math> <math>\forall</math> integer <math>i \in [1,n]</math>, <math> d_{n}^{(1)}</math> <math>\forall</math> integer <math>n \in [0,\infty)</math> is taken to be the same <math>\left(d_{n,i}^{(0)} = d_{n}^{(1)} \rightarrow d\right)</math>. In this scenario, there is no random element and the above <math>r_{avg}</math> is then only dependent on the proc chance. A table is provided at the top of the page.

Using these simplifications, the damage reduction reduces to 
::<math>1 - r_{avg} = p_{R}</math>
|}

==Sources==
{{PerkCreation|Lucky}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Silent|Silent
|gizmo = armour
|perks = Lucky[6]
|level = 32
|comment = Best chance at level 32 or above.
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Silent|Silent|Fungal|Fungal
|gizmo = armour
|perks = Lucky[6],Absorbative[1]
|potion = extreme
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Fungal|Fungal|Fungal|Fungal
|gizmo = armour
|perks = Lucky[4],Absorbative[2]
|level = 120
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Silent|Fortunate|Fortunate|Pious
|gizmo = armour
|perks = Lucky[6],Hoarding
|level = 120
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Silent|Silent|Faceted|Faceted
|gizmo = armour
|perks = Lucky[6],Crystal Shield[1]
|level = 120
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Silent|Silent|Subtle|Dextrous
|gizmo = armour
|perks = Lucky[6],Mobile
|level = 120
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Silent|Silent|Undead|Living
|gizmo = armour
|perks = Lucky[6],Undead Slayer
|level = 120
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent
|gizmo = armour
|perks = Lucky[5]
|potion = extreme
}}
{{Perk suggestion
|Silent|Silent|Silent|Fortunate|Fortunate
|gizmo = armour
|perks = Lucky[5],Hoarding
|potion = extreme
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Dextrous
|gizmo = armour
|perks = Lucky[4],Mobile
|potion = extreme
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Subtle
|gizmo = armour
|perks = Lucky[4],Mobile
|potion = extreme
}}
{{Perk suggestion
|Explosive|Explosive|Explosive|Explosive|Silent
|gizmo = armour
|perks = Lucky[1],Crackling[2-3] (3 is uncommon)
|level = 118
|comment = Best chance at level 118–119.
}}
{{Perk suggestion
|Fungal|Fungal|Fungal|Silent|Silent
|gizmo = armour
|perks = Lucky[2],Absorbative[2]
|potion = extreme
}}
{{Perk suggestions footer}}

==Update history==
{{UH|
* {{UL|type=patch|update=Ninja Strike & 2.25XP for FSW! - This Week In RuneScape|date=31 October 2022}}
** The Lucky perk will no longer occasionally state that damage was reduced by -1.

* {{UL|type=ninja|update=Patch Notes (18 July 2016)|date=18 July 2016}}
** The Lucky perk no longer triggers while the Resonance ability is in effect.

* {{UL|type=patch|update=Patch Notes (15 February 2016)|date=15 February 2016}}
** The Lucky Perk message is now filterable.

* {{UL|type=update|update=New Skill - Invention|date=25 January 2016}}
** Added to game.
}}

{{Perks}}
