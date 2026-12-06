# Ability damage

Bron: https://runescape.wiki/w/Ability_damage (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37328063 · 2026-12-06
Categorieën: Mechanics

{{external|os=Damage per second (disambiguation)}}
In combat, ability damage is a number based on the player's skills, weapons, and armour, which is used to determine how strongly they can hit. Ability damage can be boosted by several items and effects. Ability damage can be viewed in the abilities tab of offensive stats, under the loadout tab of the worn equipment interface.

Abilities use the player's ability damage to determine their minimum and maximum hit. In general, the damage is multiplied by a particular number that is stated on the interface. For example, the maximum hit of Rend is 1.65 times the ability damage, and its minimum hit is 1.35 times the ability damage. Actual damage dealt with each hit is random between these values, and is distributed uniformly.

After this, other effects can increase the damage an ability does.

Ability damage is also referred to as base damage to more clearly distinct it from the damage the player's abilities do.

==Calculating ability damage==
For all combat styles, the player's ability damage, <math>\text{AD}</math>, is calculated using the following
:<math>
\text{AD} = 
\begin{cases}
    \text{AD}_\text{mh} + \text{AD}_\text{oh} & \text{if dual wielding}\\
    \text{AD}_\text{2h} & \text{if using a two-handed weapon}\\
\end{cases}
</math>

where
*<math>\text{AD}_\text{mh}</math> is the contribution from using a main hand weapon
*<math>\text{AD}_\text{oh}</math> is the contribution from using an off-hand weapon
*<math>\text{AD}_\text{2h}</math> is the contribution from using a two-handed weapon

In all cases, the player's weapon(s), combat style level, and combat style equipment bonuses from equipped gear contribute to the player's final ability damage.
In addition, there is an extra factor that contributes to the player's ability damage for magic and ranged. 
* For Magic, it is the spell tier that corresponds to the player's chosen spell.
*For Ranged, it is the ammunition tier that corresponds to the player's equipped ammunition.

Below, the level bonus formula is <math>f(level) = \frac{145 \times \text{ln} \left ( 1 + 0.6 \times \frac{level}{145} \right )}{\text{ln}(1.6)}</math>
{{Calculator:Combat/Ability Damage}}

<tabber>
Magic=
For Magic, the ability damage values are calculated in the following way

:<math>\text{AD}_\text{mh} = \lfloor 2.5 \cdot f(M) \rfloor + \lfloor 9.6 \cdot \text{min}(t_\text{mh},s) + b \rfloor</math>
:<math>\text{AD}_\text{oh} = \lfloor 0.5 \cdot \left(\lfloor 2.5 \cdot f(M) \rfloor + \lfloor 9.6 \cdot \text{min}(t_\text{oh},s) + b \rfloor\right) \rfloor</math>
:<math>\text{AD}_\text{2h} = \lfloor 2.5 \cdot f(M) \rfloor + \lfloor 1.25 \cdot f(M) \rfloor  + \lfloor 14.4 \cdot \text{min}(t_\text{2h},s) + 1.5 \cdot b \rfloor</math>

where
*<math>M</math> is the player's level in Magic, including boosts
*<math>t_\text{mh}</math> is the tier of the player's main hand weapon
*<math>t_\text{oh}</math> is the tier of the player's off-hand weapon
*<math>t_\text{2h}</math> is the tier of the player's two handed weapon
*<math>s</math> is the tier of the player's spell
*<math>b</math> is the sum of all the player's Magic bonuses (e.g. from armour and jewellery)
|-|
Melee=
For Melee, the ability damage values are calculated in the following way

:<math>\text{AD}_\text{mh} = \lfloor 2.5 \cdot f(S) \rfloor + \lfloor 9.6 \cdot \text{min}(t_\text{mh},S) + b \rfloor</math>
:<math>\text{AD}_\text{oh} = \lfloor 0.5 \cdot \left(\lfloor 2.5 \cdot f(S) \rfloor + \lfloor 9.6 \cdot \text{min}(t_\text{oh},S) + b \rfloor\right) \rfloor</math>
:<math>\text{AD}_\text{2h} = \lfloor 2.5 \cdot f(S) \rfloor + \lfloor 1.25 \cdot f(S) \rfloor  + \lfloor 14.4 \cdot\text{min}(t_\text{2h},S) + 1.5 \cdot b \rfloor</math>

where
*<math>S</math> is the player's level in Strength, including boosts
*<math>t_\text{mh}</math> is the tier of the player's main hand weapon
*<math>t_\text{oh}</math> is the tier of the player's off-hand weapon
*<math>t_\text{2h}</math> is the tier of the player's two handed weapon
*<math>b</math> is the sum of all the player's Strength bonuses (e.g. from armour and jewellery)
|-|
Ranged=
For Ranged, the ability damage values are calculated in the following way

