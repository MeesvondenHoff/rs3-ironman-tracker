# Combat beta (2023)

Bron: https://runescape.wiki/w/Combat_beta_(2023) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37189223 · 2026-09-28

{{redirect|Combat beta}}
{{Beta|status=removed}}
{{Infobox Beta
|name = Combat beta
|image = 
|release = 30 October 2023
|update = Combat Beta Launch & Community Hitlist Strike - This Week In RuneScape
|end =
|endupdate = 
|subject = Changes to melee, ranged and magic combat
}}
The 2023 combat beta was a beta version of RuneScape that is used to test proposed changes to melee, ranged and magic combat, implementing some of the mechanics that were changed for Necromancy.

The changes tested in the beta were implemented into the main game in an update on 4 March 2024.

The beta ran on dedicated beta servers accessible through the following links after having fully closed any existing launchers:
* <span class="jagex-launcher-beta-link">This link</span> when using Jagex Launcher
* [rs-launch://www.runescape.com/jav_config_beta.ws This link] when not using Jagex Launcher

After loading the client with the beta settings, the player's data was automatically imported to the beta. Any actions performed in the beta were not reflected in the main game. Players were able to re-import their data from the main game by clicking the "Import Save" button in the RuneScape Lobby when using the beta. Importing the data disables the button for 60 minutes; if using a Jagex Account, this delay is shared across all characters on that account.

==Tested changes==
The following changes are the changes that were implemented into the game upon the conclusion of the beta.

===Damage potential===
Hit chance is removed for all styles and instead, a damage scaler based on % chance to hit (e.g. 50% = do 50% of your damage instead of having a 50% chance to miss). Attacks will not land successfully with a damage potential less than 1%. (The new 1% threshold also applies to Necromancy, which was previously 25%.)

A number of hidden increases to hit chance are removed, primarily when using special attacks and ultimate abilities.

===Auto-attacks===
Auto-attacks have their damage range increased from 0-100% to 20-100%.

During the second update of the beta (Update:Combat Beta Update 2), auto-attacks for all styles were trialled as being like the Necromancy auto-attack: generating 9% adrenaline, incurring the global cooldown, and dealing 90-110% damage. It was decided this was unfavourable and removed in the next beta update (Update:Combat Beta : Next Step).

===Damage cap===
Damage cap is increased for all styles, from 10,000 (12,000 critical) to 30,000, regardless of whether the hit is a critical strike. A number of hit-cap increasing effects (like Erethdor's grimoire) are replaced with new effects.

===Critical strikes===
Implemented a simplified critical strike system for all styles.

Each style will have a 10% chance to critically strike. When you do land a critical strike, your damage is increased by your critical strike damage percentage which increases with your level. This uses the same formula as Necromancy for all styles. Melee uses the Strength level for this.

Critical strike chance can be improved with the same methods as before: certain abilities, the reaver's ring, Biting perk, etc.

{| class="wikitable"
! {{scm|Strength}}{{scm|Ranged}}{{scm|Magic}}<br>Level
! Critical strike damage
|-
| 1
| 20%
|-
| 20
| 25%
|-
| 30
| 30%
|-
| 40
| 35%
|-
| 50
| 40%
|-
| 60
| 45%
|-
| 70
| 50%
|-
| 80
| 50%
|-
| 90
| 50%
|-
| class="table-bg-grey" | 100
| class="table-bg-grey" | 50%
|-
| class="table-bg-grey" | 110
| class="table-bg-grey" | 50%
|-
| class="table-bg-grey" | 120
| class="table-bg-grey" | 50%
|}

Although the skills tab lists Critical Strike Damage unlocks at 100, 110 and 120, temporary skill boosts and virtual levels cannot be used to reach them and are thus unobtainable.

===Ability changes===
* All magic, ranged, and melee abilities and special attacks have their damage ranges 'squished'. Most of the time this kept the average damage of the ability the same, with the minimum hit higher and the maximum hit lower. This brings more consistent hits, and applies the new critical strike system more effectively.
* Several multi-hit damage no longer have secondary hits tied to the damage of prior hit(s): Snap Shot, Greater Ricochet, Snipe with enhanced nightmare gauntlets and enchantment of dread. These abilities now also interact with damage buffs as normal.
* The fixed damage per level granted by boosting strength, ranged, and magic above the base level (i.e. the 'potion bonus') is removed - note that increased levels still increase accuracy and damage, just not via two systems at once. Some damage ranges are slightly rebalanced as a result.
* Skewed damage rolling has been removed from all abilities (of note, Combust, Dismember, Fragmentation Shot), so they are equally likely to hit anywhere in the damage range, rather than disproportionately likely to hit the minimum damage.
* Abilities now respect the true center of the target - for example, abilities that hit the primary target and enemies within 1 tile of the target now correctly search in a 5x5 area of the center of a 3x3 target.
* Melee hit timings modified to better match animations.

====Ability changes list====
{| class="wikitable smalllistmargin mw-collapsible mw-collapsed"
|+ Uncollapse to see full changes →
! Ability
! Changes
! Average damage (difference)
|-
| {{ability link|Slice}}
|
* Damage range: 75-115% → 95-115%
| 105%, 147% while target is stunned (+10%, +14%)
|-
| {{ability link|Backhand}}<br>{{ability link|Kick}}
|
* Damage range: 20-100% → 65-75%
|70% (+10%)
|-
| {{ability link|Slaughter}}
|
* Damage range: 20-50% → 30-40%
| 175% (+30%)
|-
| {{ability link|Overpower}}
|
* Damage range: 200-400% → 270-330%
| 300%
|-
| {{ability link|Lesser Havoc}}
|
* Damage range: 20-120% → 95-115%
| 105% (+35%)
|-
| {{ability link|Havoc}}
|
* Damage range: 31.4-157% → 100-120%
|110% (+15.8%)
|-
| {{ability link|Forceful Backhand}}<br>{{ability link|Stomp (ability)}}
|
* Damage range: 40-200% → 120-140%
| 130% (+10%)
|-
| {{ability link|Lesser Smash}}
|
* Damage range: 20-120% → 95-115%
| 105% (+35%)
|-
| {{ability link|Smash}}
|
* Damage range: 31.4-157% → 100-120%
| 110% (+15.8%)
|-
| {{ability link|Barge}}
|
* Damage range: 25-125% → 75-95%
| 85% (+10%)
|-
| {{ability link|Greater Barge}}
|
* Damage increase per tick: 2-10% → 5-7%
* Damage range (fully charged): 45-225% → 125-165%
* Now uses correct animation
* Channelled abilities that are converted to damage-over-time now use the normal hit timings of the ability, rather than being forced to every 4 ticks
| 6% per tick, fully charged 145% (+10% fully charged)
|-
| {{ability link|Flurry}}
|
* Damage range (per hit): 18.8-94% → 60-70%
| 260%, 65% per hit (+34.4%, +8.6%)
|-
| {{ability link|Greater Flurry}}
|
* Damage range (per hit): 31.4-157% → 100-120%
* Now does full damage in both single- and multi-target
| 440%, 110% per hit (+63.2%, +15.8% single-target, +214.4%, +53.6% multi-target)
|-
| {{ability link|Lesser Sever}}
|
* Sever now takes the place of a 5.4s cooldown ability, as the cooldown of Fury has been increased
* Cooldown: 25 ticks → 9 ticks (15s → 5.4s)
* Damage range: 28.8-144% → 100-120%
| 110% (+24%)
|-
| {{ability link|Sever}}
|
* Sever now takes the place of a 5.4s cooldown ability, as the cooldown of Fury has been increased
* Cooldown: 25 ticks → 9 ticks (15s → 5.4s)
* Damage range: 37.6-188% → 110-130%
| 120% (+7.2%)
|-
| {{ability link|Hurricane}}
|
* Damage range: 66-219% → 120-150%
* Second hit: 84-161% → 135-165%
* Area damage now based on second hit damage range instead of first
| 285% primary target, 150% secondary targets (+20%, +7.5%)
|-
| {{ability link|Bladed Dive}}
|
* Damage range: 25-125% → 75-95%
| 85% (+10%)
|-
| {{ability link|Massacre}}
|
* Damage range: 37.6-188% → 100-120%
* Damage over time hit: 62.6% → 65%
| 435% (+8.9%)
|-
| {{ability link|Blood Tendrils}}
|
* Damage range (first hit): 36-180% → 100-120%
* Damage over time: 18-90% → 50-60%
* Additional hits from masterwork spear of annihilation now added to end of ability instead of start
| 330% (+6%)
|-
| {{ability link|Meteor Strike}}
|
* Damage range: 250-350% → 270-330%
| 300%
|-
| {{ability link|Punish}}
|
* Damage range: 50-100% → 75-95%
| 85% above half health, 212.5% below half health (+10%, +25%)
|-
| {{ability link|Lesser Dismember}}
|
* Damage range (per hit): 20-28.8% → 21-25%
| 115% (+8.3%)
|-
| {{ability link|Dismember}}
|
* Damage range (per hit): 20-37% → 25-31%
| 140% (+19.6%)
|-
| {{ability link|Fury}}
|
* No longer channeled, hits once
* Cooldown: 9 ticks → 25 ticks (5.4s → 15s)
* New damage range: 110-130%
* Now increases the critical strike chance of the next melee ability used by 25%
| 120%, (+25.8% for a 2-hit Fury, -27.6% for a 3-hit Fury)
|-
| {{ability link|Greater Fury}}
|
* Damage range: 31.4-157% → 120-140%
* Critical strike is now guaranteed on next melee ability (within 15s)
* Cooldown: 9 ticks → 25 ticks (5.4s → 15s)
| 130% (+35.8%)
|-
| {{ability link|Destroy}}
|
* Damage range (per hit): 37.6-188% → 120-140%
|520%, 130% per hit (+68.8%, +17.2%)
|-
| {{ability link|Quake}}
|
* Damage range: 43.8-219% → 130-160%
* Area hit: 37.6-188% → 110-140%
| 145% primary target, 125% secondary targets (+13.6%, +12.2%)
|-
| {{ability link|Berserk}}
|
* Now applies multiplicatively instead of additively
| {{NA}}
|-
| {{ability link|Cleave}}
|
* Damage range: 37.6-188% → 110-130%
| 120% (+7.2%)
|-
| {{ability link|Assault}}
|
* Damage range (per hit): 43.8-219% → 125-155%
| 560%, 140% per hit (+34.4%, +8.6%)
|-
| {{ability link|Decimate}}
|
* Damage range: 37.6-188% → 110-130%; if PvP target has a shield: 48-244% → 140-160%
| 120%, 150% if PvP target has a shield (+7.2%, +3.6%)
|-
| {{ability link|Pulverise}}
|
* Damage range: 250-350% → 270-330%
| 300%
|-
| {{ability link|Frenzy}}
|
* Damage range:
* First hit: 80-180% → 145-175%
* Second hit: 90-200% → 155-195%
* Third hit: 100-220% → 165-215%
* Fourth hit: 110-240% → 175-235%
| 730%, 160% first hit, 175% second hit, 190% third hit, 205% fourth hit (+120%, +30% per hit)
|-
| {{ability link|Chaos Roar}}
|
* Damage range: 20-130% → 85-105%
| 95% (+20%)
|-
| {{ability link|Piercing Shot}}
|
* Damage range (per hit): 35-55% → 45-55%
| 100%, 50% per hit, 130% while stunned (+10%, +5%, 13%)
|-
| {{ability link|Binding Shot}}<br>{{ability link|Demoralise}}
|
* Damage range: 20-100% → 65-75%
| 70% (+10%)
|-
| {{ability link|Snap Shot}}
|
* Damage range: 100-120% → 110-130%
* Second hit: 100-210% → 150-180%
* Damage of second hit is no longer tied to first hit
| 285%, 120% first hit, 165% second hit (+20%, +10%, +10%)
|-
| {{ability link|Deadshot}}
|
* Damage range: 37.6-188% → 110-130%
* Damage over time hit: 62.6% → 70%
| 470% (+44.2%)
|-
| {{ability link|Deadshot}} with igneous Kal-Xil/Zuk
|
* Damage range: 42-210% → 115-135%
* Damage over time unchanged (70%)
| 615% (-1%)
|-
| {{ability link|Tight Bindings}}<br>{{ability link|Rout}}
|
* Damage range: 40-200% → 120-140%
| 130% (+10%)
|-
| {{ability link|Lesser Snipe}}
|
* Damage range: 125-172% → 145-175%
| 160% (+16.5%)
|-
| {{ability link|Snipe}}
|
* Damage range: 125-219% → 160-210%
| 185% (+13%)
|-
| {{ability link|Lesser Dazing Shot}}
|
* Damage range: 20-120% → 95-115%
| 105% (+35%)
|-
| {{ability link|Dazing Shot}}
|
* Damage range: 31.4-157% → 95-115%
* Target loses 10% hit chance for the next 4.2 seconds (not cleared on hit anymore)
| 105% (+10.8%)
|-
|{{ability link|Greater Dazing Shot}}
|
* Damage range: 31.4-157% → 95-115%
* Target loses 10% hit chance for the next 4.2 seconds (not cleared on hit anymore)
* Punctured damage range: 5.8%-7.4%  → 8%-10%.
* Punctured damage per hitsplat: 7/15, 5/15, 2/15, 1/15 → 40%, 30%, 15%, 10%, 5% of total damage.
* Punctured Tooltip now displays total damage.
| 105%, 9% per stack of Punctured (+10.8%, +2.4%)
|-
| {{ability link|Lesser Needle Strike}}
|
* Damage range: 20-120% → 95%-115%
| 105% (+35%)
|-
| {{ability link|Needle Strike}}
|
* Damage range: 31.4-157% → 95%-115%
| 105% (+10.8%)
|-
| {{ability link|Lesser Fragmentation Shot}}
|
* Damage range (per hit): 20-28.8% → 21-25%
| 115% (+8.3%)
|-
| {{ability link|Fragmentation Shot}}
|
* Damage range (per hit): 20-37% → 25-31%
| 140% (+19.6%)
|-
| {{ability link|Rapid Fire}}
|
* Damage range (per hit): 18.8-94% → 65-75%
| 560%, 70% per hit (+108.8%, +13.6%)
|-
| {{ability link|Ricochet}}
|
* Damage range: 20-100% → 65-75%
| 70% (+10%)
|-
| {{ability link|Greater Ricochet}}
|
* Damage range: 20-100% → 65-75%
* First 2 additional hits: 10-50% → 30-40%
* Further hits (Caroming): 5-15% → 10-15%
| 140% without Caroming, 190% with caroming (+20%, +30%)
|-
| {{ability link|Bombardment}}
|
* Damage range: 43.8-219% → 130-150%
| 140% (+8.6%)
|-
| {{ability link|Salt the Wound}}
|
* Damage range: 37.6-188% → 110-130%
* Additional damage per Punctured stack: 3.6-18% → 4-20%
| 120% plus 12% per stack of Punctured (+7.2%, +1.2%)
|-
| {{ability link|Incendiary Shot}}
|
* Damage range: 250-350% → 270-330%
| 300%
|-
| {{ability link|Corruption Shot}}
|
* Damage range (initial hit): 33-100% → 60-80%
| 210% (+10%)
|-
| {{ability link|Shadow Tendrils}}
|
* Damage range: 66-500% → 150-300%
* Guaranteed critical strike
* Guaranteed to hit self 5 times
| 225% not including critical damage modifier (-49.2%)
|-
| {{ability link|Unload}}
|
* Damage range:
* First hit: 80-180% → 130-150%
* Second hit: 90-200% → 150-170%
* Third hit: 100-220% → 170-190%
* Fourth hit: 110-240% → 190-210%
| 680%, 140% first hit, +20% per hit (+70%, +10%, +5%)
|-
| {{ability link|Wrack}}
|
* Damage range: 40-140% → 90-110%
| 100% (+10%)
|-
| {{ability link|Wrack and Ruin}}
|
* Damage range: 60-300% → 180-220%
| 200% (+20%)
|-
| {{ability link|Asphyxiate}}
|
* Damage range (per hit): 37.6-188% → 110-130%
| 480%, 120% per hit (+28.2%, +7.2%)
|-
| {{ability link|Impact}}<br>{{ability link|Shock}}
|
* Damage range: 20-100% → 65-75%
| 70% (+10%)
|-
| {{ability link|Omnipower}}
|
* Damage range: 200-400% → 270-330%
| 300%
|-
| {{ability link|Omnipower}} with igneous Kal-Mej/Zuk
|
* Damage range (per hit): 90-180% → 120-150%
| 540%, 135% per hit
|-
| {{ability link|Deep Impact}}<br>{{ability link|Horror}}
|
* Damage range: 40-200% → 120-140%
| 130% (+10%)
|-
| {{ability link|Lesser Dragon Breath}}
|
* Damage range: 28.8-144% → 85-105%
* Now disables protection prayers in PvP for 5.4s.
| 95% (+9%)
|-
| {{ability link|Dragon Breath}}
|
* Damage range: 37.6-188% → 110-130%
| 120% (+7.2%)
|-
| {{ability link|Lesser Sonic Wave}}
|
* Damage range: 24-120% → 95-115%
| 105% (+33%)
|-
| {{ability link|Sonic Wave}}
|
* Damage range: 31.4-157% → 95-115%
| 105% (+10.8%)
|-
| {{ability link|Greater Sonic Wave}}
|
* Damage range: 60-170% → 115-135%
* Renamed the 'Flow' buff to 'Greater Flow' (distinguishing it from the 'Flow' from non-greater Sonic Wave)
| 125% (+10%)
|-
| {{ability link|Lesser Concentrated Blast}}
|
* Damage range (per hit): 12-60% → 45-55%
| 135%, 45% per hit (+27%, +9%)
|-
| {{ability link|Concentrated Blast}}
|
* First hit: 15-75% → 45-55%
* Second hit: 16.4-82% → 50-60%
* Third hit: 17.8-89% → 55-65%
* Clarified critical strike increase only applies to next Magic attack
| 165%, 50% first hit, 55% second hit, 60% third hit (+17.4%, +5%, +5.8%, +6.6%)
|-
| {{ability link|Greater Concentrated Blast}}
|
* First hit: 15.8-79% → 45-55%
* Second hit: 17.8-89% → 51-61%
* Third hit: 19.8-99% → 57-67%
* Clarified critical strike increase only applies to next Magic attack
| 168%, 50% first hit, 56% second hit, 62% third hit (+7.8%, +2.6% per hit)
|-
| {{ability link|Lesser Combust}}
|
* Damage range (per hit): 20-28.8% → 21-25%
| 115% (+8.3%)
|-
| {{ability link|Combust}}
|
* Damage range (per hit): 20-37% → 25-31%
| 140% (+19.6%)
|-
| {{ability link|Detonate}}
|
* Damage range (per charge): 20-70% → 45-55%
* Damage range (max): 100-350% → 225-275%
| 250% max, 50% per charge (+25%, +5%)
|-
| {{ability link|Chain}}<br>{{ability link|Greater Chain}}
|
* Damage range: 20-100% → 65-75%
| 70% (+10%)
|-
| {{ability link|Wild Magic}}
|
* Damage range (per hit): 50-215% → 125-155%
| 280%, 140% per hit (+15%, +7.5%)
|-
| {{ability link|Magma Tempest}}
|
* Damage range (per hit): 5-19% → 23-27%
* Targeted version now applies an auto-attack delay when cast
| 220%, 27.5% per hit (+124%, +15.5%)
|-
| {{ability link|Metamorphosis}}
|
* Damage bonus: 62.5% → 66% (PvP: 31% → 33%)
| {{NA}}
|-
| {{ability link|Corruption Blast}}
|
* Damage range (initial hit): 33-100% → 60-80%
| 210% (+10%)
|-
| {{ability link|Smoke Tendrils}}
|
* Damage range:
* First hit: 20-100% → 55-65%
* Second hit: 25-125% → 65-85%
* Third hit: 30-150% → 75-105%
* Fourth hit: 40-200% → 85-125%
* Guaranteed critical strike
| 330%, 60% for the first hit with 15% added per hit, not including critical strike damage (-15% total, +0%, +0%, +0%, -15% per hit)
|-
| {{ability link|Tsunami}}
|
* Damage range: 200-300% → 225-275%
| 250%
|-
| {{ability link|Surge}}<br>{{ability link|Escape}}<br>{{ability link|Dive}}
|
* Can be cast during the global cooldown
* No longer generate adrenaline
* Now labelled 'Ability' instead of 'Basic Ability'
| {{NA}}
|-
| {{ability link|Sacrifice}}
|
* Damage range: 20-100% → 65-75%
| 70% (+10%)
|-
| {{ability link|Tuska's Wrath}}
|
* Damage range: 30-110% → 75-85%
* Empowered hit unchanged
| 80% (+10%)
|-
| {{ability link|Storm Shards}}
|
* Damage range: 75-95% → 80-90%
| 85%
|-
| {{ability link|Onslaught}}
|
* Damage range: 50-150% → 100-120%
| 110% (+10%)
|-
| {{ability link|Sunshine}}<br>{{ability link|Greater Sunshine}}<br>{{ability link|Death's Swiftness}}<br>{{ability link|Greater Death's Swiftness}}
|
* Animation now accurately shows the full range (currently not applied to ability overrides)
| {{NA}}
|}

====Special attacks and passive changes====
{| class="wikitable smalllistmargin mw-collapsible mw-collapsed"
|+ Uncollapse to see full changes →
! Item
! Special attack
! Changes
|-
| {{plink|Noxious longbow}}<br>{{plink|Noxious scythe}}<br>{{plink|Noxious staff}}
| Mirrorback
|
* Summoned spider's lifepoints increased to 10,000 (from 3,000)
* Now reduces incoming damage even without a target to reflect to
|-
| {{plink|Abyssal vine whip}}
| Vine Call
|
* Removed previous special attack
* New special: Initial hit and a 10-hit poison damage-over-time effect to a single target
* Initial hit: 100-120%
* Damage over time (per hit): 20-30%
|-
| {{plink|Abyssal whip}}
| Energy Drain
|
* Damage range: 20-100% → 55-65%
|-
| {{plink|Ancient mace}}
| Favour of the War God
|
* Damage range: 40-200% → 110-130%
|-
| {{plink|Armadyl godsword}}
| Armadyl's Judgement
|
* Damage range: 95-375% → 360-440%
* Damage increased to be closer to dragon claws
|-
| {{plink|Bandos godsword}}<br>{{plink|Superior honourable kyzaj}}<br>{{plink|Superior bloodied kyzaj}}
| Warstrike
|
* Damage range: 90-350% → 200-240%
* Now reduces all of the target's stats rather than one at a time
* Removed secondary modifier applied as a curse
|-
| {{plink|Barrelchest anchor}}
| Sunder
|
* Damage range: 75-150% → 110-130%
* Randomness removed; now always applies +4 affinity and reduces targets' damage dealt
|-
| {{plink|Bone dagger}}
| Backstab
|
* Damage range: 80-200% → 130-150%
|-
| {{plink|Brackish blade}}
| 'Rum'ify
|
* Now copies the 'Liquefy' special attack of the brine sabre rather than having a separate but similar special attack
|-
| {{plink|Brine sabre}}<br>{{plink|Brackish blade}}
| Liquefy
|
* Damage range: 20-100% → 110-130%
* Removed underwater restriction
* Stat boost now 3 + 10% (no longer based on damage dealt)
|-
| {{plink|Darklight}}
| Weaken
|
* Damage range: 20-100% → 55-65%
* Stat reduction: 1 + 5% of levels → 6% of levels
|-
| {{plink|Dragon 2h sword}}
| Powerstab
|
* Damage range: 230-350% → 260-320%
|-
| {{plink|Dragon battleaxe}}
| Rampage
|
* Damage buff changed to multiplicative (was additive)
* Necromancy stat reduction effect added
* Removed hidden debuff that increased incoming hit chance
|-
| {{plink|Dragon claw}} and {{plink|Off-hand dragon claw}}
| Slice & Dice
|
* First hit damage range: 92-300% → 160-200%
* Second hit: 46-150% → 80-100%
* Third and fourth hits: 23-75% → 40-50%
|-
| {{plink|Dragon dagger}}
| Draconic Puncture
|
* Damage range (per hit): 85-165% → 110-140%
* Renamed from 'Puncture' to 'Draconic Puncture'
|-
| {{plink|Dragon halberd}}
| Sweep
|
* Damage range: 50-190% → 105-135%
|-
| {{plink|Dragon hatchet}}<br>{{plink|Crystal hatchet}}
| Clobber
|
* Damage range: 50-150% → 90-110%
|-
| {{plink|Dragon longsword}}
| Draconic Cleave
|
* Damage range: 90-410% → 250-290%
* Removed hit cap raising effect, average damage increased to compensate
|-
| {{plink|Dragon mace}}
| Draconic Blow
|
* Damage range: 150-310% → 210-250%
* Renamed from 'Shatter' to 'Draconic Blow'
|-
| {{plink|Dragon scimitar}}
| Draconic Slash
|
* Damage range: 50-210% → 210-250%
* Renamed from 'Sever' to 'Draconic Slash'
|-
| {{plink|Ek-ZekKil}}
| Igneous Cleave
|
* Damage range (initial hit): 62-190% → 110-140%
* Bleed initial damage:  30-105% → 60-75%
|-
| {{plink|Granite maul}}
| Quick Smash
|
* Damage range: 35-176% → 100-120%
|-
| {{plink|Keenblade}}
| Aimed Strike
|
* Damage range: 110-150% → 130-150%
* Adrenaline: 75% → 35%
* Hit chance bonus: 25% → 20%
* Renamed from 'Critical Strike' to 'Aimed Strike'
|-
| {{plink|Korasi's sword}}
| Disrupt
|
* Damage range: 120-320% → 200-240%
* Dominion Tower and quest versions now copy the special attack from the reward version
* Added walk merge animation (no longer stalls movement)
|-
| {{plink|Rune claws}} and {{plink|Rune off hand claws}}
| Impale
|
* Damage range: 90-150% → 110-130%
|-
| {{plink|Saradomin godsword}}
| Healing Blade
|
* Damage range: 75-275% → 160-190%
|-
| {{plink|Saradomin sword}}
| Saradomin's Lightning
|
* Damage range (per hit): 35-175% → 250-290%
* Both hits are now magic damage
* Increased damage
|-
| {{plink|Statius's warhammer}}
| Obliterate
|
* Damage range: 88-208% → 140-160%
* Renamed from 'Smash' to 'Obliterate'
|-
| {{plink|Vesta's longsword}}
| Feint
|
* Damage range: 50-300% → 230-270%
|-
| {{plink|Vesta's spear}}
| Spear Wall
|
* Damage range: 15-75% → 90-110%
* Damage reduction now applies even without a target to reflect to
|-
| {{plink|Zamorak godsword}}
| Ice Cleave
|
* Damage range: 75-275% → 160-190%
|-
| {{plink|Zaros godsword}}
| Blackhole
|
* Damage range: 25-50% → 35-45%
|-
| {{plink|Dark ice shard}}
| Frost (passive)
|
* Removed previous passive effect, set effect, and special attack
* New passive effect named 'Frost': Attacks have a 5% to apply a 'Primordial Ice' stack (stacks up to 10).
|-
| {{plink|Dark ice sliver}}
| Chill (passive)
|
* Removed previous passive effect, set effect, and special attack
* New passive effect named 'Chill': Attacks have a 1% to apply a 'Primordial Ice' stack (stacks up to 10). Whenever a Primordial Ice stack is applied, gain 'Frostblades' buff for 6 seconds. With Frostblades active, attacks deal an additional 24% of your ability damage stat on-hit
|-
| {{plink|Dark Shard of Leng}}
| Endless Frost (passive)
|
* Removed previous passive effect, set effect, and special attack
* New passive effect named 'Endless Frost': Attacks have a 10% to apply a 'Primordial Ice' stack (stacks up to 10).
|-
| {{plink|Dark Sliver of Leng}}
| Boundless Chill (passive)
|
* Removed previous passive effect, set effect, and special attack
* New passive effect named 'Boundless Chill': Attacks have a 2% to apply a 'Primordial Ice' stack (stacks up to 10). Whenever a Primordial Ice stack is applied, gain 'Frostblades' buff for 9 seconds. With Frostblades active, attacks deal an additional 24% of your ability damage stat on-hit
|-
| {{plink|Dark ice shard}}<br>{{plink|Dark Shard of Leng}}
| Icy Tempest (special attack)
|
* Removed previous effect
* New special attack:
** 30% adrenaline cost, reduced by 12% per stack of Primordial Ice
** Hits primary target for 100-120%
** Hits primary and surrounding targets for 150-180%
** Consumes all Primordial Ice stacks
** Each Primordial Ice stack consumed increases damage by 20%
** 15s cooldown
** Both the tier 85 dark ice shard and tier 95 dark shard of leng have access to the special attack
|-
| {{plink|Magic shortbow}}
| Twin fang
|
* Damage range (per hit): 56-200% → 115-145%
* Adrenaline: 55% → 50%
* Renamed from Snap-Shot
|-
| {{plink|Magic shieldbow|pic=Magic longbow}}<br>{{plink|Magic composite bow}}
| Powershot
|
* Damage range: 140-300% → 210-230%
* Hitchance bonus: 20% → 40%
|-
| {{plink|Guthix bow}}
| Balanced Shot
|
* Damage range: 30-150% → 170-190%
* Second shot (Guthix arrows): 20% chance of 30-150% → 100% of 55-65%
* Adrenaline: 55% → 35%
* Heal 100% of damage over 60s → Heal 60% of damage over 15s
* Heal cap of 400 removed
|-
| {{plink|Saradomin bow}}
| Restorative Shot
|
* Damage range: 20-100% → 135-145%
* Second shot (Saradomin arrows): 20% chance of 20-100% → 100% of 55-65%
* Adrenaline: 55% → 30%
* Heal 200% of damage over 60s → Heal 100% of damage over 15s
* Heal cap of 400 removed
|-
| {{plink|Zamorak bow}}
| Destructive Shot
|
* Damage range: 40-200% → two hits of 160-180%
* Extra shot (Zamorak arrows): 20% chance of 20-100% → 100% of 55-65%
* Adrenaline: 55% → 40%
* Renamed from 'Twin Shot' to 'Destructive Shot'
|-
| {{plink|Zanik's crossbow}}
| Defiance
|
* Damage range: 70-150% → 225-275%
* Additional damage in PvP simplified to be +10% for each active prayer
* Adrenaline: 50% → 40%
|-
| {{plink|Hand cannon}}
| Aimed Shot
|
* Damage range: 30-200% → 300-360%
* Adrenaline: 50% → 35%
|-
| {{plink|Eldritch crossbow}}
| Split Soul
|
* Soul Split icon now visually changes while active
* Audio cue added when the effect ends
|-
| {{plink|Quickbow}}
| Twin Shot
|
* Damage range (per hit): 55-75% → 55-65%
* Adrenaline: 75% → 35%
* Hitchance increase: 25% → 50%
|-
| {{plink|Seercull}}
| Soulshot
|
* Damage range: 20-100% → 100-120%
* Adrenaline: 60% → 50%
* Damage is now increased by 2% per Magic level of the target
* Drains 5% of the target's Magic level instead of scaling by damage dealt
|-
| {{plink|Decimation}}
| Locate
|
* Adrenaline: 50% → 35%
|-
| {{plink|Morrigan's javelin}}
| Phantom Strike
|
* Damage range: 24-120% → 120-140%
* Bleed damage: old effect replaced with deals 5 hits of 30-40%
* Bleed effect now applies in PvM
|-
| {{plink|Morrigan's throwing axe}}
| Hamstring
|
* Damage range: 24-120% → 150-170%
* No longer drains run energy
* Prevents target from using movement abilities for 10.2 seconds
|-
| {{plink|Strykebow}}
| Dark Burn (passive)<br>Deep Burn (special attack)
|
* Passive now stores 50% of damage taken (removed damage thresholds where the amount stored would change)
* Special attack unleashes 12.5% stored damage (was 2.5%)
* Special attack damage over time is dealt every 1.2s instead of 0.6s
* Special attack deals a new initial hit of 180-210% ability damage
|-
| {{plink|Bow of the Last Guardian}}
| Perfect Equilibrium (passive)<br>Balance by Force (special attack)
|
* Base damage: 8-14% → 12-16%
* Stored damage hit: 25-60% → 30-40%
* Special attack damage: 175-375% → 235-255% (-30%)
* Damage stored is now calculated before critical hits; Perfect Equilibrium's hit itself can still be critical
* Buff priority increased, bringing it closer to the front of the buff bar
* Buff no longer hidden at 0 stacks, only when bow is unequipped
* Buff is no longer redrawn when special attack is used, preventing it from shifting position
* Special attack duration is now its own buff icon
|-
| {{plink|Seren godbow}}
| Crystal Rain
|
* Damage range (base hit): 80-200% → 125-155%
|-
| {{plink|Rune throwing axe}}
| Chain-hit
|
* Damage range (per hit): 20-100% → 55-65%
|-
| {{plink|Dark bow}}
| Descent of Darkness / Descent of Dragons
|
* Damage range (per hit): 148-338% → 215-265%
|-
| {{plink|Ruby bolts (e)}}<br>{{plink|Ruby bakriminel bolts (e)}}
| Blood Forfeit
|
* Removed previous effect
* Increases the damage of the hit by 25-125% ability damage based on the target's current life points
* Deals 5% of your life points as recoil damage
* Static 5% activation chance
|-
| {{plink|Wen arrow}}
| Icy Chill & Icy Precision
|
* Special attacks now also consume Icy Chill
* Adjusted base damage and hit chance increase for each Icy Precision stack:
** Threshold abilities: 2% → 3%
** Special attacks: 0% → 3%
** Ultimate abilities: unchanged 3%
|-
| {{plink|Armadyl battlestaff}}
| Tempest of Armadyl
|
* Damage range (per hit): 18-90% → 50-60%
|-
| {{plink|Fractured Staff of Armadyl}}
| Instability
|
* Damage range (initial hit): 49.6-200% → 120-140%
* Time strikes: 60-120% → 90-110%
|-
| {{plink|Guthix staff}}
| Claws of Guthix
|
* Damage range: 140-300% → 200-240%
|-
| {{plink|Iban's staff}}
| Iban Blast
|
* Damage range: 130-250% → 320-380%
* Adrenaline: 25% → 50%
|-
| {{plink|Mindspike|pic=Mindspike (air)}}
| Rune Flame
|
* Damage range: 110-150% → 120-140%
* Adrenaline: 75% → 35%
|-
| {{plink|Penance trident}}
| Reap
|
* Damage range: 60-200% → 270-310%
* Adrenaline: 50% → 45%
* Now refunds 20% adrenaline if it kills the target
|-
| {{plink|Saradomin staff}}
| Saradomin Strike
|
* Damage range: 140-300% → 200-240%
|-
| {{plink|Obliteration}}
| Devour
|
* Adrenaline: 100% → 50%
* Debuff duration: 10.2s → 15s
* Now has an initial hit of 200-240%
* Code cleanup: debuff more consistent and applies to more places
|-
| {{plink|Staff of darkness}}
| Power of Darkness
|
* Added buff/debuff icon
* Damage is reduced even with no target
|-
| {{plink|Staff of Sliske}}
| From the Shadows
|
* Damage range (per hit): 20-100% → 55-65%
|-
| {{plink|Zamorak staff}}
| Flames of Zamorak
|
* Damage range: 140-300% → 200-240%
|-
| {{plink|Zuriel's staff}}
| Miasmic Barrage
|
* Damage range: 90-350% → 200-240%
* Adrenaline: 100% → 50%
* Code cleanup to make debuff more consistent
|}

===Channelled abilities===
* Channelled abilities now show a channel bar above the player
* Channelled ability 'buff' icons removed
* Channelled abilities cast when out of range now reliably cause the player to run into range and cast it
* Fixed issues with revolution being slow to act after channelled abilities
* Melee channelled abilities now allow movement as long as the player remains within attack range.

===Tooltips===
All melee, ranged, magic, and constitution ability tooltips are updated:
* In general, more accurate and specific
* Keywords highlighted and icons added
* Adrenaline consumption displayed on threshold abilities
* Actual damage values shown when wearing appropriate weaponry
* Guidelines codified

===Hitsplats===
* Hitsplats fade faster (1.4s reduced to 1.2s)
* New hitsplats now always replaced older hitsplats if all hitsplat slots are full

===Action bar===
* Action bar slots (with any contents, except empty slots) now briefly outline in gold when interacted with via clicking or a keybind
* Action bar slots now show the cooldown as text in the center of the ability, in seconds (this can be toggled back to the top-right, or off, in Settings → Combat & Action Bar → Action Bar)
** The global cooldown is no longer shown in text
* The flash that occurs at the end of global cooldown has been removed
* The flash after switching weapons has been removed
* Action bar slots that are not affected by the global cooldown no longer show it - e.g. slots containing items, teleports, or non-global cooldown abilities like Surge
* Reduced font size of keybind text on action bar slots
* Shortened modifier keys on action bar slots: alt → a, shift → s, ctrl → c

===Equilibrium===
* Equilibrium aura effect redesigned: now increases ability damage by 12% but prevents critical strikes
* The perk, originally called Equilibrium, redesigned and renamed to Eruptive:
** Increases ability damage by 0.5% per rank
** Applies to the stat itself, so damage-over-time abilities, poison, etc are all affected

===Bugfixes and minor changes===
* The Shadow's Grace relic and Mobile perk no longer cause Barge, Greater Barge, and Bladed Dive to generate half adrenaline
* Fixed issues with Guthix's Blessing ability and Brief Respite perk calculating incorrectly
* War's Retreat combat dummy now correctly plays a flinch animation for every hit
* Targets hit by Greater Chain will now take the additional hits from a Wrack and Ruin-empowered Combust.

==Intra-beta changes==
Some changes were trialled during the betas that were eventually changed again or reverted.

* Anticipation was trialled as a non-global cooldown ability, like Surge. This was removed in the next beta patch.
* The Necromancy basic attack system was applied to all styles, making basic attacks generate 9% adrenaline, deal 90-110% ability damage, and trigger the global cooldown. This was removed in the next beta patch.
* The bow of the last guardian passive effect and special attack went through several revisions.
* The dark shard of leng, dark sliver of leng, dark ice shard, and dark ice sliver passive effect and special attack went through several revisions.

==Restrictions==
Clan Chat and Grand Exchange are disabled on the beta servers.

Players are not able to trade (either directly or by dropping them) or lend certain high-value items including:
* Blue hallowe'en mask
* Blue partyhat
* Christmas cracker
* Easter egg
* Green hallowe'en mask
* Green partyhat
* Pumpkin
* Purple partyhat
* Red hallowe'en mask
* Red partyhat
* Santa hat
* White partyhat
* Yellow partyhat

==Update history==
{{UH|
* {{UL|type=update|update=|date=26 March 2024}}
** Shut down

* {{UL|type=update|update=Combat Beta Update 5|date=13 February 2024}}
** Updated.

* {{UL|type=update|update=Combat Beta Update 4|date=8 February 2024}}
** Updated.

* {{UL|type=update|update=Combat Beta : Next Step|date=25 January 2024}}
** Updated.

* {{UL|type=update|update=Combat Beta Update 2|date=14 December 2023}}
** Updated.

* {{UL|type=update|update=Combat Beta Updates|date=2 November 2023}}
** Updated.

* {{UL|type=update|update=Combat Beta Launch & Community Hitlist Strike - This Week In RuneScape|date=30 October 2023}}
** Started.
}}

{{Betas}}
