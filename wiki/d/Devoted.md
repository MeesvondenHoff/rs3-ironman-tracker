# Devoted

Bron: https://runescape.wiki/w/Devoted (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37185899 · 2026-09-24

{{Confuse|Devotion}}
{{Otheruses|def=no|the improved perk|Enhanced Devoted}}
{{redirect|D4|the reward given by Mephisto in the Infernal Source|infernal dice (d4)}}
{{HasCalculator|Calculator:Combat/Combined_Enhanced_Devoted_and_Devoted}}
{{Infobox Perk
|name = Devoted
|update = New Skill - Invention
|release = 25 January 2016
|desc = 3% chance per rank on being hit that protection prayers will work at 100% (or 75% in PvP) for 3 seconds.<br>This perk has an increased chance to activate on level 20 items.
|gizmo = Armour
|max rank standard = 3
|max rank ancient = 4
|level = 74
|id = 533
}}
Devoted is a perk in Invention that has a chance each hit of replicating the damage reduction effect of Devotion for three seconds. This effect does not put the ability itself on cooldown. Devoted has an effective level requirement of 74 as the materials required can only be unlocked at that level; however, Enhanced Devoted can be utilised at any Invention level for the cost of two perk slots. It can be created in armour and ancient armour gizmos.

Any type of damage, including typeless damage and self-inflicting damage, can activate the perk. The hit that activates Devoted will also be affected by the perk's effect. Devoted will play the same animation as Devotion whenever it activates, but uses its own icon in the buffs and debuffs interface. In player-versus-player situations the icon does not appear.

{| class="wikitable" style="text-align:right;"
|+ Activation chance
! Rank
! Chance (Level 20)
|-
| 1 || 3% (3.3%)
|-
| 2 || 6% (6.6%)
|-
| 3 || 9% (9.9%)
|-
| 4 || 12% (13.2%)
|}

==Analysis==
Tables of damage reduction provided by Devoted in both player-versus-monster and player-versus-player situations when compared to using the protect prayers or deflect curses without Devotion. The damage reduction varies with the rank of Devoted, the attack rate of the enemy, and if Devoted is on level 20 gear.

To be more precise, it is really the frequency of ticks that the player is taking damage and not really the attack rate that determines the increased chance of continuous activations. However, in the simplest case, this is the attack rate of the enemy. As an example, take four enemies, each with an attack rate of 4, attacking the player with their hits offset by one tick from each other (enemy A attacks tick 1, enemy B attacks tick 2, ...). In this example, this is effectively the same as an attack rate of 1 to the player. This means that as long as the player is taking at least one hit every tick, regardless of the number of enemies attacking, the effective attack rate is 1. Conversely, if these same enemies, each with an attack rate of 4, are attacking the player on the same tick (enemy A attacks tick 1, enemy B attacks tick 1, ...), then the effective attack rate is 4. In general, more enemies attacking the player leads to a higher frequency of ticks that the player is taking hits, increasing the chance of continuous activations and therefore increasing the damage reduction.