:<math>\text{AD}_\text{mh} = \lfloor 2.5 \cdot f(R) \rfloor + \lfloor 9.6 \cdot \text{min}(t_\text{mh},a) + b \rfloor</math>
:<math>\text{AD}_\text{oh} = \lfloor 0.5 \cdot \left(\lfloor 2.5 \cdot f(R) \rfloor + \lfloor 9.6 \cdot \text{min}(t_\text{oh},a) + b \rfloor\right) \rfloor</math>
:<math>\text{AD}_\text{2h} = \lfloor 2.5 \cdot f(R) \rfloor + \lfloor 1.25 \cdot f(R) \rfloor  + \lfloor 14.4 \cdot \text{min}(t_\text{2h},a) + 1.5 \cdot b \rfloor</math>

where
*<math>R</math> is the player's level in Ranged, including boosts
*<math>t_\text{mh}</math> is the tier of the player's main hand weapon
*<math>t_\text{oh}</math> is the tier of the player's off-hand weapon
*<math>t_\text{2h}</math> is the tier of the player's two handed weapon
*<math>a</math> is the tier of the player's ammunition
*<math>b</math> is the sum of all the player's Ranged bonuses (e.g. from armour and jewellery)

Note that for the case of ranged weapons that do not use ammo, such as thrown weapons and chargebows when no arrows are equipped, <math>a</math> takes the value of the tier of the weapon.
|-|
Necromancy=
For Necromancy, the ability damage values are calculated in the following way

:<math>\text{AD}_\text{mh} = \lfloor 2.5 \cdot f(N) \rfloor + \lfloor 9.6 \cdot t_\text{mh} + b \rfloor</math>
:<math>\text{AD}_\text{oh} = \lfloor 0.5 \cdot \left(\lfloor 2.5 \cdot f(N) \rfloor + \lfloor 9.6 \cdot t_\text{oh} + b \rfloor\right) \rfloor</math>

where
*<math>N</math> is the player's level in Necromancy, including boosts
*<math>t_\text{mh}</math> is the tier of the player's main hand weapon
*<math>t_\text{oh}</math> is the tier of the player's off-hand weapon
*<math>b</math> is the sum of all the player's Necromancy bonuses (e.g. from armour and jewellery)
</tabber>

==Boosting ability damage==
{{Incomplete}}
The order in which the effects are listed below is the order in which they apply unless stated otherwise.

===Base ability damage modifications===
These buffs apply to the ability damage ranges listed above. They are visible in the loadout tab in-game. The base ability damage is used to calculate everything that scales off ability damage; this includes (but is not limited to) abilities, weapon poison, Crackling and Aftershock, and god book procs. For conjured spirits, their base ability damage is decided when they are conjured, increasing or decreasing this number as they are spawned does not cause their initial value to change.

The following effects are added together before being multiplied by the ability damage:
* Equilibrium perk
* Eruptive perk

===Hit chance===
The following effects affect a pseudo ability damage stat that is not visible to the player:
* Scaling to hit chance

===Invisible ability damage buffs===
These base damage modifiers are invisible to the player (i.e. they are not in the loadout tab). They only affect certain damage types, usually abilities of the corresponding style. All buffs in this section stack multiplicatively with each other in unknown order.
<tabber>
Magic=
* Inquisitor staff
* Scripture of Amascut
* Crumble Undead
|-|

Melee=
* Terrasaur maul
* Chaos Roar
* Keris
* Scripture of Amascut

|-|
Ranged=
* Hexhunter bow
* Icy Precision (Wen arrows)
* Scripture of Amascut

|-|
Necromancy=
The buffs in this section do not affect conjured spirit damage.
* Scripture of Amascut
</tabber>

===Ability specific effects===
Here effects happen that are unique to their abilities. The order of these effects is unknown.
<tabber>
Magic=
* Apply Essence Corruption's one stack effect
* Apply Conflagrate
* Apply Song of Destruction two-item set effect
* Apply Kerapac's wrist wraps' passive effect
|-|

Melee=
* Apply ability effects:
** Punish's 2.5 times damage multiplier, etc.
* Damage is split into a fixed and variable component
|-|
Ranged=
* (none)
|-|
Necromancy=
* Apply ability effects:
** Omni guard's 2 times damage modifier, Living Death's 1.5 times damage modifier, etc.
* Damage is split into a fixed and variable component
</tabber>

===Style specific buffs===
Here, on-hit effects start. These do not affect damage over time abilities or conjured spirits.
<tabber>
Magic=
* Gemstone armour effect
|-|

Melee=
* Gemstone armour effect
|-|

Ranged=
* Bane ammunition (original)
* Jas dragonbane and demonbane arrows
* Ful arrows
* Enchanted bolts' effects
* Sirenic armour set effect (if no bolt proc)
* Gemstone armour effect (if no bolt proc and no Sirenic armour set proc)
* Pernix quiver effect

|-|
Necromancy=
* Gemstone armour effect
</tabber>

===Precise===
The damage boost of the following is applied:
* Precise perk

