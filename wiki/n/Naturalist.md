# Naturalist

Bron: https://runescape.wiki/w/Naturalist (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37289182 · 2026-11-22

{{Otheruses|def=no|the potion|Naturalist's potion}}
{{Infobox Perk
|name = Naturalist
|release = 12 May 2025
|update = Augmented Runecrafting & Thieving launches today! - This Week In RuneScape
|gizmo = Tool
|desc = When successfully gathering from a Woodcutting, Mining or Fishing resource, gives a 0.5% chance per rank to activate a random skill specific buff.
|max rank standard = 5
|max rank ancient = 5
|id = 15383
}}
Naturalist is a perk in Invention that grants +0.5% chance per rank to gain a random skill-specific buff on a successful gathering action, lasting 60 seconds. The perk applies to Fishing, Mining, and Woodcutting.

Each subsequent activation extends any pre-existing buff given the perk by a further 60 seconds. For example, if the player had recently gained the Deep Sea Fishing additional catch buff whilst fishing, and were to receive it again whilst there is 12 seconds remaining, the total time of the active buff would become 72 seconds. However, receiving buffs from the perk will currently override the same buffs that are received from their original sources, reducing their time remaining to 60 seconds.

When the perk triggers, it prompts the following filterable messaging: {{RSFont|Your Naturalist perk has activated a random [Skill] buff!|colour=#00FF00}} followed by a message describing the random buff.

The possible buffs are:
* Fishing – Deep Sea Fishing buffs:
** Deep Sea Fishing additional catch (10% chance for an extra catch)
** Deep Sea Fishing catch rate (10% increase to Fishing success rate)
** Deep Sea Fishing XP boost (5% experience boost)
* Mining:
** Mining critical chance enhancer (10% increase to chance)
** Mining geode enhancer (10% increase to chance)
** Shooting Star effect (25% chance for an extra ore)
* Woodcutting – overgrown idols buffs (each last 60 seconds):
** Overgrown idol additional log (10% chance for an additional log)
** Overgrown idol cut rate (doubled cut rate)
** Overgrown idol log banking (chopped logs will be banked)
** Overgrown idol success rate (10% increase to Woodcutting success rate)
** Overgrown idol XP boost (5% experience boost)

Naturalist can activate even when under the effects of the sign of the porter, as well with as item consumption effects such as the fury shark outfit, Always Adze relic power, and Superheat Form.

The buff gained is dependant on the resource being gathered, not the tool being used. For example, a player fishing while wielding a pickaxe with the Naturalist perk will activate one of the Deep Sea Fishing buffs.

Currently, Naturalist does not activate while mining at Croesus, the Gate of Elidinis or whilst using Crystallise. The perk works as expected on Croesus when fishing and woodcutting.

{| class="wikitable" style="text-align:right;"
|+ Buff chance
! Rank
! Chance (Level 20)
|-
| 1 || 0.5% (0.55%)
|-
| 2 || 1% (1.1%)
|-
| 3 || 1.5% (1.65%)
|-
| 4 || 2% (2.2%)
|-
| 5 || 2.5% (2.75%)
|}

The effectiveness of the Naturalist perk scales with the rate of successful resource-gaining actions, with activities where resources are gained more frequently having a higher Naturalist buff uptime. For Fishing and Woodcutting, this continues until a success chance of slightly above 90%, after which the effectiveness of the "+10% success rate" buffs begin to decrease. The player's success chance may be determined using the calculators for Fishing and Woodcutting.

A full analysis of the perk's effectiveness is given below. For convenience, the results for Fishing and Woodcutting can be simplified as follows for Naturalist 5 with a success chance of 90% or lower:
* Fishing: 0.4167% resource gain and 0.3125% experience gain per 10% success rate. Both are multiplied by 0.8 for 5-tick fishing.
* Woodcutting: 1.5% resource gain and 1.4375% experience gain per 10% success rate. The experience gain increases to 1.5625% for trees that do not give resources such as crystal trees.
All given rates are relative to the base rates, before the addition of direct experience boosts or resource doubling effects.

The calculations for Naturalist's effect on Mining are much more complex. In general, Naturalist is quite weak for Mining due to the low frequency of obtaining resources, especially for core ores. The buffs themselves provide smaller benefits to experience than Fishing, but larger benefits to resources. As such, experience gains are almost always under 1%. Resource gains can be higher than Fortune for lower durability rocks (e.g. alaea crablets, red sandstone), but are worse on higher durability rocks, especially if using stone spirits as they are doubled by Fortune but not Naturalist.

==Analysis==
The following analysis makes several assumptions to simplify the calculations made:
# All buffs have an equal probability of activating (data verifying this has not been collected).
# The tool's equipment level is under level 20, and thus does not benefit from the increased perk activation chance.
# Interactions between different buffs that are active at the same time are ignored.
# The increase in perk activation chance when a success rate or critical swing buff is active is ignored.
# Only the base resource and experience rates are taken into account. The following are ignored outside of perk combos:
#* Direct experience boosts (e.g. bonus XP)
#* Resource doubling buffs (e.g. perfect juju woodcutting potion or stone spirits)
#* Active skilling interactions (e.g. rockertunities)
# For Fishing, only fishing spots with one type of fish are considered.
# For Mining, several additional assumptions are made:
#* The player is using an appropriate pickaxe, so rock hardness does not affect mining damage.
#* The player's swings have no damage variation other than critical swings.
#* Damage is not wasted. Excess damage will roll over to the next ore's progress.
#* For the double ore buff, each activation is treated as a standalone minute, ignoring the scenario where an existing buff is extended.

===Fishing and Woodcutting===
The basic formula for the increase in resource or experience gain from using the perk is given by the formula:

<math>total\ gain = procs/hour \times \frac{1}{N} \times \sum \bigl(gain/proc_{buff 1} + gain/proc_{buff 2} + ... \bigr)</math>

The number of activations ("procs") per hour is given by:

<math>procs/hour = S \times A \times 0.005 \times R</math>,

where
* S is the chance of a successful cut or catch
* A is the number of actions per hour, which is 1,500 for most resources but 1,200 for 5-tick fishing
* 0.005 is the chance per rank for the Naturalist perk to activate
* R is the rank of the Naturalist perk
* N is the number of buff types for the skill

The formulae expressing the gain per activation of each buff as a proportion of the total resources or experience per hour is shown in the table below.
{| class="wikitable" style="text-align: center;"
|+
! Buff
! Resource gain
! Experience gain
|-
| Double cut
| <math>\frac{1}{60}</math>
| <math>\frac{1}{60}</math>
|-
| +5% XP
| N/A
| <math>\frac{0.05}{60}</math>
|-
| +10% double logs/fish
| <math>\frac{0.1}{60}</math>
| N/A
|-
| Log banking
| N/A
| N/A
|-
| +10% success chance
| <math>\frac{[\min(1.1 \times S,1) - S]\times A }{60 \times S \times A}</math>
| <math>\frac{[\min(1.1 \times S,1) - S]\times A }{60 \times S \times A}</math>
|}
Note that the success chance boost is multiplicative. At a success rate of around 90% and below, the gain from each success chance buff is 0.1/60 of the total resources or experience per hour.

This gives the following overall formulae for woodcutting and 4-tick fishing: 

<math>% fish/hour = (S \times A \times 0.005 \times R) \times \left ( \frac{1}{3} \right ) \times \Biggl( \frac{0.1}{60} + \frac{[\min(1.1 \times S,1) - S]}{60 \times S} \Biggr) \times 100%</math>

<math>% logs/hour = (S \times A \times 0.005 \times R) \times \left ( \frac{1}{5} \right ) \times \Biggl( \frac{1}{60} + \frac{0.1}{60} + \frac{[\min(1.1 \times S,1) - S]}{60 \times S} \Biggr) \times 100%</math>

<math>% Fishing\ XP/hour = (S \times A \times 0.005 \times R) \times \left ( \frac{1}{3} \right ) \times \Biggl( \frac{0.05}{60} + \frac{[\min(1.1 \times S,1) - S]}{60 \times S} \Biggr) \times 100%</math>

<math>% Woodcutting\ XP/hour = (S \times A \times 0.005 \times R) \times \left ( \frac{1}{5} \right ) \times \Biggl( \frac{1}{60} + \frac{0.05}{60} + \frac{[\min(1.1 \times S,1) - S]}{60 \times S} \Biggr) \times 100%</math>

Players seeking resources from these two skills are always recommended to use the Honed perk, which provides a 12% increased resource gain at maximum rank. In addition, they should use Naturalist 5, Fortune 2 or Naturalist 3, Fortune 3 depending on the success rate of their activity. The percentage of resources gained when using Naturalist, Fortune, and their relevant perk combos is shown in the graphs below, providing the following conclusions:
* For Fishing, Naturalist 5, Fortune 2 provides a higher resource gain than Naturalist 3, Fortune 3 at a success rate of above 30%. As this is not the case for many fish that are caught for resources, the Fortune 3, Naturalist 3 perk is recommended for resource fishing.
* For Woodcutting, Naturalist 5, Fortune 2 provides a higher resource gain than Naturalist 3, Fortune 3 at a success rate of around 9% or higher. As this is almost always the case, the Naturalist 5, Fortune 2 perk is recommended for resource woodcutting.
<tabber>
Fishing={{Gathering perk charts|chart=fish_gain}}
For 5-tick fishing, the Naturalist portion of the resource gain should be multiplied by 0.8.
|-|
Woodcutting={{Gathering perk charts|chart=log_gain}}
</tabber>
Players seeking experience in these two skills are always recommended to use the Furnace (20% gain) and Honed (12% gain) perks. If using an augmentable off-hand weapon, the optimal combo will always be Furnace 4, Naturalist 3 with Wise 4 on the off-hand. However, if using Sana's fyrtorch or the combined Catalyst fragment (for shadow-touched training), the player has to choose between Furnace 4, Naturalist 3 and Furnace 4, Wise 2. The percentage of experience gained from Naturalist and Wise (ignoring the common perk Furnace) is shown in the graphs below, providing the following conclusions:
* For Fishing, Wise 2 will always outperform Naturalist 3, and is thus recommended if using the combined Catalyst fragment.
* For Woodcutting, Naturalist 3 outperforms Wise 2 for experience starting at a success rate of around 24%. This is usually the case for eternal magic trees but not elder trees.

<tabber>
Fishing={{Gathering perk charts|chart=fish_xp_gain}}
For 5-tick fishing, the Naturalist portion of the experience gain should be multiplied by 0.8.
|-|
Woodcutting={{Gathering perk charts|chart=wc_xp_gain}}
Due to the wording of the overgrown idol additional log buff, the resource gaining effects of that buff are also converted to an equivalent experience boost for trees that do not provide resources such as crystal trees and ivy. As such, the Naturalist portion of the experience gain should be multiplied by 25/23 (1.25/1.15).
</tabber>

===Mining===
For Mining, the frequency of resource gains and consequently Naturalist activations can be calculated from the following formulae:

<math>base\ resources/hour = 1{,}500 \times \frac{M \times [d + (c \times C)]}{D}</math>

<math>procs/hour = base\ resources/hour \times 0.005 \times R</math>

where
* M is the product of the multipliers from stamina and the Mining perks Careless and Explosive
* d is the average base damage on non-critical swings (from levels and pickaxe)
* D is the durability of the rock
* c is the critical swing chance
* C is the critical swing damage bonus
*R is the rank of the Naturalist perk

The critical swing chance buff provides equal benefits to experience and resources. The exact (not percentage) increase in resources per proc is given by

<math>resources/proc = \frac{25 \times M \times 0.1 \times C}{D}</math>

By multiplying this by the procs per hour and dividing the result by the base resources per hour, this simplifies to the following formula for percentage gain in both resources and experience.

<math>% gain = \frac{0.0125 \times M \times C \times R}{D} \times 100%</math>

The double ore buff is more complicated since the ores are obtained at relatively consistent intervals instead of being uniformly randomly distributed. Ignoring the possibility of rerolling the same buff for simplicity, this means that the progress to the next ore starts from zero when the buff is rolled, and doing enough damage to mine an additional ore results in a stepwise increase in this buff's effectiveness (ignoring swing damage variation).

<math>resources/proc = 0.25 \times \lfloor \frac{25 \times M \times (d + c \times C)}{D} \rfloor</math>

<math>% gain = 0.00125 \times R \times \lfloor \frac{25 \times M \times (d + c \times C)}{D} \rfloor \times 100%</math>

For completion, the gain from the geode chance buff can also be calculated using a similar method as the double ore buff. Note that the geode chance buff is an additive 10% increase.

<math>geodes/proc = 0.1 \times \lfloor \frac{25 \times M \times (d + c \times C)}{D} \rfloor</math>

Both the exact and percentage gain in geodes per hour result in complicated formulae, so the formula for the exact number is presented as it is not dependent on an additional variable (the unbuffed geode chance).

<math>geodes/hour = 0.75 \times R \times \lfloor \frac{25 \times M \times (d + c \times C)}{D} \rfloor \times \frac{M \times [d + (c \times C)]}{D}</math>

Summing the gain from the above buffs and dividing by the number of buff types (three) gives the overall experience and resource gains. As the overall formula is dependent on multiple variables, the results are instead presented in a table below based on the following reasonably achievable parameters:

* d (average base damage) is 235. A player with level 110 Mining, at least level 90 Strength, a pickaxe of life and death, and a lava titan familiar has an average base damage of 236.5.
* c (critical swing chance) is 40%. A player with level 109+ Mining (30%), the magic golem outfit (5%) and Tagga's corehammer (10%) has a critical swing chance of 45%.
* C (critical swing damage bonus) is 140. This is the case when using Tagga's corehammer with a Mining level of 105 or higher.
* M (multiplier product) is 1. This is a combination of low input mining (90%) and the Careless 5 perk (10% increase). The product is 0.99, which is rounded to 1 for simplicity.
* R (Naturalist rank) is 5.

{| class="wikitable"
|+Average gains in experience and resources
!
! Durability
! Experience gain
! Resource gain
! Geodes per hour
|-
| Concentrated coal deposit
| 500
| 0.583%
| 3.500%
| 10.185
|-
|Red sandstone (Sophanem)
|650
|0.449%
|2.740%
|N/A
|-
|Crystal-flecked sandstone (Meilyr)
|750
|0.389%
|2.264%
|N/A
|-
| Salty crablet<br>Alaea crablet
| 800
| 0.365%
| 2.240%
| N/A
|-
| Banite rock
| 1,700
| 0.172%
| 0.797%
| 0.856
|-
| Porcelain clay rock
| 1,800
| 0.162%
| 0.995%
| N/A
|-
| Platinum rock
| 1,900
| 0.154%
| 0.779%
| N/A
|-
| Animica rocks<br>Seren stone
| 2,000
| 0.146%
| 0.771%
| 0.546<br>N/A (Seren stone)
|-
| Primal rocks
| 3,000
| 0.097%
| 0.514%
| 0.243
|}
As seen from the above table, the gain in both experience and resources from Naturalist is low for Mining. In most cases, the Careless 5, Fortune 2 perk will provide a higher gain in resources than Careless 5, Naturalist 5. The resource gain from Naturalist becomes even less significant when using stone spirits, which are not doubled by Naturalist but doubled by Fortune. For experience, Wise will always beat out Naturalist 5 and is thus recommended over it when the two are in competition, such as when mining for experience with the Explosive perk and Tagga's corehammer.

For unknown reasons, live testing at concentrated coal deposits has shown that the rate of obtaining geodes is substantially above what would be expected both with and without the Naturalist perk. As such, the actual geode gain may be higher than the values calculated above.

==Sources==
{{PerkCreation|Naturalist}}

===Suggested gizmos===
{{Perk suggestions header}}
{{Perk suggestion
|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Simple
|gizmo = tool
|perks = Naturalist[5],Scraps
|level = 120
|potion = extreme
}}
{{Perk suggestion
|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut
|gizmo = tool
|perks = Naturalist[5],Careless[5]
|potion = extreme
|comment = 
}}
{{Perk suggestion
|Vintage|Vintage|Vintage|Vintage|Vintage|Offcut|Offcut|Offcut|Offcut
|gizmo = tool
|perks = Naturalist[3],Furnace[4]
|potion = extreme
}}
{{Perk suggestion
|Vintage|Vintage|Vintage|Vintage|Vintage|Vintage|Offcut|Offcut|Offcut
|gizmo = tool
|perks = Naturalist[2],Furnace[4]
|potion = extreme
}}
{{Perk suggestion
|Timeworn|Timeworn|Timeworn|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut
|gizmo = tool
|perks = Naturalist[4-5],Fortune[2]
|level = 120
|potion = extreme
|comment = 4.64% chance for Naturalist 5 and Fortune 2.
}}
{{Perk suggestion
|Timeworn|Timeworn|Timeworn|Timeworn|Timeworn|Offcut|Offcut|Offcut|Offcut
|gizmo = tool
|perks = Naturalist[2-3],Fortune[2-3]
|potion = extreme
|comment = 6.32% chance of Fortune 3, Naturalist 3.
}}
{{Perk suggestion
|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Zamorak|Zamorak|Zamorak
|gizmo = tool
|perks = Naturalist[4-5],Imp Souled[2]
|level = 120
|potion = extreme
|comment = 7.48% chance of Naturalist 5 Imp Souled 2.
}}
{{Perk suggestion
|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Historic|Historic|Historic
|gizmo = tool
|perks = Naturalist[4-5],Imp Souled[2]
|level = 120
|potion = extreme
|comment = 4.190% chance for Naturalist 5 Imp Souled 2.
}}
{{Perk suggestion
|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut|Timeworn|Timeworn
|gizmo = tool
|perks = Naturalist[5],Prosper
|level = 110
|comment = The highest chance is at level 110-111.
}}
{{Perk suggestion
|Manufactured|Manufactured|Manufactured|Offcut|Offcut|Offcut|Offcut|Offcut|Offcut
|gizmo = tool
|perks = Naturalist[4-5],Explosive
|level = 118
|potion = extreme
}}
{{Perk suggestion
|Offcut|Offcut|Offcut|Offcut|Offcut
|gizmo = tool
|perks = Naturalist[5]
|level = 120
|potion = extreme
}}
{{Perk suggestions footer}}

==Transcript==
{{Hastranscript}}

==Update history==
{{UH|
* {{UL|type=patch|update=Summer Patches - This Week In RuneScape|date=7 July 2025}}
** The Naturalist perk no longer overrides an existing Star Sprite mining buff.

* {{UL|type=patch|update=Weapon Improvements & Necromancy Soundtrack - This Week In RuneScape|date=27 May 2025}}
** The Naturalist, Charitable and Confused perks trigger properly when using the Sign of the porter.

* {{UL|type=update|update=Augmented Runecrafting & Thieving launches today! - This Week In RuneScape|date=12 May 2025}}
** Added to game.
}}

{{Perks}}
