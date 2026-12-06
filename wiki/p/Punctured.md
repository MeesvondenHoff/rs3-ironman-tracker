# Punctured

Bron: https://runescape.wiki/w/Punctured (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37311557 · 2026-12-01

{{Infobox Buff
|version1 = Self
|version2 = Target
|name = Punctured
|image1 = Punctured.png
|image2 = Punctured (target status).png
|release = 2 May 2017
|update = Shattered Worlds
|members = Yes
|displayedon1 = Self
|displayedon2 = Target
|desc = Punctured<br>Total damage applied: {{Contrast|#ffffff|[number]}}.
|buffordebuff = Debuff
|cat = Offensive abilities
|priority = 60
|timer = No
|stacks = Yes
|configname = combatv2_sworlds_punctured_dummy_ability
|id = 1489
}}
Punctured is a status effect.

==Status effect info==
{{Infobox Buff details
|trigger = Applied to targets hit by any ranged attack if using splintering arrows, stacks up to 250 times
|duration = 
* 30 seconds (can be renewed by landing another ranged attack)
* Removed if the target dies
|effects = 
* Punctured stores 1% of your current ability damage
** The damage stored is always your current ability damage - changing weapon to a different tier will store a different amount of damage, but won't change the previously stored damage
** At 250 stacks, adding another stack does not add more damage - but it does reset the duration and hits
* 1 tick after the ability finishes, 0.5× of the currently stored damage is dealt to the target
* 4 more hits are applied every 3 ticks, dealing 0.2×, 0.15×, 0.1×, and 0.05× stored damage (after the 5 hits of damage, there are {{ticks|37}} where the stacks are present on the target but deal no damage)
}}

==Update history==
{{UH|
* {{UL|type=update|update=Patch Notes: Part 2 - Combat Style Modernisation|date=2 March 2026}}
** Greater Dazing Shot removed
** New effect:
*** All ranged attacks with splintering arrows apply Punctured per hit (250 maximum stacks, for 50 ticks)
*** Punctured modified:
**** Now only applied by splintering arrows (Greater Dazing Shot removed)
**** Stores 1% of current ability damage each time a stack is applied
**** Deals 5 hits, starting 1 tick after an ability finishes and every 3 ticks thereafter, dealing 0.5×, 0.2×, 0.15×, 0.1×, and 0.05× the stored damage. Stacks and stored damage are not consumed when applied.
**** Applying a stack resets damage back to 0.5× and duration to 50 ticks.

* {{UL|type=update|update=Combat Update & Thok's Smashing Buffs- This Week In RuneScape|date=4 March 2024}}
** Tooltip: Punctured<br>A perforating blow.<br>- {{contrast|#fff|100%}} of the total damage applied over {{contrast|#fff|9s}}.<br>- {{contrast|#fff|5}} hits.<br>- {{contrast|#fff|Damage over time}}.<br>→ Punctured<br>Total damage applied: {{Contrast|#ffffff|[number]}}.

* {{UL|type=update|update=This Week In RuneScape: The Croesus Front|date=27 September 2021}}
** Added interaction with splintering arrows.
*** Activating Greater Dazing Shot grants a buff that causes all attacks to applied Punctured stacks.

* {{UL|type=update|update=Shattered Worlds|date=2 May 2017}}
** Added to game.
*** Applied by Greater Dazing Shot
*** Inflicts 8–10% of the user's ability damage per stack every 1.8 seconds during its duration
*** First hit inflicts 40% of total damage, second hit 30%, third hit 15%, fourth hit 10%, fifth hit 5%.
*** Stacks up to 10 times
}}
