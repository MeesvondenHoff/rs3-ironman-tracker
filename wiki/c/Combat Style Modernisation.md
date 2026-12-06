# Combat Style Modernisation

Bron: https://runescape.wiki/w/Combat_Style_Modernisation (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37321403 · 2026-12-03
Categorieën: update overviews

{{toc|right}}
The 2026 combat style modernisation update was released on 2 March 2026. The update brought significant changes to the abilities available to melee, magic, and ranged. The update was tested and iterated on with multiple updates to the Combat Styles Improvement beta.

The primary goals of the update were:{{CiteNews|author=The Runescape Team|url={{fullurl:Update:Combat_Styles_Improvements_-_Beta_Update#The_Vision}}|title=Combat Styles Improvements - Beta Update|newsdate=30 January 2026}}
* Modernise each other style to the bar set by Necromancy
* Give each style a clear, individual identity
* Reduce new-player complexity and keybind bloat, by reducing the number of abilities and making the remaining ones more impactful
* Improve progression of ability unlocks

Updates to the project were announced in the following newsposts:
* 30 March 2026: Update:Blooming Burrow Returns! - adjustment to Asphyxiate and Wild Magic
* 16 March 2026: Update:DailyScape Overhaul & Free Runemetrics for Members - patches, including equipment life point bonuses changes
* 9 March 2026: Update:Combat Style Refinements & March Marketplace Drop - patches, including equipment damage bonuses changes
* 2 March 2026: Update:March's Month Ahead & Combat Style Modernisation - launch update
** Update:Patch Notes: Part 1 - Combat Style Modernisation and Update:Patch Notes: Part 2 - Combat Style Modernisation - update patch notes
* Beta updates:
** 18 February 2026: Update:Combat Styles Improvements - Beta Update 4 - final beta update
** 13 February 2026: Update:Combat Styles Improvements - Beta Update 3
** 6 February 2026: Update:Combat Styles Improvements - Beta Update 2
** 30 January 2026: Update:combat Styles Improvements - Beta Update
** 16 December 2025: Update:combat Styles Improvements - Ranged Beta - beta launch

==All styles==
The following changes were applied to the original three combat styles:
* Attack, Strength, Ranged, Magic skills maximum levels increased to 120.
* Damage per level scaling (i.e. the base damage from Strength, Ranged, Magic, and Necromancy levels) was adjusted, giving more damage to earlier levels and less damage at later levels. The total damage resulting from level 145 (level 120 + potion boosts) remained the same.
** The prior formula was <math>damage = 2.5 \times level</math>
** The new formula is <math>damage = \frac{145 \times 2.5 \times \text{ln} \left ( 1 + 0.6 \times \frac{level}{145} \right )}{\text{ln}(1.6)}</math> (where ln is the natural logarithm)
{{Chart data|ModernisationChart|main}}
* All styles received a strong basic attack ability, analogous to the Necromancy basic attack
* The 'threshold' ability type was removed from the three styles. Abilities with adrenaline costs can be used as soon as the player has enough adrenaline.
** Some Defence and Constitution abilities remained as threshold abilities.
* Abilities that are not basic or ultimate abilities were divided up into 2 groups: 'enhanced' abilities that don't generate adrenaline (usually consume it), and 'utility' abilities (such as Surge).
* The ability book interfaces now divide up abilities into the four groups (basic, enhanced (or threshold), ultimate, utility)
* Ultimate abilities remain, but they do not always require 100% adrenaline.
* Basic abilities now generate 9% adrenaline by default (increased from 8%), though some can generate more.
* Like Necromancy, a distinction is made between 'basic abilities' (generate adrenaline) and 'basic attack' (generate adrenaline, automatically used if no other ability is selected).
* Most combat auras were disabled. This was the first part of the aura removal project.
** The following auras were disabled: Berserker aura, Reckless aura, Maniacal aura, Brawler aura, Runic accuracy aura, Sharpshooter aura, Dark magic aura, Regeneration aura, Equilibrium aura, Aegis aura, Mahjarrat aura, Inspiration aura, Invigorate aura, Knock-out aura, Ancestor spirits aura
* All 'lesser' abilities were removed - the default basic attack and a new ability unlock order meant these were no longer necessary.
* All threshold-stuns (Forceful Backhand, Deep Impact, Tight Bindings) and movement-stuns (Kick, Stomp, Shock, Horror, Demoralise, Rout) were removed.
** Basic stuns remain, and unlock a second charge allowing the player to use them twice before needing to wait for the cooldown (similar to Double Surge).
** Basic stuns can have knockback toggled on or off via the right-click Choose Option if Scare Tactics has been read.
* Removed the scaling factor from food based on the player's Constitution level.
* The adrenaline cost from eating food was reduced from 10% to 3%.
* Magic and Ranged attacks now always have a chance to consume runes/ammunition, rather than just when special effects were active (15% for most spells/ammo)
* All weapons (of all styles) were unified to a 3-tick attack speed, and thus the speed was removed from tooltips - the overall ability damage of weapons is the same.
** Weapon damage values in the tooltip were not adjusted to compensate.
* Equipment damage values were re-aligned with the equipment's tier over all equipment in all slots
** Most armour (head/body/legs/gloves/boots) bonuses were generally reduced slightly, usually by less than 1 point
** High level armour (primarly tier 92+) that had artificially higher bonuses lost the extra bonuses, which was a significant reduction
** Most pocket, amulet, and ring slot bonuses were generally increased
*** However, the Essence of Finality amulet in particular was reduced slightly
** This change also applied to necromancy armour (and necromancy bonuses on hybrid/all class equipment)
* Tank armour had the life points and damage reduction re-aligned with the item's tier. This only applied to head, body, legs, gloves, and boots slot items, and shield.
** This primarily affected armour where the equipment tier did not match the wear requirements, like low level items (e.g. wizard robe skirt), upgraded crafted items (e.g. rune platebody + 3), and some older Treasure Hunter rewards (e.g. starfury chestplate).
** Lower level items tended to have a slight increase in life points (e.g. wizard robe skirt went from 0 life points to 75 life points), while most higher level items had a reduction (e.g. primal platebody + 5 went from 1485 life points to 1350 life points).
* Stalled abilities are no longer cleared by Surge, Escape, Runic Charge, and former-sigil abilities.
* Surge and Escape no longer share cooldowns, except in PvP scenarios.

===Legacy/Classic mode===
Legacy Mode remained available, but was significantly altered and renamed Classic Mode. Classic Mode locks the player into always only using the basic attack (i.e. Attack (ability), Magic (ability), Ranged (ability), or Necromancy (ability)). The previous Legacy Mode damage range and buff was removed.

Despite not being able to select the 'Abilities' tab in Loadout, basic attacks in Classic Mode continue to use ability damage. Attacks always occur every 3 ticks (due to the weapon speed unification and/or by using the basic attack abilities), and use the full ability damage - dual-wielded weapons alternate which weapon is used in the animation, but this is purely visual and the full ability damage is used for both weapons.

Adrenaline is still replaced by Special Attack Energy in Classic Mode, which continues to generate at 10% every 30 seconds. (While technically the basic attack abilities are being used, the player does not generate special attack energy from them.)

==Style changes summary==
===Abilities added===
{| class="wikitable"
!Melee
!Ranged
!Magic
|-
|
* {{Ability link|Attack (ability)|txt=Attack}}
* {{Ability link|Adaptive Strike}}
* {{ability link|Rend}}
* {{ability link|Dismember}}
* {{ability link|Slaughter}}
* {{ability link|Massacre}}
|
* {{ability link|Ranged (ability)|txt=Ranged}}
* {{ability link|Galeshot}}
* {{ability link|Imbue: Shadows|pic=Imbue- Shadows}}
|
* {{ability link|Magic (ability)|txt=Magic}}
* {{ability link|Runic Charge}}
|}

===Abilities removed===
This update removed the following abilities because they were "underused, redundant, or confusing". The goal of this change was that each ability should serve a clear role, and be readable, meaningful and simpler to understand for newer players.
{| class="wikitable"
!Melee
!Ranged
!Magic
|-
|
* {{Ability link|Balanced Strike}}
* {{Ability link|Blood Tendrils}}
* {{Ability link|Cleave}}
* {{Ability link|Decimate}}
* {{Ability link|Destroy}}
* {{Ability link|Forceful Backhand}}
* {{Ability link|Kick}}
* {{Ability link|Sever}}
* {{Ability link|Slice}}
* {{Ability link|Stomp (ability)|txt=Stomp}}
* {{Ability link|Smash}}
* {{Ability link|Lesser Havoc}}
* {{Ability link|Lesser Smash}}
* {{Ability link|Lesser Sever}}
* {{Ability link|Lesser Dismember}}
|
* {{Ability link|Tight Bindings}}
* {{Ability link|Greater Dazing Shot}}
* {{Ability link|Dazing Shot}}
* {{Ability link|Demoralise}}
* {{Ability link|Rout}}
* {{Ability link|Needle Strike}}
* {{Ability link|Fragmentation Shot}}
* {{Ability link|Salt the Wound}}
* {{Ability link|Unload}}
* {{Ability link|Incendiary Shot}}
* {{Ability link|Lesser Snipe}}
* {{Ability link|Lesser Dazing Shot}}
* {{Ability link|Lesser Needle Strike}}
* {{Ability link|Lesser Fragmentation Shot}}
|
* {{Ability link|Detonate}}
* {{Ability link|Wrack}}
* {{Ability link|Wrack and Ruin}}
* {{Ability link|Metamorphosis}}
* {{Ability link|Deep Impact}}
* {{Ability link|Shock}}
* {{Ability link|Horror}}
* {{Ability link|Lesser Dragon Breath}}
* {{Ability link|Lesser Sonic Wave}}
* {{Ability link|Lesser Concentrated Blast}}
* {{Ability link|Lesser Combust}}
|}

===Auras disabled===
This update disabled the following combat auras (notably sparing Vampyrism aura and Penance aura), because much of the power previously granted through auras was now integrated directly into the core combat kits, as all the core combat skills scaled to level 120 rather than the previous limit of 99.
{| class="wikitable"
!All styles
!Melee
!Ranged
!Magic
|-
|
* {{plink|Ancestor spirits aura}}
* {{plink|Dark magic aura}}
* {{plink|Regeneration aura}}
* {{plink|Aegis aura}}
* {{plink|Mahjarrat aura}}
* {{plink|Inspiration aura}}
* {{plink|Equilibrium aura}}
* {{plink|Invigorate aura}}
|
* {{plink|Knock-out aura}}
* {{plink|Brawler aura}}
* {{plink|Berserker aura}}
|
* {{plink|Sharpshooter aura}}
* {{plink|Reckless aura}}
|
* {{plink|Runic accuracy aura}}
* {{plink|Maniacal aura}}
|}
Most of these disabled auras were later removed in the Aura Overhaul on 13 April 2026.

==Melee details==
===Identity and mechanics===

Melee's style identity is primarily focused on strong burst damage, and bleed synergy. Melee utilises 'on next attack' and 'on kill' triggers. Melee has the most variance between weapons, with available abilities varying between two-handed and dual-wielding weapons.

Melee gains a new mechanic in Bloodlust. Most basic abilities generate Bloodlust stacks, and several adrenaline-consuming abilities can be empowered by also consuming stacks. For example, the damage range of Assault is increased from 130-150% to 170-190% if it consumes 4 Bloodlust stacks. The maximum number of stacks is 4, except during Berserk which increases it to 8.

Additionally, the Strength ability book was removed, moving all abilities to require an Attack level and to be displayed in one list.

===Abilities added===
{| class="wikitable sticky-header align-center-2 align-center-3 align-center-4"
! Ability
! Requirement
! Type
! Adrenaline
! Effect
|-
| {{Ability link|Attack (ability)|txt=Attack}}
| {{sc|attack|0}}
| Basic attack
| +9%
| Your basic melee attack. Automatically used when no other abilities are selected (full manual can toggle off automatic use).
* 110-130% melee ability damage
* Generate 1 Bloodlust stack
* No cooldown (other than global cooldown)
|-
| {{Ability link|Adaptive Strike}}
| {{sc|attack|7}}
| Basic ability
| +12%
| Effect varies with wielded weapons
* Generate 1 Bloodlust stack
* {{ticks|9}} cooldown
;Two-handed
* 120-140% melee ability damage
* Hits enemies in a cone in front of you

;Dual-wielding
* 2 hits of 60-75% melee ability damage

;Main-hand only
* 120-140% melee ability damage
|-
| {{ability link|Rend}}
| {{sc|attack|18}}
| Basic ability
| +9%
| Additional Bloodlust generation
* 135-165% melee ability damage
* Generate 2 Bloodlust stacks
* {{ticks|17}} cooldown
|-
| {{ability link|Dismember}}<br>(first cast)
| {{sc|attack|50}}
| Enhanced ability
| ±0%
| A multi-cast bleed.
* 8 hits of 25-35% melee ability damage every {{ticks|2}} (bleed)
* Heals user for 4% of damage dealt
* Enables second cast for {{ticks|40}}
* {{ticks|40}} cooldown (applies if you use all of your available casts)
|-
| {{ability link|Slaughter}}<br>(Dismember second cast)
| {{sc|attack|60}}
| Enhanced ability
| -25%
| A multi-cast bleed.
* 6 hits of 80-100% melee ability damage every {{ticks|3}} (bleed)
* Heals user for 6% of damage dealt
* Enables third cast for {{ticks|40}}
|-
| {{ability link|Massacre}}<br>(Dismember third cast)
| {{sc|attack|75}}
| Enhanced ability
| -25%
| A multi-cast bleed.
* 110-130% melee ability damage
* Followed by 6 hits of 100% melee ability damage every {{ticks|4}} (bleed)
* Heals user for 12% of damage dealt
|}

===Abilities changed===
{| class="wikitable sticky-header"
! width=140|Ability
! New effect
! Changes
|-
| {{ability link|Assault}}
| 
* Requires level 3 Attack
* Costs 25% adrenaline
* 4 hits of 130-150% melee ability damage every {{ticks|2}} (channelled)
* Bloodlust: consumes 4 Bloodlust stacks, deals 170-190% per hit instead
* Movement does not interrupt the ability, as long as you remain in range
* {{ticks|10}} cooldown
|
* Requirement changed from 55 Strength to 3 Attack
* Damage increased from 125-155%
* Bloodlust effect added
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Cooldown reduced from {{ticks|50}}
|-
| {{ability link|Overpower}}
| 
* Requires level 15 Attack
* Costs 60% adrenaline
* 520-570% melee ability damage
* With igneous Kal-Ket/Kal-Zuk: 2 hits of 280-340% melee ability damage instead
* {{ticks|50}} cooldown
| 
* Requirement increased from 2 to 15 Attack
* Adrenaline cost reduced to 60% (no longer requires igneous cape)
* Damage increased from 270-330%
* Igneous version damage increased from 270-330%, no longer equal to non-igneous damage
|-
| {{ability link|Fury}}
| 
* Requires level 21 Attack
* 110-130% melee ability damage
* Next melee attack has +25% critical strike chance
* Generates 1 Bloodlust stack
* Generates 9% adrenaline
* {{ticks|25}} cooldown
| 
* Requirement changed from 24 Strength to 21 Attack
* Bloodlust generation added
|-
| {{ability link|Greater Fury}}
| 
* Requires level 21 Attack
* 120-140% melee ability damage
* Next melee attack is a guaranteed critical strike
* Generates 1 Bloodlust stack
* Generates 9% adrenaline
* {{ticks|25}} cooldown
|
* Requirement changed from 24 Strength to 21 Attack
* Bloodlust generation added
|-
| {{ability link|Backhand}}
| 
* Requires level 31 Attack
** Second charge unlocked at level 70 Attack
* 95-105% melee ability damage
* Stuns and binds target for {{ticks|3}}
* Generates 1 Bloodlust stack
* Generates 9% adrenaline
* {{ticks|25}} cooldown
| 
* Requirement increased from 0 Attack to 31 Attack
* Second charge added.
* Stun and bind duration increased from {{ticks|2}}
* Bloodlust generation added
|-
| {{ability link|Hurricane}}
| 
* Requires level 37 Attack
* Requires two-handed weapon
* Costs 25% adrenaline
* 2 hits:
** 135-165% melee ability damage
** 155-185% melee ability damage to target and up to 9 surrounding enemies
* Reduces cooldown of Hurricane by {{ticks|5}} per enemy hit
* Bloodlust: consumes 4 Bloodlust stacks to deal a third hit of 75-95% melee ability damage to target and up to 9 surrounding enemies
* {{ticks|34}} cooldown
| 
* Requirement reduced from 55 Attack to 37 Attack
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Damage increased from 120-150%, 135-165%
* Self-cooldown reduction effect added
* Bloodlust effect added
|-
| {{ability link|Flurry}}
| 
* Requires level 45 Attack
* Requires dual-wielded weapon
* Costs 25% adrenaline
* 8 hits of 60-70% melee ability damage every {{ticks|1}}, to target and up to 8 surrounding enemies (channelled)
* Stuns and binds main target for {{ticks|6}}
* Bloodlust: consumes 4 Bloodlust stacks to 1% increased damage per 1% maximum life points the target is missing (up to 65%)
* Movement does not interrupt the ability, as long as you remain in range
* {{ticks|34}} cooldown
| 
* Requirement increased from 37 Attack to 45 Attack
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Damage increased from 30-35% per hit
* Stun and bind added
* Bloodlust effect added
|-
| {{ability link|Greater Flurry}}
| 
* Requires level 45 Attack
* Requires dual-wielded weapon
* Costs 25% adrenaline
* 8 hits of 60-70 % melee ability damage every {{ticks|1}}, to target and up to 8 surrounding enemies (channelled)
* Stuns and binds main target for {{ticks|6}}
* Each attack increases the duration of Berserk, if active, by {{ticks|1}}
* Bloodlust: consumes 4 Bloodlust stacks to 1% increased damage per 1% maximum life points the target is missing (up to 65%)
* Movement does not interrupt the ability, as long as you remain in range
* {{ticks|34}} cooldown
| 
* Requirement increased from 37 Attack to 45 Attack
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Damage increased from 50-60% per hit (greater version now deals the same damage as non-greater)
* Stun and bind added
* Now extends the duration of active Berserk, instead of reducing the cooldown of Berserk
* Bloodlust effect added
|-
| {{ability link|Punish}}
| 
* Requires level 60 Attack
* 110-130% melee ability damage
* Deals 2.5× damage if the target's life points are below 50%
* Generates 1 Bloodlust stack
* Generates 9% adrenaline
* {{ticks|40}} cooldown
|
* Requirement changed from 8 Strength to 60 Attack
* Damage increased from 75-95%
* Bloodlust generation added
|-
| {{ability link|Barge}}
| 
* Requires level 65 Attack
* Move 10 tiles towards the target
* 75-95% melee ability damage
* Clears user's Bound debuff
* Binds target for {{ticks|11}}
* Generates 1 Bloodlust stack
* Generates 9% adrenaline
* {{ticks|34}} cooldown
| 
* Requirement increased from 30 Attack to 65 Attack
* Bloodlust generation added
|-
| {{ability link|Greater Barge}}
| 
* Requires level 65 Attack
* Move 10 tiles towards the target
* 75-95% melee ability damage
* Clears user's Bound debuff
* Binds target for {{ticks|11}}
* Deals an additional 5-7% melee ability damage for every {{ticks|1}} since your last attack (up to {{ticks|10}})
* If at least {{ticks|8}} have elapsed since your last attack, your next channelled attack within {{ticks|10}} is dealt as damage-over-time.
* Generates 1 Bloodlust stack
* Generates 9% adrenaline
* {{ticks|34}} cooldown
| 
* Requirement increased from 30 Attack to 65 Attack
* Bloodlust generation added
|-
| {{ability link|Pulverise}}
| 
* Requires level 71 Attack
* Requires dual-wielded weapon
* Costs 60% adrenaline (ultimate ability)
* 300-340% melee ability damage
* Applies Pulverised to the target for {{ticks|50}}
** Pulverised: Reduces damage dealt by 25%
* On killing blow: generate 50% adrenaline
* {{ticks|100}} cooldown
| 
* Requirement changed from 81 Strength to 71 Attack
* Damage increased from 270-330%
* Adrenaline cost reduced to 60% (Ek-ZekKil no longer required)
|-
| {{ability link|Berserk}}
| 
* Requires level 76 Attack
* Adds a self-buff for {{ticks|33}}:
** Costs 100% adrenaline (ultimate ability)
** Melee attacks deal 1.75× damage
** User takes 1.25× damage
** Maximum Bloodlust stacks increased by 4
** Generates 4 Bloodlust stacks
** Cooldown of Overpower reduced to {{ticks|15}} (does not reset cooldown)
** Basic attacks and basic abilities generate 2× Bloodlust stacks
* {{ticks|100}} cooldown
| 
* Requirement changed from 42 Strength to 76 Attack
* Damage buff reduced from 2×
* Self-damage debuff reduced from 1.5×
* Added Bloodlust effects
* Added Overpower cooldown reduction
|-
| {{ability link|Meteor Strike}}
| 
* Requires level 90 Attack
* Costs 60% adrenaline (ultimate ability)
* 220-250% melee ability damage to target and up to 8 surrounding enemies
* Adds a self-buff for {{ticks|50}}:
** Melee basic abilities generate 1.5× adrenaline (not Attack (ability))
** Generate 4.5% adrenaline every {{ticks|1}} while a melee weapon is equipped
* {{ticks|100}} cooldown
| 
* Requirement increased from 81 Attack to 90 Attack
* Damage reduced from 270-330%
* Critical strike buff removed
* Adrenaline generation & basic ability effect added
* No longer requires a 2-handed weapon to activate
|-
| {{ability link|Chaos Roar}}
| 
* Requires level 92 Attack
* 100-120% melee ability damage
* Your next melee ability within {{ticks|12}} deals 1.75× base damage (PvP: 1.25×)
* Generates 1 Bloodlust stack
* Generates 9% adrenaline
* {{ticks|100}} cooldown
| 
* Requirement changed from 92 Strength to 92 Attack
* Damage multiplier reduced from 2× (PvP unchanged)
* Bloodlust generation added
|}

====Special attacks====
Most special attacks main effects are the same, with the damage numbers altered (usually increased). Damage percentages below are melee ability damage, unless otherwise specified.
{| class="wikitable sticky-header"
! width=190|Weapon
! Old effect
! New effect
|-
| {{plink|Abyssal whip}}
| 55-65%, PvP: drains 100% of target's run energy
| 75-85%, PvP: drains 100% of target's run energy
|-
| {{plink|Ancient mace}}
| 110-130%, restores prayer points (10% of damage dealt), PvP: ignores target's protection prayers and drains prayer points (10% of damage dealt)
| 125-145%, restores prayer points (10% of damage dealt), PvP: ignores target's protection prayers and drains prayer points (10% of damage dealt)
|-
| {{plink|Armadyl godsword}}
| 360-440%
| 400-480%
|-
| {{plink|Bandos godsword}}
| 200-240%, drains target's combat stats by 0.5% of the damage dealt
| 225-265%, drains target's combat stats by 0.5% of the damage dealt
|-
| {{plink|Barrelchest anchor}}
| 110-130%, increases target's affinity by 4 and reduces target's damage by 10% for {{ticks|100}}
| 125-145%, increases target's affinity by 4 and reduces target's damage by 10% for {{ticks|100}}
|-
| {{plink|Bone dagger}}
| 130-150%, 100% increased hit chance if the target is not facing you, increases target's affinity by 2 for {{ticks|100}}, reduces target's Defence stat by 8% for {{ticks|100}}
| 150-170%, 100% increased hit chance if the target is not facing you, increases target's affinity by 2 for {{ticks|100}}, reduces target's Defence stat by 8% for {{ticks|100}}
|-
| {{plink|Brine sabre}}<br>{{plink|Brackish blade}}
| 110-130%, increase your Attack stat, Strength stat, and Defence stat by 3+10% for {{ticks|100}}
| 125-145%, increase your Attack stat, Strength stat, and Defence stat by 3+10% for {{ticks|100}}
|-
| {{plink|Dark Shard of Leng}}
| 100-120% to target, then 150-180% to target and up to 9 surrounding enemies; per Primordial Ice stack: deals 18-22% additional damage, and reduces adrenaline cost (but not requirement) by 12%
| 115-135% to target, then 175-205% to target and up to 9 surrounding enemies; per Primordial Ice stack: deals 18-22% additional damage, and reduces adrenaline cost (but not requirement) by 12%
|-
| {{plink|Darklight}}
| 55-65%, reduces target's Attack stat, Strength stat, Defence stat, hit chance, and damage by 6% (12% for demons) for {{ticks|100}}
| 75-85%, reduces target's Attack stat, Strength stat, Defence stat, hit chance, and damage by 6% (12% for demons) for {{ticks|100}}
|-
| {{plink|Dragon claw}}s
| 1 hit of 160-200%, 1 hit of 80-100%, and 2 hits of 40-50%
| 1 hit of 180-220%, 1 hit of 90-110%, and 2 hits of 45-55%
|-
| {{plink|Dragon dagger}}
| 2 hits of 110-140% with 15% increased hit chance
| 2 hits of 125-155% with 15% increased hit chance
|-
| {{plink|Dragon halberd}}
| 2 hits of 105-135% in a cone
| 2 hits of 120-150% in a cone
|-
| {{plink|Dragon longsword}}
| 250-290%
| 275-315%
|-
| {{plink|Dragon mace}}
| 210-250% with 25% increased hit chance
| 240-280% with 25% increased hit chance
|-
| {{plink|Dragon scimitar}}
| 210-250% with 25% increased hit chance for 1 minute
| 240-280% with 25% increased hit chance for 1 minute
|-
| {{plink|Ek-ZekKil}}
| 230-270%, applies Flamebound Rival to your target; against your Flamebound Rival, deals 3 extra hits of 215-235% and generates 15% adrenaline
| 260-300%, applies Flamebound Rival to your target; against your Flamebound Rival, deals 3 extra hits of 245-265% and generates 15% adrenaline
|-
| {{plink|Granite maul}}
| 100-120%, can be used during the global cooldown
| 115-135%, can be used during the global cooldown
|-
| {{plink|Keenblade}}
| 130-150% with 20% increased hit chance
| 150-170% with 20% increased hit chance
|-
| {{plink|Korasi's sword}}
| 200-240% magic ability damage to target and up to 9 nearby enemies
| 230-270% magic ability damage to target and up to 9 nearby enemies
|-
| {{plink|Rune claw}}s
| 110-130% with 10% increased hit chance
| 130-150% with 10% increased hit chance
|-
| {{plink|Saradomin godsword}}
| 160-190%, heals 50% of damage dealt, restores prayer points (2.5% of damage dealt)
| 185-215%, heals 50% of damage dealt, restores prayer points (2.5% of damage dealt)
|-
| {{plink|Saradomin sword}}
| 2 hits of 250-290% magic ability damage
| 2 hits of 285-325% magic ability damage
|-
| {{plink|Statius's warhammer}}
| 140-160%, reduces target's Defence stat by 30%, increases target's affinity by 5
| 160-180%, reduces target's Defence stat by 30%, increases target's affinity by 5
|-
| {{plink|Tumeken's Light}}
| 255-265% to target and up to 9 nearby enemies; your melee abilities trigger Lesser Purifying Light for {{ticks|50}} 
| 290-300% to target and up to 9 nearby enemies; your melee abilities trigger Lesser Purifying Light for {{ticks|50}} (Lesser Purifying Light is unchanged)
|-
| {{plink|Varanus's Mercy}}
| 2 hits of 65-85% and 1 hit of 135-165%; +25% critical strike chance on first two hits and +50% critical strike chance on third hit
| 2 hits of 80-100% and 1 hit of 150-180%; +25% critical strike chance on first two hits and +50% critical strike chance on third hit
|-
| {{plink|Vesta's longsword}}
| 230-270% with 75% increased hit chance
| 255-295% with 75% increased hit chance
|-
| {{plink|Vesta's spear}}
| 90-110%, reduces incoming damage by 50% and reflects damage taken back to the attacker for {{ticks|8}}
| 105-125%, reduces incoming damage by 50% and reflects damage taken back to the attacker for {{ticks|8}}
|-
| {{plink|Zamorak godsword}}
| 160-190%, binds target for {{ticks|16}}
| 185-215%, binds target for {{ticks|16}}
|}

===Abilities removed===
* {{ability link|Slice}}
* {{ability link|Slaughter}} - made into second cast of Dismember
* {{ability link|Massacre}} - made into third cast of Dismember
* {{ability link|Cleave}} and {{ability link|Decimate}} - made into Adaptive Strike
* {{ability link|Havoc}}
* {{ability link|Smash}}
* {{ability link|Sever}}
* {{ability link|Destroy}}
* {{ability link|Quake}}
* {{ability link|Blood Tendrils}}
* {{ability link|Frenzy}}
* {{ability link|Balanced Strike}}
* {{ability link|Kick}}
* {{ability link|Stomp (ability)|txt=Stomp}}
* {{ability link|Forceful Backhand}}

===Equipment and other changes===
{| class="wikitable sticky-header"
! Item
! Old effect
! New effect
|-
| {{plink|Igneous Kal-Ket}}<br>{{plink|Igneous Kal-Zuk}}
|
* Overpower now hits twice for 270-330% melee ability damage
* Reduces adrenaline cost from 100% to 60%
|
* Causes it to hit twice but reduces damage per hit from 520-570% to 280-340%
* Removed Overpower adrenaline cost reduction effect (Overpower now always costs 60%)
|-
| {{plink|Ek-ZekKil}}
| Passive effect (Ashen Vow):
* Pulverise: Adrenaline cost reduced from 100% to 60%.
* Quake: Increases the base hit chance debuff on all affected enemies by increasing the affinity from 2 to 4.
* Smash: Increases damage from 100–120% to 160–180%.
** Lesser Smash: Increases damage from 95–115% to 150–170%.
* Your melee attacks deal +12% damage against your Flamebound Rival
* You take 12% reduced damage from your Flamebound Rival
| Passive effect (Ashen Vow):
* Your melee attacks deal +12% damage against your Flamebound Rival
* You take 12% reduced damage from your Flamebound Rival
(Pulverise now always costs 60%; Quake and Smash have been removed.)
|-
| {{plink|Attack master cape}}
| Only grants Attack cape perk
| Added "2% hit chance increase for Melee attacks" as a mastery perk
|-
| {{plink|Strength master cape}}
| Only grants Strength cape perk
| Added "Dismember, Slaughter and Massacre heal an additional 3%" as a mastery perk
|-
| {{plink|Gloves of passage}}<br>{{plink|Enhanced gloves of passage}}
| Effect triggered by either Smash or Havoc
| Effect triggered by Rend
|}

===Things not changed===
:Not an exhaustive list
* {{ability link|Dive}}
* {{ability link|Bladed Dive}} - remains a basic (generates 9% adrenaline), but does not generate Bloodlust stacks, and damage range unchanged
* {{plink|Dark Shard of Leng}} and {{plink|Dark Sliver of Leng}} passive effect
* {{plink|Champion's ring}}
** {{plink|Enchantment of heroism}}
* The following special attacks:
** {{plink|Abyssal vine whip}}
** {{plink|Annihilation}}
** {{plink|Dragon 2h sword}}
** {{plink|Dragon battleaxe}}
** {{plink|Dragon harpoon}}
** {{plink|Dragon hatchet}}/{{plink|Crystal hatchet}}
** {{plink|Dragon spear}}/{{plink|Zamorakian spear}}
** {{plink|Lava whip}}
** {{plink|Noxious scythe}}
** {{plink|Zaros godsword}}

==Magic details==
===Identity and mechanics===

Magic has two main playstyles: critical strikes, and burns. Many abilities now utilise these playstyles, rather than only really becoming available with endgame weapons.

Magic gains access to Runic Charge, allowing you to empower your next use of a specific ability.

All magic abilities now have a chance to consume runes, rather than never consuming runes unless some special effect was active. By default this is 15%.

===Abilities added===
{| class="wikitable sticky-header align-center-2 align-center-3 align-center-4"
! width=150|Ability
! Requirement
! Type
! Adrenaline
! Effect
|-
| {{ability link|Magic (ability)|txt=Magic}}
| {{sc|magic|0}}
| Basic attack
| +9%
| Your basic magic attack. Automatically used when no other abilities are selected (full manual can toggle off automatic use).
* 90-110% magic ability damage
* No cooldown (other than global cooldown)
|-
| {{ability link|Runic Charge}}
| {{sc|magic|26}}
| Utility ability
| ±0%
| Apply a buff that empowers some abilities.
* Applies Anima Charged buff to yourself for {{ticks|25}}
* Can be used during the global cooldown
* Will not be used by Revolution
* {{ticks|50}} cooldown

;Anima Charged
The next magic ability (of the following) used will be empowered, consuming the buff.
* [Greater] Sonic Wave: [Greater] Flow buff improved by +25%
* Dragon Breath: Deals 260-310% magic ability damage instead
* [Greater] Concentrated Blast: Each attack grants +20% critical strike chance
|}

===Abilities changed===
{| class="wikitable sticky-header"
! Ability
! New effect
! Changes
|-
| {{ability link|Wild Magic}}
|
* Requires level 3 Magic
* Costs 25% adrenaline
* 2 hits of 125-155%
* Each hit has +10% critical strike chance and +20% critical strike damage
* {{ticks|9}} cooldown
|
* Requirement reduced from 55 to 3 Magic
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Added critical strike buff
* Cooldown reduced from {{ticks|34}}
|-
| {{ability link|Sonic Wave}}
|
* Requires level 6 Magic
* 90-110% magic ability damage
* Applies Flow buff to self for {{ticks|15}}
** Your next adrenaline-consuming ability costs -10% adrenaline
** Anima Charged: -35% adrenaline instead
* Generate 9% adrenaline
* {{ticks|25}} cooldown
|
* Requirement reduced from 8 to 6 Magic
* Damage reduced from 95-115%
* Previous Flow buff removed (gain 6 stacks per hit, up to 60 stacks, +1% hit chance per stack, for {{ticks|5}})
* Anima Charged effect added
* Cooldown increased from {{ticks|9}}
* No longer shares cooldown with [Greater] Concentrated Blast
|-
| {{ability link|Greater Sonic Wave}}
|
* Requires level 6 Magic
* 115-135% magic ability damage
* Applies Greater Flow buff to self for {{ticks|15}}
** Your next adrenaline-consuming ability costs -20% adrenaline
** Anima Charged: -45% adrenaline instead
* Generate 9% adrenaline
* {{ticks|25}} cooldown
* No longer shares cooldown with [Greater] Concentrated Blast
|
* Requirement reduced from 75 to 6 Magic (including reading the codex)
* Previous Greater Flow buff removed (gain 6 stacks per hit, up to 60 stacks, +1% hit chance and damage per stack, for {{ticks|5}})
* Anima Charged effect added
* Cooldown increased from {{ticks|9}}
|-
| {{ability link|Omnipower}}
|
* Requires level 12 Magic
* Costs 60% adrenaline (ultimate ability)
* 420-500% magic ability damage
** Igneous Kal-Mej/Kal-Zuk: 4 hits of 120-150% instead
* {{ticks|50}} cooldown
|
* Requirement increased from 2 to 12 Magic
* Adrenaline cost and requirement reduced from 100% (no longer requires igneous cape)
* Damage increased from 270-330%
** Igneous version damage unchanged
|-
| {{ability link|Dragon Breath}}
|
* Requires level 19 Magic
* 110-130% magic ability damage to target and up to 4 additional enemies between you and the target or around the target
** Anima Charged: 260-310% instead
* Deals 1.25× damage to Combusted targets
* Generate 9% adrenaline
* {{ticks|12}}
|
* Requirement increased from 5 to 19 Magic
* Anima Charged effect added
* Combusted bonus added
* Cooldown reduced from {{ticks|17}}
|-
| {{ability link|Impact}}
|
* Requires level 31 Magic
** Second charge unlocked at 70 Magic
* 65-75% magic ability damage
* Stuns and binds target for {{ticks|3}}
* Generate 9% adrenaline
* {{ticks|25}} cooldown
|
* Requirement increased from 0 to 31 Magic
* Second charge added
* Stun and bind duration increased from {{ticks|2}}
|-
| {{ability link|Combust}}
|
* Requires level 38 Magic
* 10 hits of 27-33% magic ability damage every {{ticks|3}} (bleed/burn)
* Generates 9% adrenaline
* {{ticks|30}} cooldown
|
* Requirement increased from 20 to 38 Magic
* Number of hits increased from 5
* Frequency of hits reduced from every {{ticks|2}}
* Damage per hit increased from 25-31%
* Cooldown increased from {{ticks|25}}
|-
| {{ability link|Chain}}
|
* Requires level 51 Magic
* 70-90% magic ability damage to target and up to additional 2 enemies within 5 tiles of the target
* Your next Magic ability against the target within {{ticks|10}} also hits the additional enemies, dealing 0.3× damage
** Caroming perk: Copied abilities deal +(0.05 × (rank + 1)) damage (i.e., rank 4 deals 0.55× damage)
* Generate 9% adrenaline
* {{ticks|17}} cooldown
|
* Requirement increased from 45 to 51 Magic
* Damage increased from 65-75%
* Now has the previous Greater-only effect of copying abilities
* Caroming perk no longer increases the number of targets
|-
| {{ability link|Greater Chain}}
|
* Requires level 51 Magic
* 80-100% magic ability damage to target and up to additional 6 enemies within 5 tiles of the target
* Your next Magic ability against the target within {{ticks|10}} also hits the additional enemies, dealing 0.5× damage
** Caroming perk: Copied abilities deal +(0.05 × (rank + 1)) damage (i.e., rank 4 deals 0.75× damage)
* Generate 9% adrenaline
* {{ticks|17}} cooldown
|
* Requirement increased from 45 to 51 Magic
* Damage increased from 65-75%
** Greater version has increased damage over non-greater, and a lesser penalty to copied abilities
* Caroming perk no longer increases the number of targets,
** The Greater version by default now has the number of targets Caroming 4 would give prior
|-
| {{ability link|Asphyxiate}}
|
* Requires level 59 Magic
* Costs 25% adrenaline
* 4 hits of 120-140% magic ability damage, every {{ticks|2}} (channelled)
* Stuns and binds target for {{ticks|6}}
* Completing the channel applies Channelled Might for {{ticks|10}}
** Increases critical strike damage of magic attacks by +15%
* {{ticks|34}} cooldown
|
* Requirement increased from 0 to 59 Magic
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Increased damage range from 110-130%
* Added Channelled Might buff
|-
| {{ability link|Concentrated Blast}}
|
* Requires level 66 Magic
* 3 hits of 30-40% over {{ticks|3}} (channelled)
* Increases the critical strike chance of the next magic attack by a stacking +5% per hit
* Generate 9% adrenaline
* {{ticks|9}} cooldown
|
* Requirement increased from 12 to 66 Magic
* Duration reduced from {{ticks|5}} - now fits into one global cooldown
* Damage reduced from 45-55%
* Damage no longer increases with each hit
* No longer shares cooldown with [Greater] Sonic Wave
|-
| {{ability link|Greater Concentrated Blast}}
|
* Requires level 66 Magic
* 3 hits of 40-50% over {{ticks|3}} (channelled)
* Increases the critical strike chance of the next magic attack by a stacking +7% per hit
* Generate 9% adrenaline
* {{ticks|9}} cooldown
|
* Requirement increased from 12 to 66 Magic
* Reduced duration is no longer exclusive to Greater version
* Damage reduced from 45-55%
* Damage no longer increases with each hit
* Critical strike chance buff increased from +5% per hit
* No longer shares cooldown with [Greater] Sonic Wave
|-
| {{ability link|Magma Tempest}}<br>{{ability link|Magma Tempest (Targeted)}}
|
* Requires level 66 Magic
* Costs 20% adrenaline
* 5x5 tile area created around target (or targeted location) for {{ticks|16}}
* Up to 25 enemies inside area take 35-45% magic ability damage every {{ticks|2}} (8 total hits)
* Cannot critically strike
* {{ticks|35}} cooldown
|
* No longer a basic ability - instead consumes 20% adrenaline
* Damage increased from 25-30%
* Cooldown increased from {{ticks|25}}
|-
| {{ability link|Corruption Blast}}
|
* Requires level 70 Magic
* Costs 20% adrenaline
* Initial hit of 90-110% magic ability damage to target (bleed/burn)
* 4 more hits (every {{ticks|2}}), dealing 0.8×, 0.6×, 0.4×, and 0.2× of initial hit
* Each additional hit can spread to nearby enemies
* {{ticks|25}} cooldown
|
* No longer a basic ability - instead consumes 20% adrenaline
* Damage increased from 60-70%
|-
| {{ability link|Smoke Tendrils}}
|
* Requires level 75 Magic
* 4 hits: 55-65%, 65-80%, 75-95%, 85-110% magic ability damage, every {{ticks|2}} (channelled)
* Deal 4 hits of 35-40% magic ability damage to yourself
* Hits on the target are guaranteed to critically strike
* {{ticks|75}} cooldown
|
* No longer a threshold ability - an enhanced ability that does not cost or generate adrenaline
* Damage reduced from 60-70%, 70-90%, 80-110%, and 90-130% respectively
* Self damage increased from 20-40%
|-
| {{ability link|Sunshine}}
|
* Requires level 76 Magic
* Costs 100% adrenaline (ultimate ability)
* Create a 7x7 tile area at your location for {{ticks|50}}
* While standing inside the area, magic attacks deal 1.5× damage
* Target takes 10-20% magic ability damage every {{ticks|3}} if it is standing inside the area
* {{ticks|100}} cooldown
|
* Requirement reduced from level 85 to 76
|-
| {{ability link|Greater Sunshine}}
| 
* Requires level 76 Magic
* Costs 100% adrenaline (ultimate ability)
* Create a 7x7 tile area at your location for {{ticks|63}}
* While standing inside the area, magic attacks deal 1.5× damage
* Target takes 10-20% magic ability damage every {{ticks|3}} if it is standing inside the area
* {{ticks|100}} cooldown
|
* Requirement reduced from level 85 to 76
* Tooltip corrected to state 37.8 seconds instead of 39. The ability always actually lasted for 37.8 seconds.
|-
| {{ability link|Tsunami}}
|
* Requires level 90 Magic
* Consumes 100% adrenaline (ultimate ability)
* 225-275% magic ability damage to target and up to 8 additional targets within 4 tiles of you in the attack direction
* Gain a buff for {{ticks|50}}: Critical strikes generate +8% adrenaline
|
* Requirement increased from 81 to 90 Magic
|}

====Special attacks====
No magic special attacks were changed in the initial update. The fractured staff of Armadyl's special attack was slightly reduced in power in the 9 March patches.
{| class="wikitable sticky-header"
! width=190|Weapon
! Old effect
! New effect
|-
| {{plink|Fractured Staff of Armadyl}}
| 120-140% magic ability damage, grants Instability buff for {{ticks|50}}. Whenever you crit during Instability, Lightning Surge is fired, dealing 90-110% ability damage.
| 120-140% magic ability damage, grants Instability buff for {{ticks|50}}. Whenever you crit during Instability, Lightning Surge is fired, dealing 80-100% ability damage.
|}

===Abilities removed===
* {{ability link|Wrack}}
** {{ability link|Wrack and Ruin}}
* {{ability link|Detonate}}
* {{ability link|Metamorphosis}}
* {{ability link|Deep Impact}}, {{ability link|Shock}}, {{ability link|Horror}}

===Equipment and other changes===
{| class="wikitable sticky-header"
! width=250|Item
! Old effect
! New effect
|-
| {{plink|Roar of Awakening}}<br>{{plink|Ode to Deceit}}
| Each bleed hits generates a stack of Essence Corruption:
* At 1 stack, bleed abilities have a 30% chance to deal all damage at once and reset their cooldown
* At 25 stacks, magic hits deal +(stack number + magic level) bonus damage
* At 50 stacks, basic abilities create a buff for {{ticks|6}} that generates 0.5% adrenaline per tick
| Each bleed hits generates a stack of Essence Corruption:
* At 1 stack, bleed abilities have a 30% chance to deal all damage at once and reset their cooldown
* At 10 stacks, magic hits deal +(3 × stack number + magic level) bonus damage
* At 25 stacks, basic abilities create a buff for {{ticks|6}} that generates 1% adrenaline per tick
|-
| {{plink|Blast diffusion boots}}<br>{{plink|Enhanced blast diffusion boots}}
| Detonate charges 40% every {{ticks|1}} instead of 20% (fully charged at {{ticks|4}} instead of {{ticks|6}})
| After casting Wild Magic, gain Blast Infused buff for {{ticks|10}}: magic basic abilities gain +8% damage {{clarify|not actually implemented in the beta}}
|-
| {{plink|Fractured Staff of Armadyl}} passive effect
| Grants +15-30% critical strike damage
| Grants +10-25% critical strike damage
|-
| {{plink|Tumeken's resplendence equipment|pic=Mask of Tumeken's resplendence}} set effect
| 3 pieces: +1.5% critical strike chance per piece while inside Sunshine<br>4 pieces: Asphyxiate instead deals 8 hits of 82.5-97.5% ability damage<br>5 pieces: Fully channeling Asphyxiate grants Embodiment of Light for {{ticks|15}} (+50% crit damage)
| 3 pieces: +1.5% critical strike chance per piece while inside Sunshine<br>4 pieces: Asphyxiate instead deals 8 hits of 72-84% ability damage<br>5 pieces: Channelled Might lasts {{ticks|15}} and gives +35% crit damage instead.
|-
| {{perk link|Caroming}}
| Chain (and Greater Chain) target 1 additional enemy per rank.
| Abilities copied to additional enemies by Chain (and Greater Chain) deal +(0.05 × (rank+1)) damage. This reduces the copied ability penalty from 0.3× to 0.55× for Chain (0.5× to 0.75× for Greater Chain) with rank 4 Caroming.
|-
| {{plink|Magic master cape}}
| Only grants the Magic cape perk
| Added "Hex spells last twice as long" as a mastery perk
|-
| {{plink|Blood Tithe (status)|txt=Blood Tithe}}
|
* Increases basic ability damage by 1% per stack.
* At 12 stacks your Wrack ability transforms into Wrack and Ruin.
** Activating Wrack and Ruin consumes all stacks.
| 
* Increases basic ability base damage by +1% per stack.
** Meaning this damage increase now affects Combust.
* Wrack and Ruin no longer exists and cannot be activated.
|}

===Things not changed===
* {{ability link|Surge}} (and double surge)
* {{plink|Kerapac's wrist wraps}}
* All magic special attacks:
** {{plink|Iban's staff}}
** {{plink|Guthix staff}}
** {{plink|Saradomin staff}}
** {{plink|Zamorak staff}}
** {{plink|Armadyl battlestaff}}
** {{plink|Penance trident}}
** {{plink|Mindspike}}
** {{plink|Zuriel's staff}}
** {{plink|Obliteration}}
** {{plink|Staff of Sliske}}
** {{plink|Staff of light}}
** {{plink|Staff of darkness}}
** {{plink|Roar of Awakening}}
** {{plink|Legatus's Emberstaff}}
** {{plink|Noxious staff}}

==Ranged details==
===Identity and mechanics===
Ranged's main identity is characterised as 'a lot of small hits', with many abilities taking an on-hit effect. This is capitalised on by the two new abilities, Galeshot and Imbue: Shadows to provide additional benefit to each hit.

All ranged abilities now have a chance to consume ammunition, rather than never consuming ammunition unless some special effect was active.
* Ranged ammunition drops to the ground
** If Animal Magnetism has been completed, it is returned to you instead
* There is a 15% chance that any ammunition is destroyed instead of dropping to the ground
** Animal Magnetism does not reduce this
** This can be reduced by the ranged master cape, blightbound crossbows, and some other effects
** This replaces the previous consumption chance of other arrow types, like Elder God arrows
** Ranged ammunition that was previously always consumed, such as tar, also now have a 85% chance of being conserved.

===Abilities added===
{| class="wikitable sticky-header align-center-2 align-center-3 align-center-4"
! Ability
! Requirement
! Type
! Adrenaline
! Effect
|-
| {{ability link|Ranged (ability)|txt=Ranged}}
| {{sc|ranged|0}}
| Basic attack
| +9%
| Your basic ranged attack. Automatically used when no other abilities are selected (full manual can toggle off automatic use).
* 90-110% ranged ability damage
* No cooldown (other than global cooldown)
|-
| {{ability link|Galeshot}}
| {{sc|ranged|58}}
| Basic ability
| +9%
|
* 90-110% ranged ability damage
* Apply Searing Winds buff to self for {{ticks|10}}: ranged attacks deal additional bonus damage (20% ranged ability damage) with each hit
* Generate 9% adrenaline
* {{ticks|34}} cooldown
|-
| {{ability link|Imbue: Shadows|pic=Imbue- Shadows}}
| {{sc|ranged|90}}
| Enhanced ability
| -40%
|
* Apply Shadow Imbued to self for {{ticks|50}}: ranged attacks against your target generate +5% adrenaline per hit
* {{ticks|100}} cooldown
|}

===Abilities changed===
{| class="wikitable sticky-header"
! Ability
! New effect
! Changes
|-
| {{ability link|Snap Shot}}
|
* Requires level 2 Ranged
* Costs 25% adrenaline
* 2 hits of 135-155% ranged ability damage
* {{ticks|9}} cooldown
|
* Requirement increased from 0 to 2 Ranged
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Damage altered from 110-130% and 150-180% (slight increase to average)
* Cooldown reduced from {{ticks|34}}
|-
| {{ability link|Snipe}}
|
* Requires level 7 Ranged
* 300-360% ranged ability damage after {{ticks|3}}
* {{ticks|100}} cooldown
|
* Requirement increased from 5 to 7 Ranged
* No longer a basic ability - now an enhanced ability that does not consume or generate adrenaline
* Damage increased from 160-210%
* Duration reduced from {{ticks|4}} - now fits inside a global cooldown
* Cooldown increased from {{ticks|17}}
|-
| {{ability link|Piercing Shot}}
|
* Requires level 13 Ranged
* 2 hits of 45-55% ranged ability damage
* Each hit reduces the cooldown of Snipe by {{ticks|4}}
* Generates 9% adrenaline
* {{ticks|5}} cooldown
|
* Requirement increased from 0 to 13 Ranged
* Bonus damage against bound/stunned targets removed
* Snipe cooldown effect added
|-
| {{ability link|Deadshot}}
| 
* Requires level 21 Ranged
* Costs 60% adrenaline
* 4 hits of 105-125% ranged ability damage
* With igneous Kal-Xil/Kal-Zuk: instead deals 8 hits of 55-75% 
* {{ticks|50}} cooldown
|
* Requirement increased from 2 to 21 Ranged
* Adrenaline cost and requirement reduced from 100% (igneous cape no longer required)
* Damage altered: prior effect dealt 115-135% followed by 5 hits of 70% every {{ticks|2}} as a bleed (overall reduction to average damage: 475% → 460%)
** Prior igneous damage dealt 125-145% followed by 7 hits of 70% every {{ticks|2}} as a bleed (overall reduction to average damage: 625% → 520%)
** As it is no longer a bleed, it can now critically strike and benefit from Death's Swiftness
|-
| {{ability link|Binding Shot}}
|
* Requires level 31 Ranged
** Second charge unlocked at 70 Ranged
* 65-75% ranged ability damage
* Stuns target for {{ticks|2}}
* Binds target for {{ticks|16}}
* Generate 9% adrenaline
* {{ticks|25}} cooldown
|
* Requirement increased from 0 to 31 Ranged
* Second charge added
|-
| {{ability link|Bombardment}}
|
* Requires level 36 Ranged
* Costs 25% adrenaline
* 220-260% ranged ability damage to the target and up to 9 additional enemies within 2 tiles of the target
* {{ticks|9}} cooldown
|
* Requirement reduced from 55 to 36 Ranged
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Damage increased from 130-150%
* Range increased from 1 tile
* Cooldown reduced from {{ticks|50}}
|-
| {{ability link|Rapid Fire}}
|
* Requires level 62 Ranged
* Consumes 25% adrenaline
* 8 hits of 75-85% ranged abilty damage every {{ticks|1}} (channelled)
* Binds the target for {{ticks|10}}
* Each attack extends the duration of Searing Winds by {{ticks|1}} (if active)
* Movement does not interrupt this ability
* {{ticks|34}} cooldown
|
* Requirement increased from 37 to 62 Ranged
* No longer a threshold ability - an enhanced ability that costs 25% adrenaline
* Searing Winds extension effect added
* Movement no longer interrupts the ability (no longer requires fleeting boots for this effect)
|-
| {{ability link|Ricochet}}
|
* Requires level 67 Ranged
* 75-85% ranged ability damage to target and up to 2 additional enemies within 5 tiles of the target
* The target will be hit for 15-20% ranged ability damage for each additional enemy that could not be found
* Caroming perk: all hits gain +2.5% per rank ability damage (so rank 4 Caroming deals 85-95% and 25-30%)
* Generate 9% adrenaline
* {{ticks|17}} cooldown
|
* Requirement increased from 45 to 67 Ranged
* Damage increased from 65-75%
* Now deals additional damage to target if additional enemies are not found (Greater Ricochet's exclusive effect moved to regular Ricochet)
* Caroming perk no longer adds more targets
|-
| {{ability link|Greater Ricochet}}
|
* Requires level 67 Ranged
* 75-85% ranged ability damage to target and up to 6 additional enemies within 5 tiles of the target
* The target will be hit for 15-20% for each additional enemy that could not be found
** 4-6% ranged ability damage after 2 additional hits
* Caroming perk: all hits gain +2.5% per rank ability damage (so rank 4 Caroming deals 85-95%, 25-30%, and 14-16%)
* Generate 9% adrenaline
* {{ticks|17}} cooldown
|
* Requirement increased from 45 to 67 Ranged
* Damage increased from 65-75%
* (Greater Ricochet's exclusive effect moved to regular Ricochet)
* Caroming perk no longer increases number of targets (Greater Ricochet has the previous rank 4 number of targets)
|-
| {{ability link|Corruption Shot}}
|
* Requires level 70 Ranged
* Costs 20% adrenaline
* Initial hit of 90-110% ranged ability damage to target and up to 5 additional enemies within 5 tiles of the target
* 4 additional hits dealing 0.8×, 0.6×, 0.4×, and 0.2× of initial hit's damage
* Bleed
* {{ticks|25}} cooldown
|
* No longer a basic ability - now consumes 20% adrenaline
* No longer spreads, instead initial hit can hit multiple targets
|-
| {{ability link|Shadow Tendrils}}
|
* Requires level 75 Ranged
* 200-240% ranged ability damage
* 100-135% ability damage to self
* Extends the duration of Shadow Imbued by {{ticks|6}}
* Guaranteed to critically strike
* {{ticks|75}} cooldown
|
* No longer a threshold ability - an enhanced ability that does not cost or generate adrenaline
* Damage reduced from 200-270%
* Shadow Imbued extension effect added
|-
| {{ability link|Death's Swiftness}}
|
* Requires level 76 Ranged
* Costs 100% adrenaline (ultimate ability)
* For {{ticks|50}}, your ranged attacks deal 1.5× damage
* {{ticks|100}} cooldown
|
* Requirement reduced from level 85 to 76
* No longer places an area, now just applies to yourself (allowing free movement)
* No longer deals damage-over-time
|-
| {{ability link|Greater Death's Swiftness}}
|
* Requires level 76 Ranged
* Costs 100% adrenaline (ultimate ability)
* For {{ticks|63}}, your ranged attacks deal 1.5× damage
* {{ticks|100}} cooldown
|
* Requirement reduced from level 85 to 76
* No longer places an area, now just applies to yourself (allowing free movement)
* No longer deals damage-over-time
|}

===Abilities removed===
* {{ability link|Dazing Shot}}, {{ability link|Greater Dazing Shot}}, {{ability link|Salt the Wound}}, and the Punctured mechanic
** Everyone that unlocked Greater Dazing Shot was refunded the 63 million shattered anima.
* {{ability link|Needle Strike}}
* {{ability link|Fragmentation Shot}}
* {{ability link|Incendiary Shot}}
* {{ability link|Unload}}
* {{ability link|Tight Bindings}}, {{ability link|Demoralise}}, {{ability link|Rout}}

====Special attacks====
Only one ranged special attack was altered in the update.
{| class="wikitable sticky-header"
! Weapon
! Old effect
! New effect
|-
| {{plink|Decimation}}
| Ranged attacks will also be cast on up to 9 targets within 1 tile of the target
| Ranged attacks will also be cast on up to 5 targets within 3 tiles of the target
|}

===Equipment and other changes===
{| class="wikitable sticky-header"
! width=250|Item
! Old effect
! New effect
|-
| {{plink|Blightbound crossbow}}<br>{{plink|Off-hand Blightbound crossbow}}
| Passive effect: 25% chance to prevent bakriminel bolts from being consumed
| 25% chance to prevent ranged ammunition from being consumed (no longer just bakriminel bolts)
|-
| {{plink|Splintering arrows}}
| 
* All abilities used for {{ticks|7}} after using Greater Dazing Shot also apply Punctured stacks.
* Maximum Punctured stacks increased by 3.
|
* All Ranged attacks now apply Punctured stacks on each hit.
* Punctured stores 1% of your current ability damage.
* 1 tick after the ability finishes, Punctured applies 0.5× its stored damage.
* Every 3 ticks thereafter (for 4 hits) it applies more damage, equal to 0.2×, 0.15×, 0.1×, 0.05× stored damage
* Applying a stack resets the damage back to 0.5× stored damage and duration back to {{ticks|50}}
* Maximum of 250 stacks, after which no more damage will be stored{{clarify|check this is the case}}
* Stacks expire after {{ticks|50}} without applying more - note that the damage effect only lasts for {{ticks|13}}, stacks do nothing for the remaining time
* Damage or stacks are not consumed when damage is applied - it is only reset when stacks expire or when the target dies
|-
| {{plink|Deathspore arrows}}
| 
* +3% critical strike chance
* Each critical strike adds a stack of Feasting Spores
* At 5 stacks, Feasting Spores grants a {{ticks|15}} buff that negates the adrenaline cost of your next adrenaline-consuming ability
* {{ticks|100}} cooldown
* Critical strikes during the cooldown reduce the cooldown by {{ticks|3}}
|
* Each ranged hit adds a stack of Feasting Spores
* At 12 stacks, Feasting Spores grants a {{ticks|15}} buff that negates the adrenaline cost of your next adrenaline-consuming ability
* {{ticks|50}} cooldown
|-
| {{plink|Wen arrow}}s
|
* Basic abilities generate a stack of Icy Chill per hit (15 stacks maximum)
* Threshold abilities, ultimate abilities, and special attacks consume all Icy Chill stacks and grants one Icy Precision stack for {{ticks|1}} per stack consumed
* Icy Precision blocks consumption of Icy Chill and gives threshold abilities, ultimate abilities, and special attacks +2% base damage and +2% hit chance per stack
|
* Basic abilities generate a stack of Icy Chill per hit (10 stacks maximum)
* Once you reach 10 stacks, the next enhanced ability, ultimate ability, or special attack consumes all 10 stacks to gain Icy Precision for {{ticks|15}}
* Icy Precision gives threshold abilities, ultimate abilities, and special attacks +30% base damage and +30% hit chance
|-
| {{plink|Bik arrow}}s
| 
* All abilities apply a stack of Evolving Toxin per hit, up to 200 stacks
* Target takes +2% per stack poison damage
|
* All abilities apply a stack of Evolving Toxin per hit, up to 150 stacks
* Target takes +3% per stack poison damage
|-
| {{plink|Fleeting boots}}<br>{{plink|Enhanced fleeting boots}}
| Rapid Fire will not be interrupted by moving, and has +10% hit chance.
| Each hit of Piercing Shot reduces the cooldown of Snipe by an additional {{ticks|2}} (to {{ticks|6}}). The basic attack also reduces Snipe's cooldown (by the same {{ticks|6}})
|-
| {{perk link|Caroming}}
| Ricochet (and Greater Ricochet) target 1 additional enemy per rank.
| All hits of Ricochet (and Greater Ricochet) deals +4% ability damage per rank. This increases Ricochet's damage from 75-85% and 15-20% (and 4-6% for Greater Ricochet's extra shots) to 91-101% and 31-36% (and 20-22%) with rank 4 Caroming.
|-
| {{perk link|Planted Feet}}
| Increases duration of Death's Swiftness by {{ticks|13}} but removed damage-over-time effect.
| Increases duration of Death's Swiftness by {{ticks|13}}.
|-
| {{plink|Ranged master cape}}
| Only grants Ranged cape perk
| Added "10% chance to save your ranged ammunition" as a mastery perk
|-
| {{plink|Dark bow}}
| Passive effect:
* Unnamed.
* Autoattacks fire 2 arrows.
* Weapon speed is 12 ticks between attacks (half the speed of .slow-speed weapons).
| Passive effect:
* Now named Darkfang.
* Now causes basic attack to deal 2 hits of 45-55% ranged ability damage.
|}

===Things not changed===
* {{ability link|Escape}} (and double escape)
* {{plink|Nightmare gauntlets}}
** {{plink|Enchantment of dread}}
* {{plink|Stalker's ring}}
** {{plink|Enchantment of shadows}}
* Most ranged special attacks:
** {{plink|Dark bow}}
** {{plink|Bow of the Last Guardian}}
** {{plink|Seren godbow}}
** {{plink|Magic shortbow}}
** {{plink|Magic shieldbow|pic=Magic longbow}}
** {{plink|Guthix bow}}
** {{plink|Saradomin bow}}
** {{plink|Zamorak bow}}
** {{plink|Zanik's crossbow}}
** {{plink|Hand cannon}}
** {{plink|Eldritch crossbow}}
** {{plink|Quickbow}}
** {{plink|Seercull}}
** {{plink|Rune throwing axe}}
** {{plink|Morrigan's javelin}}
** {{plink|Morrigan's throwing axe}}
** {{plink|Strykebow}}
** {{plink|Gloomfire bow}}
** {{plink|Noxious longbow}}

==Necromancy details==
Necromancy received only minor changes in the update:
* Death Skulls now always costs 60% adrenaline (igneous cape no longer required)
* Living Death now reduces the cooldown of Death Skulls to {{ticks|17}} (instead of {{ticks|20}}). This allows you to more consistently use 3 Death Skulls during a Living Death without requiring an adrenaline potion or auras.
* Necromancy (ability) now consistently counts as a basic ability:
** Impatient perk now applies
** Fury of the Small relic power now applies

==Multiple styles details==
Here are the changes to effects that apply to multiple styles.
===Multiple styles changes===
{| class="wikitable sticky-header"
! width=180|Item/effect
! Old effect
! New effect
|-
| {{plink|Asylum surgeon's ring}}
|
* 10% chance to prevent adrenaline loss when using threshold abilities
* 40% chance to save 25% of a special attack's cost
|
* 10% chance to reduce the adrenaline cost of abilities by 15%
|-
| {{perk link|Ultimatums}}
| Reduces the adrenaline cost of Overpower, Frenzy, Unload, and Omnipower by 5% per rank (does not stack with other adrenaline-saving effects)
| All ultimate abilities gain (3 + 1 per rank)% base damage
|-
| {{perk link|Energising}}
| Slice, Wrack, and Piercing Shot deal 0.8× damage, but generate +0.6% per rank adrenaline
| Gain (50 + 25 per rank) accuracy bonus
|-
| {{perk link|Lunging}}
| Combust, Dismember, and Fragmentation Shot deal (1 + 0.06 per rank)× damage, but movement only deals 1.5× damage
| Combust and Dismember deal (10 + 3 per rank)% more damage
|-
|}

===Things not changed===
* {{plink|Reaver's ring}}
* {{plink|Cinderbane gloves}}
* {{perk link|Planted Feet}}

==Monsters==
===Default affinity===
The default affinity for most monsters across the game was increased:
* Weakness: 90 → 90
* 'Weak': 65 → 70
* 'Same' 55 → 60
* 'Strong': 45 → 50

For example, monsters weak to air spells (like hill giants) now have a magic affinity of 70 ('weak'), melee affinity of 60 ('same'), and ranged affinity of 50 ('strong'). This results in a hit chance increase for most monsters. Monsters with custom affinities (mostly bosses) aren't affected by this change. Remember that Necromancy uses the 'same' affinity type.

===Boss changes===
{| class="wikitable sticky-header"
! Boss
! Changes
|-
| Kree'arra<br>General Graardor<br>Commander Zilyana<br>K'ril Tsutsaroth<br>(normal mode)
|
* Defence level: 75 → 60
* Armour value: 1299 (tier 75) → 1132 (tier 60)
|-
| Helwyr<br>Gregorovic<br>The Twin Furies
|
* All affinities 40 → 60
|-
| Vindicta & Gorvek: 
|
* All phases, all modes:
** Affinities 50 → 60
* Phase 2 (Gorvek and Vindicta - normal mode only):
** Defence level: 80 → 75
** Armour value: 1924 (tier 80) → 1694 (tier 75)
* Challenge mode phase 3 (Gorvek only):
** Armour value: 1924 (tier 80) → 1694 (tier 75)
|-
| Kalphite Queen
|
* Melee affinity: 60 (first phase), 40 (second phase) → 70 (both phases)
* Magic affinity: 40 (first phase), 60 (second phase) → 50 (both phases)
* Ranged/Necromancy affinity: 40 (first phase), 60 (second phase) → 60 (both phases)
* Defence level: 70 → 60
* Armour value: 1486 (tier 70) → 1132 (tier 60)
|-
| Araxxor
| 
* Affinities unified to match magic form:
** 'Weakness' affinity for all arraxor forms set to 60
** 'Weak' affinity for all arraxor forms set to 60
** 'Same' affinity for all arraxor forms set to 45
** 'Strong' affinity for all arraxor forms set to 40
* Defence level: 85 → 80
* Armour value: 2458 (tier 90) → 1924 (tier 80)
|-
| Araxxi
|
* All affinities set to 60 (from 45 magic affinity, 55 other affinity)
|-
| TzTok-Jad
|
* All affinities 40 → 55
|-
| King Black Dragon
| 
* Magic affinity ('weak'): 40 → 70
* Melee affinity ('same'): 40 → 60
* Ranged affinity ('strong'): 40 → 50
|-
| Kalphite King
|
* Now triggers Immortality with Bombardment, Pulverise and Tsunami (instead of Unload, Frenzy, and Smoke Tendrils).
* Best Offence achievement has been made easier to complete by both increasing the chance to trigger Immortality from 10% to 20%, and increasing the duration of Immortality from 6 seconds to 30 seconds.
|}

===Other monsters===
Some other monsters had affinity changes outside of the default value changes.
====Adjustments====
Some monsters had their affinities adjusted, usually to bring one affinity inline with others.
* Additional monsters in the Amascut, the Devourer ('weak' style set to 55, matching other styles)
** Chainwarden mage akh, Feline guard akh, gatekeeper gorilla akh
====Plus 5====
Like the default value changes, many monsters recieved +5 to strong/same/weak affinities.
* Warriors' Guild Animated Armour
* Dagannoth Mother (Dominion Tower)
* All regular monsters and minibosses in The Zamorakian Undercity, including Mefis, the Jailer and Eterna, Ritual Leader
* Vile blooms
* Nodon guard, Nodon artificer, Nodon hunter
* TzekHaar-Hur, TzekHaar-Xil, TzekHaar-Mej, TzekHaar-Mej Disciple
* Hard mode Vermyx, Brood Mother, Kezalam, the Wanderer, Nefthys, the Split Soul
* Flesh-hatcher Mhekarnahz
* Some quest monsters:
** Aspect of Seren, TzekHaar-Mej disciple (Extinction)
** Large force muspah
** Feline akh (Ode of the Devourer), Shadowsands gorilla akh (Ode of the Devourer)

==Patches==
The following documents behaviour between the Combat Style Modernisation update on 2 March, and any patches applied in following weeks.
* 30 March: Update:Blooming Burrow Returns!
* 16 March: Update:DailyScape Overhaul & Free Runemetrics for Members
* 9 March: Update:Combat Style Refinements & March Marketplace Drop

;Changes

==References==
{{reflist}}

{{Update overviews}}
