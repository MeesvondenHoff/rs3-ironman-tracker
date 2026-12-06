# Essence Corruption

Bron: https://runescape.wiki/w/Essence_Corruption (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37312292 · 2026-12-01

{{Infobox Buff
|name = Essence Corruption
|image = Essence Corruption.png
|release = 22 July 2024
|update = Sanctum of Rebirth Launch Week - This Week In RuneScape
|members = Yes
|displayedon = Self
|desc = Essence Corruption<br>- 1+  Essence Corruption stack: Damage over time abilities have a 30% chance to become empowered, dealing all of their damage immediately and refreshing their cooldown.<br>- 10+  Essence Corruption stacks: {{Contrast|t=Magic damage|c=#3366FF}} deals 300% of  Essence Corruption stacks + 100% of your  Magic stat as bonus damage.<br>- 25+  Essence Corruption stacks: Basic abilities generate an additional 6%  {{Contrast|t=Adrenaline|c=#DEAC18}} over 3.6s.
|buffordebuff = Buff
|cat = Offensive abilities
|priority = 80
|timer = Yes
|stacks = Yes
|configname = combatv2_buff_magic_devourer_t95_passive_stacks
|id = 50083
}}
Essence Corruption is a status effect.

==Status effect info==
{{Infobox Buff details
|trigger = Gain a stack every hitsplat from Combust, Corruption Blast, and Soulfire while having the Roar of Awakening or Ode to Deceit or their augmented variants equipped, up to 100 stacks.
|duration = 30 seconds from last hitsplat that generates stacks, or would generate if the player had less than 100 stacks while having the Roar of Awakening or Ode to Deceit or their augmented variants equipped. Unequipping both weapons does not end the duration early, and remembers the stacks the player had.
|effects =
* 1–100 stacks: Damage-over-time abilities have a 30% chance to deal all of their hitsplats at once and remove their cooldown while having the Roar of Awakening or Ode to Deceit or their augmented variants equipped.
* 10–100 stacks: Magic hits' damage is increased by the sum of number of stacks times 3 and player's Magic level while having the Roar of Awakening or Ode to Deceit or their augmented variants equipped. The additional damage is applied as soon as the player reaches 10 stacks, and is calculated after a stack is gained if a damage-over-time effect is currently in effect. This additional damage does not get applied if the player unequips both weapons.
* 25–100 stacks: Basic abilities generate additional 1% adrenaline each tick while having the Roar of Awakening or Ode to Deceit or their augmented variant equipped for 3.6 seconds for a total of 6% additional adrenaline. This additional adrenaline generated will end early if the player unequips both weapons within the duration. If another basic ability is used within the 3.6-second uptime, the effect is refreshed and any left over adrenaline gains are lost, including the 1% adrenaline the player would have gained for the tick the second basic ability was used on. For example, if a player uses two basic abilities back to back, 1.8 seconds apart, they would only gain 2% additional adrenaline from the first ability, or 1.2 seconds worth of the additional adrenaline.
}}

==Incompatible damage-over-time effects==
The following effects do not generate Essence Corruption stacks:
* The 10% chance burn effect from the Dragon Breath ability whilst wearing a Dragon Rider amulet
* Magma Tempest
* Devourer's Contagion

==Interactions with other effects==
When used in conjunction with Chain/Greater Chain, any time a target triggers the empowered effect of the damage-over-time abilities will remove the cooldown of that ability. When combined with the increased number of targets from Greater Chain, this allows the player a very consistent way to remove damage-over-time cooldowns given enough targets.

Various items like god books that have their own magic hitsplat effects will have their magic damage increased when at 25 or more stacks. Items that increase the player's damage will not affect how much damage is added by Essence Corruption.
*  Critical strikes do not boost the added damage.
* Damage increases from Scripture of Ful or Scripture of Amascut do not increase the added damage of Essence Corruption. The added damage is applied to the end value.
* Scripture of Jas stores the added damage from Essence Corruption and also applies the added damage again at the end when the Time Rift closes.
* Scripture of Wen, Scripture of Amascut, and all other god books that deal magic damage will receive the added damage from Essence Corruption.
* Sunshine does not affect the added damage from Essence Corruption.
* The healing from Soulsplit is not boosted from the added damage from Essence Corruption.
* If Corruption Blast becomes empowered via Essence Corruption to deal all of its damage at once, it will spread to nearby targets.
* Combust, Corruption Blast, and Soulfire are still damage over time effects when becoming empowered via Essence Corruption to deal all of their damage at once, and therefore will overwrite their existing effects if one is already active on the same target.
** Using the damage over time abilities at 0 stacks does not trigger the empowered effect to deal all of their damage at once and remove their cooldown. This effect is rolled before a stack is gained from the damage over time hit, not after.

==Graphical updates==
{{GU|subject=status
|{{GUL|date=30 May 2024|update=T95 Magic Dual Wield Beta|img=Essence Corruption (beta).png|name=Essence Corruption}}
|{{GUL|date=22 July 2024|update=Sanctum of Rebirth Launch Week - This Week In RuneScape|img=Essence Corruption.png|name=Essence Corruption}}
}}

==Update history==
{{UH|
* {{UL|type=update|update=Patch Notes: Part 2 - Combat Style Modernisation|date=2 March 2026}}
** Magic damage bonus effect:
*** Required stacks: 25 → 10
*** Damage bonus: Magic level + number of stacks → Magic level + 3 × number of stacks
** Adrenaline buff effect:
*** Required stacks: 50 → 25
*** Adrenaline generated: 0.5% per tick for 6 ticks → 1% per tick for 6 ticks

* {{UL|type=hidden|update=Eclipse of the Heart Launches Today - This Week In RuneScape|date=28 July 2025}}
** Added timer.

* {{UL|type=update|update=Sanctum of Rebirth Launch Week - This Week In RuneScape|date=22 July 2024}}
** Added to game.
*** Tooltip: "Essence Corruption" → Current format
*** Icon updated

* {{UL|type=beta|update=T95 Magic Dual Wield Beta|date=30 May 2024}}
** Added to beta.
}}

==Trivia==
* The beta icon for Essence Corruption was the quest icon for Hazeel Cult.