===Additive buffs===
The following buffs are added together before being multiplied by the player's damage:
* Stone of Jas
* Void knight equipment buff
* Draconic fruit
* Berserker necklace
* Flamebound Rival damage boost from Ek-ZekKil
* Dominion marker buff
* Gloves of passage on-hit buff
* Ruby Aurora
* Warped gorajan trailblazer outfit
* Gravitate
* Scripture of Ful
* Desperado
* Am-hej

===Multiplicative damage buffs (PvM and PvP)===
These buffs all stack multiplicatively. They work both against monsters and in PvP scenarios.
<tabber>
Magic=
* Prayer
* Sunshine
* Blood Tithe (Exsanguinate stacks)

|-|
Melee=
* Prayer
* Berserk
* Zaros godsword's special attack
* Dragon battleaxe's special attack

|-|
Ranged=
* Prayer
* Death's Swiftness

|-|
Necromancy=
* Prayer
</tabber>
These effects apply to all again:
* Revenge
* Attuned crystal weapons
* Spendthrift perk
* Ruthless perk

===Multiplicative damage buffs (PvM only)===
All these buffs stack multiplicatively. These buffs do not work in PvP scenarios.
<tabber>
Magic=
* Spellcaster gloves

|-|
Melee=
* Goliath gloves
* Tuned Bane equipment

|-|
Ranged=
* (none)
|-|
Necromancy=
* (none)
</tabber>

The following buffs apply to all styles again:
* Slayer helmet
* Fort Forinthry Guardhouse task
* Fort Forinthry Guardhouse low health buff
* Genocidal perk
* Salve amulet
* Elder God Wars Dungeon Kree'arra buff
* Perfect juju dungeoneering potion
* Ripper claws
* Ripper demon familiar
* Bonus damage is added: Frostblades, Am-zi, searing Winds, and crimson Salvo

===Core===
* Damage is rolled
* Berserker's Fury (if not using Dharok's armour)
* Dharok's armour
* Damage is stored for the purpose of the passive effect of the Bow of the Last Guardian
* Critical strike damage is rolled
* Bloat damage is stored

===On-NPC===
These buffs apply on the tick that the hit lands on the NPC. These buffs have to be active on the tick that the hit lands, not on the tick that the attack gets cast. These buffs once again apply to 'all'-class damage. Several of these effects still need to be checked for what exactly they apply to, e.g. Mahjarrat aura did not apply to conjured spirits but Haunted and Vulnerability do.

* Haunted bonus damage is stored
* Vulnerability/Enfeeble/Curse
* Gloves of passage bleed buff
* Infernal Puzzle Box
* Croesus Deathspores, set effect of Cryptbloom armour
* Guardian's Triumph Edict
* Undead Slayer perk
* Undead Slayer (ability)
* Dragon Slayer perk
* Dragon Slayer (ability)
* Demon Slayer perk
* Demon Slayer (ability)
* vampyre Slayer (ability)
* Havensilver weapons
* NopeNopeNope perk
* Ghost hunter equipment
* Vanquish, the weapon from May's Quest Caravan
* Berserker auras
* Damage-increasing scrimshaws
* Stored Haunted damage is added
* Essence Corruption 25 stack bonus
* Necklace of Salamancy
* Balance of Power Edict
* Telos red beam
* Telos black beam

After all of the above steps are performed, the damage is dealt to the monster.

The following buffs also apply on-NPC but in an unknown order:
* Anachronia Slayer Lodge damage buff

===Unknown modifiers===
It is unknown when these buffs are applied:
* King Black Dragon Wilderness entrance buff
* Demon slayer equipment
* Verac the Defiled's equipment
* Fire damage bonus against glacors
* Ancient magicks' boost against muspahs
* Darklight damage buff against demons
* Brine sabre and brackish blade
* TokKul-Zo
* Balmung
* Fremennik sea boots
* Kethsi ring
* Ferocious ring
* Zamorak's inner chaos
* Zamorak's sword of edicts
* Zamorak's choke stacks
* Raksha's Inner Power
* Flanking perk

==Update history==
{{UH|
* {{UL|type=update|update=Patch Notes: Part 1 - Combat Style Modernisation|date=2 March 2026}}
** Damage per level scaling has been altered, giving earlier levels a larger effect and later levels a smaller effect, until reaching level 145 (level 120 + potion boosts) where the effect is the same as before:
*** Prior scaling: damage {{=}} 2.5 × level
*** New scaling: damage {{=}} 2.5 × 145 × ln(1 + 0.6 × level/145)/ln(1.6)

* {{UL|type=patch|update=Patch Notes (17 October 2016)|date=17 October 2016}}
** Ability damage for level 1 ranged weapons has been increased.

* {{UL|type=hotfix|update=Patch Notes (22 October 2013)|date=22 October 2013}}
** Corrected the off-hand Mage damage calculation to prevent Air Bolt from being the most powerful Magic spell.

* {{UL|type=update|update=Evolution of Combat: Now Live!|date=20 November 2013}}
** Abilities and ability damage introduced.
}}

{{Combat articles}}
