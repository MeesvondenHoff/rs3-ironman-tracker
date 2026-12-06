# Crystal Shield (perk)

Bron: https://runescape.wiki/w/Crystal_Shield_(perk) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37218686 · 2026-10-26

{{otheruses|the perk|the item|Crystal shield}}
{{otheruses|def=no|other uses|Crystal shield (disambiguation)}}
{{HasCalculator|Calculator:Combat/Crystal Shield (perk)}}
{{Infobox Perk
|name = Crystal Shield (perk)
|release = 5 September 2016
|update = Invention & Mining Update – Augmentable Pickaxe, New Perks & Blueprints!
|desc = Has a 10% chance to activate on taking damage, lasting 10 seconds. 5% of damage taken per rank is totalled for this period, becoming temporary lifepoints afterwards. These last either 30 seconds or until depleted through further damage. (1 minute cooldown)<br>This perk has an increased chance to activate on level 20 items.
|gizmo = Armour
|max rank standard = 3
|max rank ancient = 4
|id = 780
}}
Crystal Shield is a defensive perk that, upon activation, will add 5% of all damage taken per rank for ten seconds into a pool of life points. This also includes typeless damage. For the following 30 seconds, damage taken will reduce this storage of life points rather than the player's actual life points until the separate pool is depleted or the 30 seconds have passed. It can be created in armour gizmos.

The perk has a 10% chance of activating (11% on a level 20 item). The hit that activates the Crystal Shield will also be added to the life point pool. This perk has a one-minute cooldown after it has activated.

