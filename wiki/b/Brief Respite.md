# Brief Respite

Bron: https://runescape.wiki/w/Brief_Respite (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36604022 · 2024-12-10

{{Infobox Perk
|name = Brief Respite
|update = New Skill - Invention
|release = 25 January 2016
|desc = Reduces cooldown for Guthix's Blessing and Rejuvenate by 5% per rank, and total healing by 1% of max lifepoints per rank.
|gizmo = Armour
|max rank standard = 3
|max rank ancient = 4
|id = 529
}}
Brief Respite is an Invention perk that reduces the Guthix's Blessing and Rejuvenate abilities' total healing and cooldown. It can be created in armour gizmos. When these two abilities are used with this perk, Ice Asylum, which shares a cooldown with them, will also share the reduced cooldown. If Ice Asylum is used with this perk, all 3 abilities will go on the original 5 minute cooldown. If the effect of the Enhanced Excalibur, which also shares a cooldown with the 3 aforementioned abilities, is used with this perk, it will retain its 5 minute cooldown, but the 3 other abilities will have their cooldowns reduced. The Enhanced Excalibur's cooldown will be always be 5 minutes regardless if the other 3 abilties are off of cooldown or not.

Brief Respite's value can be judged based on its effective life points healed per minute. The actual effect varies between the two abilities.

Guthix's Blessing is at the disadvantage of miscalculated healing, such that each time it restores life points, the amount restored is <math>\left \lfloor \frac{8 - R}{100} \times LP \right \rfloor</math>. Instead of roughly 40% total, Guthix's Blessing heals roughly 35%, 30%, 25%, or 20%, depending on rank, with cooldowns equal to that of Rejuvenate.

Rejuvenate is calculated such that for each time the ability restores life points, the amount restored is <math>\left \lfloor \frac{40 - R}{100}\times \frac{1}{16} \times LP \right \rfloor</math>.

{| class="wikitable" style="text-align:right;"
|+ Effective healing for Guthix's Blessing
! Rank
! Cooldown
! Lifepoints
! LP healed
! Cooldown (s)
! LP/min
|-
| None || 0% || 0% || 40% || 300 || 8.000%
|-
| 1 || 5% || 1% || 35% || 285 || 7.368%
|-
| 2 || 10% || 2% || 30% || 270 || 6.667%
|-
| 3 || 15% || 3% || 25% || 255 || 5.882%
|-
| 4 || 20% || 4% || 20% || 240 || 5.000%
|}

{| class="wikitable" style="text-align:right;"
|+ Effective healing for Rejuvenate
! Rank
! Cooldown
! Lifepoints
! LP healed
! Cooldown (s)
! LP/min
|-
| None || 0% || 0% || 40% || 300 || 8.000%
|-
| 1 || 5% || 1% || 39% || 285 || 8.211%
|-
| 2 || 10% || 2% || 38% || 270 || 8.444%
|-
| 3 || 15% || 3% || 37% || 255 || 8.706%
|-
| 4 || 20% || 4% || 36% || 240 || 9.000%
|}

==Calculation==
The calculations above for the effective healing <math>E</math> for rank <math>R</math> of Blessing of Guthix follow the formula
:<math>E = 60 \times \left( \frac{5 \times \left(8 - R\right)}{\left(1 - 0.05 \times R \right) \times 300} \right)</math>

The corresponding values for Rejuvenate follow the formula
:<math>E = 60 \times \left( \frac{40 - R}{\left(1 - 0.05 \times R \right) \times 300} \right)</math>

In both cases the errors caused by roundings are omitted.

==Sources==
{{PerkCreation|Brief Respite}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (22 February 2016)|date=22 February 2016}}
** The Brief Respite perk now reduces healing by 1% (down from 3%) and reduces the ability’s cooldown by 5% (up from 3%).

* {{UL|type=update|update=New Skill - Invention|date=25 January 2016}}
** Added to game.
}}

{{Perks}}
