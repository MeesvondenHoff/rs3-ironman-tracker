# Splintering arrows

Bron: https://runescape.wiki/w/Splintering_arrows (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37261415 · 2026-11-13

{{Infobox Item
|name = Splintering arrows
|image =     
|release = 27 September 2021
|update = This Week In RuneScape: The Croesus Front
|members = Yes
|quest = No
|restriction = surface
|tradeable = Yes
|equipable = Yes
|stackable = Yes
|disassembly = Yes
|exchange=gemw
|value = 212
|destroy = Drop
|actions = Wield
|kept = reclaimable
|examine = Deadly arrows that shatter on impact. 
|weight = 0.00
|configname = egwd_bik_puncture_arrow
|id = 52289
}}

Splintering arrows are tier 95 arrows, obtained by attaching splintering arrow tips to elder headless shafts.

{{clear|left}}
==Combat stats==
{{Infobox Bonuses
|requirements = {{sc|ranged|95}}
|class = ranged
|slot = ammo
|tier = 95
|damage = 912.0
|style = Arrow
|attack_range = 1
}}

==Effects==
Splintering arrows have a passive effect, Splintered Spores, which does the following:
* All Ranged attacks apply a stack of Punctured with each hit (up to 250 stacks, for {{ticks|50}})
* Punctured stores 1% of your current ability damage per stack
** The damage stored is always your current ability damage - changing weapon to a different tier will store a different amount of damage, but won't change the previously stored damage
** At 250 stacks, adding another stack does not add more damage - but it does reset the duration and hits
* 1 tick after an ability finishes, 0.5× of the currently stored damage is dealt to the target
* 4 more hits are applied every 3 ticks, dealing 0.2×, 0.15×, 0.1×, and 0.05× stored damage (after the 5 hits of damage, there are {{ticks|37}} where the stacks are present on the target but deal no damage)
* Applying another stack refreshes the duration back to {{ticks|50}} and the next hit back to 0.5× stored damage
* Stacks or stored damage are not reduced or consumed when applied. Stacks and stored damage are only reset if they expire (or if the target dies).

Soul Split does not heal from the additional damage, and it also does not count towards experience gain.

As an arrow with a special effect, they can be used with chargebows like the Seren godbow, and will be consumed as normal. Like all ammo, damage will be scaled down to match the damage tier of the bow, if a bow below tier 95 is used.

==Creation==
{{Infobox Recipe
|members = Yes
|ticks = 2
|skill1 = Fletching
|skill1lvl = 95
|skill1boostable = yes
|skill1exp = 300.0
|mat1 = Splintering arrow tips
|mat1qty = 15
|mat2 = Elder headless shaft
|mat2qty = 15
|output1 = Splintering arrows
|output1img = 
|output1qty = 15
}}

==Disassembly==
{{Disassembly
|category =  arrows
|level = 47
}}

==Gallery==

==Update history==
{{UH|
* {{UL|type=update|update=Patch Notes: Part 2 - Combat Style Modernisation|date=2 March 2026}}
** Previous effect removed (was: all ranged abilities after using Greater Dazing Shot also apply Punctured. Punctured maximum stacks increased by 3)
** New effect:
*** All ranged attacks apply Punctured per hit (250 maximum stacks, for 50 ticks)
*** Punctured modified:
**** Now only applied by splintering arrows (Greater Dazing Shot removed)
**** Stores 1% of current ability damage each time a stack is applied
**** Deals 5 hits, starting 1 tick after an ability finishes and every 3 ticks thereafter, dealing 0.5×, 0.2×, 0.15×, 0.1×, and 0.05× the stored damage. Stacks and stored damage are not consumed when applied.
**** Applying a stack resets damage back to 0.5× and duration to 50 ticks.

* {{UL|type=update|update=This Week In RuneScape: The Croesus Front|date=27 September 2021}}
** Added to game.
}}

==Trivia==
* They are identical in appearance to black stone arrows.

{{Arrow}}
{{Croesus Front}}