When the perk triggers, it prompts the message: {{RSFont|Your Crystal Shield perk has activated and will begin storing damage to use as ablative hitpoints.|color=#00FF00}} When the stored life points deplete, it prompts the message: {{RSFont|Your crystal shield lifepoints have been depleted!}} When the timer ends before the stored life points deplete, it prompts the message: {{RSFont|Your crystal shield perk has run out!}} When the player doesn't receive significant damage during the perk's activation period, it prompts the message: {{RSFont|You did not absorb enough damage to generate a crystal shield.}}

Damage from poison can also trigger the perk. Any self-inflicted damage is also added to the life point pool. These include:
* Nitroglycerine and Unidentified liquid
* Super Zamorak brew and Zamorak brew
* Self-damaging abilities, e.g. Onslaught
* Rock cake

==Analysis==
Table of damage reduction provided by Crystal Shield. The damage reduction varies with the rank of the perk, the attack rate of the enemy, and if the perk is on level 20 gear.

To be more precise, it is really the frequency of ticks that the player is taking damage and not really the attack rate that determines the effective attack rate. However, in the simplest case, this is the attack rate of the enemy. As an example, take 4 enemies, each with an attack rate of 4, attacking the player with their hits offset by one tick from each other (enemy A attacks tick 1, enemy B attacks tick 2, ...). In this example, this is effectively the same as an attack rate of 1 to the player. This means that as long as the player is taking at least one hit every tick, regardless of the number of enemies attacking, the effective attack rate is 1. Conversely, if these same enemies, each with an attack rate of 4, are attacking the player on the same tick (enemy A attacks tick 1, enemy B attacks tick 1, ...), then the effective attack rate is 4. In general, more enemies attacking the player leads to a higher frequency of ticks that the player is taking hits, lowering the effective attack rate.

The attack rate, <math>t_{AR}</math>, of the enemy (given in game ticks) has an effect on the damage reduction. The damage reduction in parentheses correspond to placing this perk on level 20 gear.

{| class="wikitable" style="text-align:center;"
! rowspan="2" | Rank
! colspan="8" | Average damage reduction
|-
! <math>t_{AR} = 1 </math>
! <math>t_{AR} = 2 </math>
! <math>t_{AR} = 3 </math>
! <math>t_{AR} = 4 </math>
! <math>t_{AR} = 5 </math>
! <math>t_{AR} = 6 </math>
! <math>t_{AR} = 7 </math>
! <math>t_{AR} = 8 </math>
|-
| 1
| {{Round|{{#expr:100*ceil(16/1)*(.05*1)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/1)*(.05*1)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/2)*(.05*1)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/2)*(.05*1)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/3)*(.05*1)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/3)*(.05*1)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/4)*(.05*1)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/4)*(.05*1)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/5)*(.05*1)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/5)*(.05*1)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/6)*(.05*1)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/6)*(.05*1)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/7)*(.05*1)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/7)*(.05*1)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/8)*(.05*1)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/8)*(.05*1)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.11)}}|2}}%)
|-
| 2
| {{Round|{{#expr:100*ceil(16/1)*(.05*2)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/1)*(.05*2)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/2)*(.05*2)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/2)*(.05*2)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/3)*(.05*2)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/3)*(.05*2)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/4)*(.05*2)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/4)*(.05*2)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/5)*(.05*2)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/5)*(.05*2)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/6)*(.05*2)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/6)*(.05*2)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/7)*(.05*2)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/7)*(.05*2)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/8)*(.05*2)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/8)*(.05*2)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.11)}}|2}}%)
|-
| 3
| {{Round|{{#expr:100*ceil(16/1)*(.05*3)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/1)*(.05*3)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/2)*(.05*3)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/2)*(.05*3)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/3)*(.05*3)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/3)*(.05*3)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/4)*(.05*3)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/4)*(.05*3)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/5)*(.05*3)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/5)*(.05*3)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/6)*(.05*3)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/6)*(.05*3)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/7)*(.05*3)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/7)*(.05*3)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/8)*(.05*3)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/8)*(.05*3)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.11)}}|2}}%)
|-
| 4
| {{Round|{{#expr:100*ceil(16/1)*(.05*4)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/1)*(.05*4)/(ceil(16/1) + ceil((100-16)/1) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/2)*(.05*4)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/2)*(.05*4)/(ceil(16/2) + ceil((100-16)/2) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/3)*(.05*4)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/3)*(.05*4)/(ceil(16/3) + ceil((100-16)/3) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/4)*(.05*4)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/4)*(.05*4)/(ceil(16/4) + ceil((100-16)/4) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/5)*(.05*4)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/5)*(.05*4)/(ceil(16/5) + ceil((100-16)/5) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/6)*(.05*4)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/6)*(.05*4)/(ceil(16/6) + ceil((100-16)/6) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/7)*(.05*4)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/7)*(.05*4)/(ceil(16/7) + ceil((100-16)/7) -1 + 1/.11)}}|2}}%)
| {{Round|{{#expr:100*ceil(16/8)*(.05*4)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.1)}}|2}}% ({{Round|{{#expr:100*ceil(16/8)*(.05*4)/(ceil(16/8) + ceil((100-16)/8) -1 + 1/.11)}}|2}}%)
|}

{| class="wikitable mw-collapsible mw-collapsed"
|-
!Calculations
|-
|
;Notes
* A calculator for this is at the top of this page.
* Assumptions : 
** The pool of life points is always depleted.
** The player's life points during the reduction phase are not a factor.
** The enemy is always attacking at the same attack rate.
* <math>p</math> is the proc chance of Crystal Shield to activate (.10 normally, .11 if the Crystal Shield perk is on level 20 gear).
* <math>\textstyle\sum_{n=0}^{\infty}\left(1-p\right)^{n}p = 1</math> when <math>0 \leq p < 1</math> or <math> \left|1 - p\right| < 1</math>. This represents summing over all possibilities where integer <math>n \in [0,\infty)</math> represents the amount of hits prior to the proc of Crystal Shield. The probability of Crystal Shield proccing on hit <math>{n+1}</math> is therefore <math>\left(1-p\right)^{n}p</math>.
* <math>R</math> is the rank of the Crystal Shield perk.
* <math>t_{abs}</math> is the time of the absorption phase of Crystal Shield. This is taken to be 16 game ticks.
* <math>t_{cd}</math> is the cooldown time of Crystal Shield. This is taken to be 100 game ticks.
* <math>t_{AR}</math> is the attack rate of the enemy in game ticks.
* <math>d^{(j)}_{n,i}</math> is the <math>i^{th}</math> random value uniformly sampled between the enemy's minimum  hit and maximum hit. The <math>j</math> describes different sets of hits.  The sets are regenerated for every new value of <math>n</math>.
** <math>d^{(0)}_{n,i}</math> has <math>n</math> elements with integer <math>i \in [1,n]</math>. This is the damage taken before the perk procs.
*** Clarification : This does mean that for <math>n=0</math> that there are no elements in this set.
** <math>d^{(1)}_{n,i}</math> has <math>\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil</math> elements with integer <math>i \in \left[1,\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil\right]</math>. This is the damage taken during the absorption phase.
** <math>d^{(2)}_{n,i}</math> has <math>\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AR}}}\right\rceil</math> elements with integer <math>i \in \left[1,\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AR}}}\right\rceil\right]</math>. This is the damage taken from the end of the absorption phase until the chance for Crystal Shield to proc is no longer on cooldown.
** The set of values in <math>d^{(j)}_{n}</math> for integer <math>j \in [0,2]</math> is the same in both the numerator and denominator of the ratios for any given <math>n</math>.
* The flooring function <math>\left(\lfloor{}\rfloor\right)</math> is used in the <math>\sum\nolimits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil}\left\lfloor{.05 \times R \times d^{(1)}_{n,i}}\right\rfloor</math> term because the game truncates the amount to be added into the pool. This is important because the amount added to the pool is directly related to the amount of damage taken per hit during the absorption phase. This means that for <math>R = 1</math>, any damage taken under 20 during the absorption phase will not contribute to the shield. Similarly, for <math>R = 2</math>, <math>R = 3</math>, and <math>R = 4</math>, any damage taken that is under 10, 7, and 5, respectively, during the absorption phase will not contribute to the shield. If each individual hit during the absorption phase is under these respective lower limit values per Crystal Shield rank, then a shield will not form.

;Damage reduction
* The average ratio of damage taken, <math>r_{avg}</math>, from Crystal Shield to that of without Crystal Shield is
::<math>r_{avg} = \frac{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\left[\sum\limits_{i=1}^{n}d^{(0)}_{n,i} + \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil}\left(d^{(1)}_{n,i} - \left\lfloor{.05 \times R \times d^{(1)}_{n,i}}\right\rfloor\right) + \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AR}}}\right\rceil}d^{(2)}_{n,i} \right]}{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\left[\sum\limits_{i=1}^{n}d^{(0)}_{n,i} + \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil}d^{(1)}_{n,i} + \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AR}}}\right\rceil}d^{(2)}_{n,i} \right]}</math>
* The average damage reduction is then, after some rearranging,
::<math>1-r_{avg} = \frac{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil}\left\lfloor{.05 \times R \times d^{(1)}_{n,i}}\right\rfloor}{\sum\limits_{n=0}^{\infty}\left(1-p\right)^{n}p\left[\sum\limits_{i=1}^{n}d^{(0)}_{n,i} + \sum\limits_{i=1}^{\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil}d^{(1)}_{n,i} + \sum\limits_{i=1}^{\left\lceil{\frac{t_{cd}-t_{abs}}{t_{AR}}}\right\rceil}d^{(2)}_{n,i} \right]}</math>

;Simplifications
* This can be simplified if the assumption is that every value of <math>d_{n,i}^{(j)}</math> <math>\forall</math> integer <math>i \in [1,n]</math>, integer <math>n \in [0,\infty)</math>, integer <math>j \in [0,2]</math>,  is taken to be the same <math>\left(d_{n,i}^{(j)} \rightarrow d\right)</math>.  In this scenario, there is no random element and the above <math>r_{avg}</math> is then only dependent on the proc chance and the attack rate of the enemy. This simplification is increasingly accurate in the limit of large <math>d</math>. A value of constant damage taken under 80 will have a noticeable effect. All examples provided in the table above are using large enough values of <math>d</math> such that the values should not change to 2 decimal places in percent.

Using these simplifications, the damage reduction reduces to 
::<math> 1 - r_{avg} = \frac{\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil \left(.05 \times R\right)}{\left\lceil{\frac{t_{abs}}{t_{AR}}}\right\rceil + \left\lceil{\frac{t_{cd}-t_{abs}}{t_{AR}}}\right\rceil - 1 + \frac{1}{p}}
</math> 

{| class="wikitable mw-collapsible mw-collapsed"
|-
! Proof of the simplification
|-
|{{/Proof of the simplification}}
|} 
|}

==Sources==
{{PerkCreation|Crystal Shield}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Faceted|Faceted|Faceted|Faceted|Faceted|Faceted|Faceted
|gizmo = armour
|perks = Crystal Shield[4]
|level = 37
|comment = Best chance at level 16–37 Invention. It may requires multiple attempts to acquire this.
}}
{{Perk suggestion
|Faceted|Faceted|Faceted|Faceted|Faceted|Harnessed|Subtle|Subtle|Dextrous
|gizmo = armour
|perks = Crystal Shield[4],Reflexes
|ancient = y
|level = 112
|comment = Best chance at level 112–113 Invention.
}}
{{Perk suggestion
|Subtle|Subtle|Faceted|Faceted|Faceted|Faceted|Faceted|Dextrous|Clear
|gizmo = armour
|perks = Crystal Shield[4],Mobile
|ancient = y
|level = 112
|comment = Best chance at level 112–113 Invention.
}}
{{Perk suggestion
|Noxious|Noxious|Noxious|Noxious|Noxious|Noxious|Noxious|Faceted|Faceted
|gizmo = armour
|perks = Crystal Shield[1],Biting[4]
|ancient = y
|level = 120
|potion = extreme
|comment =
}}
{{Perk suggestion
|Faceted|Faceted|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak|Zamorak|Zaros
|gizmo = armour
|perks = Crystal Shield[1],Impatient[4]
|ancient = y
|level = 100
|comment = Best chance at level 100–101 Invention.
}}
{{Perk suggestion
|Silent|Silent|Silent|Silent|Silent|Silent|Silent|Faceted|Faceted
|gizmo = armour
|perks = Crystal Shield[1],Lucky[6]
|potion = extreme
}}
{{Perk suggestion
|Culinary|Culinary|Culinary|Culinary|Culinary|Culinary|Faceted|Faceted|Oceanic
|gizmo = armour
|perks = Crystal Shield[1],Invigorating[4]
|ancient = y
|level = 120
|comment = Best chance at level 120–121 Invention.
}}
{{Perk suggestion
|Faceted|Faceted|Faceted|Faceted|Faceted
|gizmo = armour
|perks = Crystal Shield[3]
|level = 58
|comment = Best chance at level 58–59 Invention.
}}
{{Perk suggestion
|Subtle|Subtle|Faceted|Faceted|Faceted
|gizmo = armour
|perks = Crystal Shield[2-3],Mobile
|potion = extreme
}}
{{Perk suggestion
|Faceted|Explosive|Explosive|Explosive|Explosive
|gizmo = armour
|perks = Crystal Shield[1],Crackling[2-3]
}}
{{Perk suggestions footer}}

==Update history==
{{UH|
* {{UL|type=hidden|update=This Week In RuneScape: The Croesus Front|date=27 September 2021}}
** Crystal Shield now has a new hitsplat. This hitsplat type is shared with the 5 piece passive part of the set effect of the Cryptbloom armour, Nature's Envoy, called fungal shield. Along with this update, the extreme uses of Crystal Shield no longer work.

* {{UL|type=patch|update=Patch Notes (11 March 2019)|date=11 March 2019}}
** The following message now gets filtered: "Your crystal shield lifepoints have been depleted!"

* {{UL|type=patch|update=Patch Notes (12 June 2017)|date=12 June 2017}}
** A debuff icon has been added to tell you when Crystal Shield comes off Cooldown (similar to Crackling).
** A tooltip has been to the Crystal Shield defence active buff icon which shows how many temporary life points you have.
** A 1 minute cooldown text line has been added to the Crystal Shield and Crackling perk descriptions.

* {{UL|type=update|update=Invention & Mining Update – Augmentable Pickaxe, New Perks & Blueprints!|date=5 September 2016}}
** Added to game.
}}

==References==
{{reflist|group=math}}

{{Perks}}