The attack rate, <math>t_{AR}</math>, of the enemy (given in game ticks) has an effect on the damage reduction. The damage reduction in parentheses correspond to placing Devoted on level 20 gear.
<tabber>
Player-versus-monster=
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
| {{Round|{{#expr:100*ceil(5/1)*.03*1/(ceil(5/1)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.03*1*1.1/(ceil(5/1)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.03*1/(ceil(5/2)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.03*1*1.1/(ceil(5/2)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.03*1/(ceil(5/3)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.03*1*1.1/(ceil(5/3)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.03*1/(ceil(5/5)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.03*1*1.1/(ceil(5/5)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
|-
| 2 
| {{Round|{{#expr:100*ceil(5/1)*.03*2/(ceil(5/1)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.03*2*1.1/(ceil(5/1)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.03*2/(ceil(5/2)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.03*2*1.1/(ceil(5/2)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.03*2/(ceil(5/3)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.03*2*1.1/(ceil(5/3)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.03*2/(ceil(5/5)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.03*2*1.1/(ceil(5/5)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
|-
| 3 
| {{Round|{{#expr:100*ceil(5/1)*.03*3/(ceil(5/1)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.03*3*1.1/(ceil(5/1)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.03*3/(ceil(5/2)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.03*3*1.1/(ceil(5/2)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.03*3/(ceil(5/3)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.03*3*1.1/(ceil(5/3)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.03*3/(ceil(5/5)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.03*3*1.1/(ceil(5/5)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
|-
| 4
| {{Round|{{#expr:100*ceil(5/1)*.03*4/(ceil(5/1)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/1)*.03*4*1.1/(ceil(5/1)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/2)*.03*4/(ceil(5/2)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/2)*.03*4*1.1/(ceil(5/2)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/3)*.03*4/(ceil(5/3)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/3)*.03*4*1.1/(ceil(5/3)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*ceil(5/5)*.03*4/(ceil(5/5)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*ceil(5/5)*.03*4*1.1/(ceil(5/5)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
|}
|-|
Player-versus-player=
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
| {{Round|{{#expr:100*.5*ceil(5/1)*.03*1/(ceil(5/1)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.03*1*1.1/(ceil(5/1)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.03*1/(ceil(5/2)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.03*1*1.1/(ceil(5/2)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.03*1/(ceil(5/3)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.03*1*1.1/(ceil(5/3)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.03*1/(ceil(5/5)*.03*1+(1-.03*1))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.03*1*1.1/(ceil(5/5)*.03*1*1.1+(1-.03*1*1.1))}}|2}}%)
|-
| 2 
| {{Round|{{#expr:100*.5*ceil(5/1)*.03*2/(ceil(5/1)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.03*2*1.1/(ceil(5/1)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.03*2/(ceil(5/2)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.03*2*1.1/(ceil(5/2)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.03*2/(ceil(5/3)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.03*2*1.1/(ceil(5/3)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.03*2/(ceil(5/5)*.03*2+(1-.03*2))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.03*2*1.1/(ceil(5/5)*.03*2*1.1+(1-.03*2*1.1))}}|2}}%)
|-
| 3 
| {{Round|{{#expr:100*.5*ceil(5/1)*.03*3/(ceil(5/1)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.03*3*1.1/(ceil(5/1)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.03*3/(ceil(5/2)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.03*3*1.1/(ceil(5/2)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.03*3/(ceil(5/3)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.03*3*1.1/(ceil(5/3)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.03*3/(ceil(5/5)*.03*3+(1-.03*3))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.03*3*1.1/(ceil(5/5)*.03*3*1.1+(1-.03*3*1.1))}}|2}}%)
|-
| 4
| {{Round|{{#expr:100*.5*ceil(5/1)*.03*4/(ceil(5/1)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/1)*.03*4*1.1/(ceil(5/1)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/2)*.03*4/(ceil(5/2)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/2)*.03*4*1.1/(ceil(5/2)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/3)*.03*4/(ceil(5/3)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/3)*.03*4*1.1/(ceil(5/3)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
| {{Round|{{#expr:100*.5*ceil(5/5)*.03*4/(ceil(5/5)*.03*4+(1-.03*4))}}|2}}% ({{Round|{{#expr:100*.5*ceil(5/5)*.03*4*1.1/(ceil(5/5)*.03*4*1.1+(1-.03*4*1.1))}}|2}}%)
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
** <math>p_{R}</math> is the activation chance of Devoted. This depends on the rank of Devoted, and is multiplied by 1.1 if Devoted is on level 20 gear.
** <math>t_{d}</math> is the time that Devoted is active. It has a constant value of 5 game ticks.
** <math>t_{AR}</math> is the attack rate of the enemy in game ticks.
Each time the Devoted perk activates it will block <math>\left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil</math> hits from the enemy.

We build a random sequence which represents which hits from the enemy are blocked as follows:
* Start with an empty sequence
* At each step append a segment which is:
** 1 unblocked hit with probaility <math>1 - p_R</math> (Devoted does not activate on this hit)
** <math>\left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil</math> blocked hits with probability <math>p_R</math> (Devoted activates on the first hit of this segment)

Observe that the hits are therefore blocked or unblocked in the ratio <math>p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil : 1 - p_R </math>.

Hence, the probability that a hit is blocked is <math> \frac{p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil}{p_R\left( \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil-1 \right) +1}</math>

Assuming that the 1 damage resulting from a blocked hit under devotion is negligible, blocking a hit can be viewed as removing all of its damage and so the average damage reduction in player-versus-monster situations is simply the probability of blocking a hit,
:<math> R_{PvM} = \frac{p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil}{p_R\left( \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil-1 \right) +1}</math>

In player-versus-player situations devotion blocks 75% of the total damage, or half of the remaining damage after protection prayers are applied.
So the average damage reduction in this case is
:<math>  R_{PvP} = \frac{1}{2}\cdot\frac{p_R \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil}{p_R\left( \left\lceil{\frac{t_{d}}{t_{AR}}}\right\rceil-1 \right) +1}</math>
|}

===Enhanced Devoted and Devoted===

Having Devoted and Enhanced Devoted on one's gear has a benefit.{{CiteReddit|author=Mod Pi|url=https://old.reddit.com/r/runescape/comments/9ylwr6/devoted_and_enhanced_devoted_stack/ea39o0y/|date=20 November 2018|title=Devoted and enhanced devoted stack|name=DevotedAndEnhancedDevotedWorkTogether|archiveurl=https://reldo.runescape.wiki/i/102326|archivedate=13 January 2021}} Enhanced Devoted takes priority over Devoted. However, as Enhanced Devoted is unable to activate while it is currently active, this allows for a small window of time for Devoted to activate. Both Devoted and Enhanced Devoted, on their own, last five game ticks (three seconds). This also means that it is possible (though unlikely) to have continuous activations of Enhanced Devoted and Devoted. The chance of continuous activations occurring is highly dependent on the attack rate of the enemy. Further information about the combination can be found in the calculator linked at the top of this page.

==Sources==
{{PerkCreation|Devoted}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Saradomin|Zamorak|Zamorak|Zamorak|Saradomin|Zamorak|Zamorak|Zamorak|Zamorak
|gizmo = armour
|perks = Devoted[4],Impatient[4]
|level = 120
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak
|gizmo = armour
|perks = Devoted[3],Impatient[4]
|level = 120
|potion = extreme
|comment =
}}
{{Perk suggestion
|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak|Zaros
|gizmo = armour
|perks = Devoted[2],Impatient[4]
|level = 120
|potion = extreme
|comment = Up to two Zamorak components may swapped for Zaros components.
}}
{{Perk suggestion
|Bandos|Bandos|Saradomin|Saradomin|Saradomin|Saradomin|Saradomin|Saradomin
|gizmo = armour
|perks = Devoted[4],Genocidal
|level = 120
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak
|gizmo = armour
|perks = Impatient[3],Devoted[2-3]
|potion = extreme
}}
{{Perk suggestions footer}}

==Update history==
{{UH|
* {{UL|type=hotfix|update=Patch Notes (25 September 2017)|date=18 September 2017}}
** An issue with the Devoted perk was fixed.

* {{UL|type=patch|update=Patch Notes (10 April 2017)|date=10 April 2017}}
** A Devoted perk timer was added to the buff bar.

* {{UL|type=update|update=New Skill - Invention|date=25 January 2016}}
** Added to game.
}}

==References==
{{References}}

{{Perks}}
