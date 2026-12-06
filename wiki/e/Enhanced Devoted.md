# Enhanced Devoted

Bron: https://runescape.wiki/w/Enhanced_Devoted (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37185901 · 2026-09-24

{{Confuse|Devotion}}
{{Otheruses|def=no|the basic version|Devoted}}
{{HasCalculator|Calculator:Combat/Combined_Enhanced_Devoted_and_Devoted}}
{{Infobox Perk
|name = Enhanced Devoted
|release = 5 September 2016
|update = Invention & Mining Update – Augmentable Pickaxe, New Perks & Blueprints!
|desc = 4.5% chance per rank on being hit that protection prayers will work at 100% (or 75% in PvP) for 3 seconds. This does not stack with devoted.<br />This perk has an increased chance to activate on level 20 items.
|gizmo = Armour
|max rank standard = 3
|max rank ancient = 4
|id = 779
}}
Enhanced Devoted is a perk in Invention that is a 2-slot version of the Devoted perk. It has an improved chance on each hit of replicating the Devotion ability for 3 seconds, which causes protection and deflection prayers to reduce damage from the appropriate style to 1. The perk does not put the ability itself on cooldown. This perk takes up two slots in a gizmo, meaning that it cannot be paired with any other perk in the same gizmo. It is created in armour gizmos.

Any type of damage, including typeless damage and self-inflicted damage can activate the perk. The opponent's hit that activates Enhanced Devoted is also affected by the perk. Enhanced Devoted will play the same animation as Devotion whenever it activates, but has an icon of its own in the buffs/debuffs interface when triggered in a PvM situations. When triggered in a PvP situation, the icon doesn't appear.

{| class="wikitable" style="text-align:right;"
|+ Activation chance
! Rank
! Chance (Level 20)
|-
| 1 || 4.5% (4.95%)
|-
| 2 || 9.0% (9.90%)
|-
| 3 || 13.5% (14.85%)
|-
| 4 || 18.0% (19.80%)
|}

==Analysis==
Tables of damage reduction provided by Enhanced Devoted in both PvM and PvP situations. The damage reduction varies with the rank of the perk, the attack rate of the enemy, and if the perk is on level 20 gear.

To be more precise, it is really the frequency of ticks that the player is taking damage and not really the attack rate that determines the increased chance of continuous procs. However, in the simplest case, this is the attack rate of the enemy. As an example, consider four enemies, each with an attack rate of 4, attacking the player with their hits offset by one tick from each other (enemy A attacks tick 1, enemy B attacks tick 2, ...). In this example, this is effectively the same as an attack rate of 1 to the player. This means that as long as the player is taking at least one hit every tick, regardless of the number of enemies attacking, the effective attack rate is 1. Conversely, if these same enemies, each with an attack rate of 4, are attacking the player on the same tick (enemy A attacks tick 1, enemy B attacks tick 1, ...), then the effective attack rate is 4. In general, more enemies attacking the player leads to a higher frequency of ticks that the player is taking hits, increasing the chance of continuous procs and therefore increasing the damage reduction.

