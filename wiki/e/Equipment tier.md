# Equipment tier

Bron: https://runescape.wiki/w/Equipment_tier (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37325218 · 2026-12-05
Categorieën: Equipment by tier

{{redirect|Tier|Tier (disambiguation)}}
Equipment tier is the value for worn equipment that determines accuracy and damage of weapons and the armour value, damage bonus, and life point bonus of armour. It is often, but not always, the wield/wear requirement, which is usually the case for hybrid gear. The tier is shown on the item tooltip for combat gear.

Tier is a natural number; it is always greater than 0 and is not fractional. Equipment without bonuses is tierless. Currently, the highest tier is {{#dpl:category=Equipment by tier|namespace=Category|ordermethod=sortkey|count=1|order=descending|format=,%PAGE%¦²{replace¦%TITLE%¦Tier (.*) equipment¦$1}²,,}}, representing the Jagex Moderator Outfit which can only be owned by Jagex Moderators.

==Effects of equipment tier==
The following bonuses and effects are influenced by equipment tier:
* Equipment bonuses:
** Weapon accuracy
** Weapon damage
** Armour value
** Armour damage bonus
** Armour life point bonus
** Damage reduction
* Ability damage
* Ability scaling, including:
** Resonance and Debilitate scale directly with shield tier
** Bash scales with shield armour value, which depends on tier

The following bonuses/effects are not influenced by equipment tier:
* Equipment bonuses:
** Prayer bonus
* Most set effects and passive effects

==Armour tier penalty==
The main types of armour - tank, power, hybrid, PvP - have varying penalties for calculating their equipment stats from their tier.

If a piece of armour has tier <math>t</math>, its bonuses are with effective tier:
{| class="wikitable" style="text-align:center;"
! Type
! Armour value
! Damage bonus
! Life point bonus
|-
! Tank
| <math>t</math>
| <math>0</math>
| <math>t</math>
|-
! Power
| <math>t-5</math>
| <math>t</math>
| <math>0</math>
|-
! Hybrid
| <math>t-15</math>
| <math>0</math>
| <math>0</math>
|-
! PvP
| <math>t</math>
| <math>t</math>
| <math>0</math>
|}

In addition, most standard metal (bronze-dragon, novite-primal) chainbodies, square shields, and non-full helmets (formerly known as medium helmets) suffer a two tier penalty to their armour and life point values. Here, they are treated as normally tiered items - e.g. the rune chainbody is treated as a normal tier 48 item, not a tier 50 item with a penalty.

==Imperfect tiers==
Equipment with all their relevant bonuses reflected by a single tier (and correct type and speed) are referred to as perfectly tiered. For example, the drygore mace is a main-hand fastest-speed melee weapon with tier 90 accuracy and tier 90 main-hand fastest-speed damage; thus, it is perfectly tiered.

Imperfectly tiered equipment is not perfectly tiered. This can be due to one or more of the following:
* Mixed tiers - equipment with bonuses that correspond to different tiers. For example:
** Ruinous weapons have tier 100 accuracy and tier 90 damage
** Blade of Nymora and Blade of Avaryss have tier 90 accuracy and tier 80 damage
* Custom bonus - equipment where the bonuses do not line up with a tier at all. For example:
** Achromatic Balmung and its variants have tier 70 accuracy but damage around halfway between tier 71 and 72; as tier isn't fractional, this is a custom bonus.

==Formulae==
:For full tabulation of equipment bonuses values, see Calculator:Combat stats
During this section, the following formula is defined:

<math>f(t) = \frac{t^3}{500} + 10t + 100</math>

Where <math>t</math> is tier.

Also in use is the floor function <math>\lfloor x \rfloor</math>, which always rounds down: i.e. <math>\lfloor 9.6 \rfloor = 9</math>, <math>\lfloor 1.1 \rfloor = 1</math>
===Weapon accuracy===
The accuracy of all weapons is dependent solely on tier; class, hand, and speed do not affect it. It is calculated as <math>\lfloor f(t) \rfloor</math>.

===Weapon damage===
The displayed weapon damage is a simple multiple of the weapon's tier. The multiplier varies with hand, speed, and weapon type.

;General
The following table applies to the shown bonuses of all melee weapons, all thrown weapons, and all ranged weapons which generate their own ammunition (e.g. the crystal bow). For magic and other ranged weapons, the hover-overs won't directly show these numbers, but the combined effect of ammunition/spell should give damage in this table as well. 

{| class="wikitable" style="text-align:center;"
! Speed
! Main-hand
! Off-hand
! Two-hand
|-
! Fastest
| <math>\lfloor 9.6t \rfloor</math>
| <math>\lfloor 4.8t \rfloor</math>
| <math>\lfloor 14.4t \rfloor</math>
|-
! Fast
| <math>\lfloor 12.25t \rfloor</math>
| <math>\lfloor 6.125t \rfloor</math>
| <math>\lfloor 18.375t \rfloor</math>
|-
! Average
| <math>\lfloor 14.9t \rfloor</math>
| <math>\lfloor 7.45t \rfloor</math>
| <math>\lfloor 22.35t \rfloor</math>
|}

;Other ranged weapons
Most ranged weapons get some or all their damage from the ammunition in use. Those that generate their own ammunition and thrown weapons have a damage value using the above table.
* Main and off-hand weapons that do not provide their own ammunition do not have a damage bonus (generally dual-wielded crossbows)
* Ammunition provides the same bonus as a main-hand fastest weapon: <math>\lfloor 9.6t \rfloor</math>
* Two-handed fastest weapons (Seercull and Hexhunter bow) have a damage bonus of <math>\lfloor 4.8t \rfloor</math>
* Two-handed fast weapons (most shortbows) have a damage bonus of <math>\lfloor 8.775t \rfloor</math>
* Two-handed average weapons (most two-handed crossbows and longbows, but not shieldbows) have a damage bonus of <math>\lfloor 12.75t \rfloor</math>
* Shieldbows (which are two-handed average) have a damage bonus of <math>\lfloor 5.3t \rfloor</math>

The damage for ammunition and weapon are added together with speed/hand weightings, with the overall result giving the above table. The damage is capped at the lowest of the tiers of the ammunition and the weapon.

;Magic
Magic weapons do not have a damage bonus, as damage is provided by the spell selected and scaled to the speed of the weapon. The overall damage will correspond to the above table. Damage is capped at the lowest of the tiers of the spell and the weapon.

;Ability damage
{{main|Ability damage}}
When using abilities, the damage of the weapon is scaled to its speed. Thus, it doesn't matter exactly what your exact damage bonus is, your ability damage is:
* Main-hand: <math>\lfloor 9.6t \rfloor</math>
* Off-hand: <math>\lfloor 4.8t \rfloor</math>
* Two-handed or dual-wielding (when using the same tier in both hands): <math>\lfloor 14.4t \rfloor</math>

For ranged and magic, the tier used to calculate damage is the lower of the tier of the weapon wielded and the ammunition/spell used.

===Armour value===
Armour value is calculated similar to accuracy, with a multiplier for the slot. Effective tier penalties apply for hybrid and power armour.
* Head: <math>0.2f(t)</math>
* Body: <math>0.23f(t)</math>
* Legs: <math>0.22f(t)</math>
* Hands: <math>0.05f(t)</math>
* Feet: <math>0.05f(t)</math>
* Back: <math>0.03f(t)</math>
* Ring: <math>0.02f(t)</math>
* Shield: <math>0.2f(t)</math>
* Set (of all the same tier):
** Head, body, legs, hands, feet: <math>0.95f(t)</math>
** Head, body, legs, hands, feet, shield: <math>1.15f(t)</math>
** Head, body, legs, hands, feet, back, ring: <math>f(t)</math>
** Head, body, legs, hands, feet, back, ring, shield: <math>1.2f(t)</math>

===Armour damage bonus===
Damage bonus, much like weapon damage, is a simple multiplier of the tier. This is scaled with speed and hand to add to weapon damage/ability damage. Damage bonus only depends on tier for the following slots (the damage bonus of back equipment, rings, necklaces, etc does not depend on tier):

{| class="wikitable" style="text-align: center;"
! scope="col" | Slot
! scope="col" | Amount
|-
! scope="row" | Head
| <math>0.25t</math>
|-
! scope="row" | Body
| <math>0.375t</math>
|-
! scope="row" | Legs
| <math>0.3125t</math>
|-
! scope="row" | Hands
| <math>0.15625t</math>
|-
! scope="row" | Feet
| <math>0.15625t</math>
|-
! scope="row" | Set (all parts, same tier)
| <math>1.25t</math>
|}

===Armour life points bonus===
Life point bonuses only apply to shields tier 70 and greater, and armour tier 1 and greater.

{| class="wikitable" style="text-align: right; text-align: end;"
! scope="col" | Slot
! scope="col" | Amount
|-
! scope="row" | Head
| <math>10 \times t</math>
|-
! scope="row" | Body
| <math>15 \times t</math>
|-
! scope="row" | Legs
| <math>15 \times t</math>
|-
! scope="row" | Hands
| <math> 5 \times t</math>
|-
! scope="row" | Feet
| <math> 5 \times t</math>
|-
! scope="row" | Shield
| <math>35(t-69)</math>
|}

===Damage reduction===
The damage reduction of armour depends on the slot, type, and tier. PvM damage reduction is exclusive to tank armour and shields, while PvP damage reduction is available to all armour types.

The 2-tier penalty for medium helmets, chainbodies, and square shields does not apply here.

;PvM damage reduction (tank armour only)

{| class="wikitable" style="text-align:center;"
! Slot
! Reduction (%)
|-
! Head
| <math>0.02t</math>
|-
! Body
| <math>0.02t</math>
|-
! Legs
| <math>0.02t</math>
|-
! Hands
| <math>0.02t</math>
|-
! Feet
| <math>0.02t</math>
|-
! Shield
| <math>0.1t</math>
|}

;PvP damage reduction

{| class="wikitable" style="text-align:center;"
! rowspan="2" | Slot
! colspan="2" | Reduction (%)
|-
! Tank and PvP
! Power and Hybrid
|-
! Head
| <math>0.0375t</math>
| <math>0.01875t</math>
|-
! Body
| <math>0.06t</math>
| <math>0.03t</math>
|-
! Legs
| <math>0.0525t</math>
| <math>0.02625t</math>
|}

===Dungeoneering tier===
For most equipment, Dungeoneering tier <math>d</math> corresponds to equipment tier <math>t</math> using the following formula:<br /><math>t = \begin{cases}
5, & \mbox{if }d = 1 \\
99, & \mbox{if }d = 11 \\
10 \times (d-1), & \mbox{otherwise} \\
\end{cases}</math>

==See also==
* Equipment tables - for a tabulation of all equipment in each slot, sortable and filterable by tier
* :Category:Equipment by tier - for a list of all equipment in each tier
* Calculator:Combat stats - for tabulation of equipment bonuses at each tier

{{Combat articles}}