The attack rate, <math>t_{AR}</math>, of the enemy (given in game ticks) has an effect on the damage reduction. The damage reduction in parentheses correspond to placing this perk on level 20 gear.
<tabber>
PvM=
{| class="wikitable" style="text-align:right;"
! rowspan="2" | Rank
! colspan="4" | Average damage reduction
|-
! <math>t_{AR} = 1</math>
! <math>t_{AR} = 2</math>
! <math>t_{AR} = 3</math> or <math>4</math>
! <math>t_{AR} = 5+</math>
|-
| 1
| {{Round|{{#expr:100*ceil(5/1)*.045*1/(ceil(5/1)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.045*1*1.1/(ceil(5/1)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.045*1/(ceil(5/2)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.045*1*1.1/(ceil(5/2)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.045*1/(ceil(5/3)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.045*1*1.1/(ceil(5/3)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.045*1/(ceil(5/5)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.045*1*1.1/(ceil(5/5)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
|-
| 2 
| {{Round|{{#expr:100*ceil(5/1)*.045*2/(ceil(5/1)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.045*2*1.1/(ceil(5/1)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.045*2/(ceil(5/2)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.045*2*1.1/(ceil(5/2)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.045*2/(ceil(5/3)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.045*2*1.1/(ceil(5/3)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.045*2/(ceil(5/5)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.045*2*1.1/(ceil(5/5)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
|-
| 3 
| {{Round|{{#expr:100*ceil(5/1)*.045*3/(ceil(5/1)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.045*3*1.1/(ceil(5/1)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.045*3/(ceil(5/2)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.045*3*1.1/(ceil(5/2)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.045*3/(ceil(5/3)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.045*3*1.1/(ceil(5/3)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.045*3/(ceil(5/5)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.045*3*1.1/(ceil(5/5)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
|-
| 4
| {{Round|{{#expr:100*ceil(5/1)*.045*4/(ceil(5/1)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.045*4*1.1/(ceil(5/1)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.045*4/(ceil(5/2)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.045*4*1.1/(ceil(5/2)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.045*4/(ceil(5/3)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.045*4*1.1/(ceil(5/3)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.045*4/(ceil(5/5)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.045*4*1.1/(ceil(5/5)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
|}
|-|
PvP=
{| class="wikitable" style="text-align:right;"
! rowspan="2" | Rank
! colspan="4" | Average damage reduction
|-
! <math>t_{AR} = 1</math>
! <math>t_{AR} = 2</math>
! <math>t_{AR} = 3</math> or <math>4</math>
! <math>t_{AR} = 5+</math>
|-
| 1
| {{Round|{{#expr:100*.5*ceil(5/1)*.045*1/(ceil(5/1)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.045*1*1.1/(ceil(5/1)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.045*1/(ceil(5/2)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.045*1*1.1/(ceil(5/2)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.045*1/(ceil(5/3)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.045*1*1.1/(ceil(5/3)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.045*1/(ceil(5/5)*.045*1+(1-.045*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.045*1*1.1/(ceil(5/5)*.045*1*1.1+(1-.045*1*1.1))}}|2}}%)
|-
| 2 
| {{Round|{{#expr:100*.5*ceil(5/1)*.045*2/(ceil(5/1)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.045*2*1.1/(ceil(5/1)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.045*2/(ceil(5/2)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.045*2*1.1/(ceil(5/2)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.045*2/(ceil(5/3)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.045*2*1.1/(ceil(5/3)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.045*2/(ceil(5/5)*.045*2+(1-.045*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.045*2*1.1/(ceil(5/5)*.045*2*1.1+(1-.045*2*1.1))}}|2}}%)
|-
| 3 
| {{Round|{{#expr:100*.5*ceil(5/1)*.045*3/(ceil(5/1)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.045*3*1.1/(ceil(5/1)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.045*3/(ceil(5/2)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.045*3*1.1/(ceil(5/2)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.045*3/(ceil(5/3)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.045*3*1.1/(ceil(5/3)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.045*3/(ceil(5/5)*.045*3+(1-.045*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.045*3*1.1/(ceil(5/5)*.045*3*1.1+(1-.045*3*1.1))}}|2}}%)
|-
|4
| {{Round|{{#expr:100*.5*ceil(5/1)*.045*4/(ceil(5/1)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.045*4*1.1/(ceil(5/1)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.045*4/(ceil(5/2)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.045*4*1.1/(ceil(5/2)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.045*4/(ceil(5/3)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.045*4*1.1/(ceil(5/3)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.045*4/(ceil(5/5)*.045*4+(1-.045*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.045*4*1.1/(ceil(5/5)*.045*4*1.1+(1-.045*4*1.1))}}|2}}%)
|}
</tabber>

{| class="wikitable mw-collapsible mw-collapsed"
|-
!Calculations
|-
|
* Assumptions: 
** The enemy is always attacking with the same style that matches the protect prayer or deflect curse used.
** The enemy is always attacking at the same attack rate.
* Definitions:
** <math>p_{R}</math> is the activation chance of Enhanced Devoted. This depends on the rank of Enhanced Devoted, and is multiplied by 1.1 if Enhanced Devoted is on level 20 gear.
** <math>t_{d}</math> is the time that Enhanced Devoted is active. It has a constant value of 5 game ticks.
** <math>t_{AR}</math> is the attack rate of the enemy in game ticks.
Each time the Enhanced Devoted perk activates it will block <math>\left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil</math> hits from the enemy.

We build a random sequence which represents which hits from the enemy are blocked as follows:
* Start with an empty sequence
* At each step append a segment which is:
** 1 unblocked hit with probaility <math>1 - p_R</math> (Enhanced Devoted does not activate on this hit)
** <math>\left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil</math> blocked hits with probability <math>p_R</math> (Enhanced Devoted activates on the first hit of this segment)

Observe that the hits are therefore blocked or unblocked in the ratio <math>p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil : 1 - p_R </math>.

Hence, the probability that a hit is blocked is <math> \frac{p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil}{p_R\left( \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil-1 \right) +1}</math>

Assuming that the 1 damage resulting from a blocked hit under devotion is negligible, blocking a hit can be viewed as removing all of its damage and so the average damage reduction in player-versus-monster situations is simply the probability of blocking a hit,
:<math> R_{PvM} = \frac{p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil}{p_R\left( \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil-1 \right) +1}</math>

In player-versus-player situations devotion blocks 75% of the total damage, or half of the remaining damage after protection prayers are applied.
So the average damage reduction in this case is
:<math>  R_{PvP} = \frac{1}{2}\cdot\frac{p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil}{p_R\left( \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil-1 \right) +1}</math>
|}

===Enhanced Devoted and Devoted===

Having Devoted and Enhanced Devoted on one's gear has a benefit.{{CiteReddit|author=Mod Pi|url=https://old.reddit.com/r/runescape/comments/9ylwr6/devoted_and_enhanced_devoted_stack/ea39o0y/|date=20 November 2018|title=Devoted and enhanced devoted stack|name=DevotedAndEnhancedDevotedWorkTogether|archiveurl=https://reldo.runescape.wiki/i/102326|archivedate=13 January 2021}} Enhanced Devoted takes priority over Devoted. However, as Enhanced Devoted is unable to proc while it is currently active, this allows for a small window of time for Devoted to proc. Both Devoted and Enhanced Devoted, on their own, last 5 game ticks (3 seconds). This also means that it is possible (though unlikely) to have continuous procs of Enhanced Devoted and Devoted. The chance of continuous procs occurring is highly dependent on the attack rate of the enemy. Further information about the combination can be found in the calculator linked at the top of this page.

==Sources==
{{PerkCreation|Enhanced Devoted}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Faceted|Faceted|Faceted|Faceted|Faceted|Faceted|Faceted|Faceted
|gizmo = armour
|perks = Enhanced Devoted[4]
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Strong|Faceted|Faceted|Faceted|Faceted|Faceted|Faceted|Faceted
|gizmo = armour
|perks = Enhanced Devoted[4]
|potion = extreme
|comment =
}}
{{Perk suggestion
|Faceted|Faceted|Faceted|Faceted|Faceted
|gizmo = armour
|perks = Enhanced Devoted[2-3]
|potion = extreme
}}
{{Perk suggestions footer}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (10 April 2017)|date=10 April 2017}}
** An Enhanced Devoted perk timer was added to the buff bar.

* {{UL|type=update|update=Invention & Mining Update – Augmentable Pickaxe, New Perks & Blueprints!|date=5 September 2016}}
** Added to game.
}}

==References==
{{References}}

{{Perks}}
