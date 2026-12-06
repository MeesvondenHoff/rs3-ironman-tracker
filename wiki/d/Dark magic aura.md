# Dark magic aura

Bron: https://runescape.wiki/w/Dark_magic_aura (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37247669 · 2026-11-13

{{Redirect|Magic aura}}
{{Deleted content|update=March's Month Ahead & Combat Style Modernisation}}
{{Infobox Item
|name = Dark magic aura
|image = 
|release = 6 December 2011
|update = Loyalty Programme - Batch 3
|removal = 2 March 2026
|removalupdate = Patch Notes: Part 2 - Combat Style Modernisation
|members = Yes
|quest = No
|tradeable = No
|stacksinbank = No
|equipable = Yes
|stackable = No
|disassembly = No
|options = Destroy
|options_equipped = Manage auras, Aura time remaining, Deactivate
|value = 1
|alchable = No
|destroy = Are you sure you want to destroy this item? You can get a replacement from the Loyalty Shop.
|kept = always
|examine = When attacking you have a chance to inflict corrupting damage on an opponent.
|weight = 0.001
|configname = aura_darkmagic
|id = 22891
}}

Dark magic was a tier-3 aura that could be bought from War's Wares for 12,500 Marks of War. This aura was disabled and could no longer be purchased from 2 March 2026 as part of the Combat Style Modernisation update. All remaining auras, as well as the aura slot were removed from the game on 13 April 2026 as part of the Aura Overhaul update.

When activated, any damaging attack, including bleeds and all four combat styles but excluding poison, had an estimated 13% chance of inflicting a corrupting effect that dealt damage of the same type as the equipped main handed weapon four times per activation. This aura had an invisible cooldown between activations that was specific to the target being attacked. This caused the dark magic aura to have significantly reduced effectiveness when multiple players were using it against the same opponent at the same time.

It was activated for 1 hour and had a cooldown time of 3 hours. 

{{clear|left}}
==Aura stats==
{{Infobox aura
|image = Aura equipped.png
|source = War's Wares
|loyalty = no
|tier = 3
|duration = 1 hour
|cooldown = 3 hours
|extend50 = 20
|extend100 = 40
|description = Your damaging magic can additionally inflict a corrupting damage over time effect.
}}

==Mechanics==
Dark magic had an estimated 13% chance to activate from each hit of an ability, auto-attack, reflect damage (armour spikes, Linza the Disgraced's equipment, etc.), or deflection curse. It would not activate from poison damage, the wyvern crossbow's passive effect, or damage from the effect of necklaces made from the blood necklace shard.

The damage applied was of the same type as the main hand weapon equipped and the initial damage of this effect was the smaller of the following two numbers:
* <math>15 \cdot (L + 1)</math> where <math>L</math> is the player's level in the corresponding damage-boosting skill, ignoring level boosts; a maximum of 1,500 at level 99 or 1,815 at level 120 for Necromancy.
* 5% of the monster's maximum life points

Upon activation, the aura dealt 100% of that damage, then 80% of it, then 64% of it, then 51.2% of it (295.2% total, or at most 14.76% of the monster's maximum life points). The first hit would deal damage six ticks after activation, and each subsequent bleed hit will take six ticks. After the last bleed hit had dealt damage, there was a six-tick cooldown until the aura could activate again. In total, the entire bleed took around 36 ticks (21.6 seconds) until the aura could activate again. This damage was counted as auto-attack damage, and it did not carry over from one monster to another if the first one died while under the effect. The damage from the aura could not land as a critical hit.

For example, a rune dragon has 68,250 life points. If the player used ranged with level 99 Ranged and a supreme overload potion, their dark magic damage would be the lesser of <math>(99 + 1) \cdot 15 = 1500</math> damage or <math>68,250 \cdot 0.05 = 3412</math> damage. Their first hit would be 1,500, then 1,200, then 960, then 768, for a total of 4,428 damage. Using dark magic aura could increase damage output by 5–10% in the long run, depending on the monster's life points and the player's hits per minute.

{| class="wikitable sortable"
|+Dark magic's effect on DPM based on rotation type
!Rotation type
!Hits/min
!Average DPM
!DPM increase
!% increase of damage output
|-
|4-tick auto-attack
|75.8
|170,000
|9,938
|5.85%
|-
|Staff only
|60
|165,000
|9,470
|5.74%
|-
|Ranged
|62.6
|175,000
|9,539
|5.45%
|-
|Melee
|67.4
|190,000
|9,824
|5.17%
|-
|2H Legacy Mode (average speed)
|16.6
|105,000
|5,381
|5.12%
|-
|Dual wield Legacy Mode (fastest speed)
|50
|105,000
|8,919
|8.49%
|}

The DPM increase is not linear; for example, dealing 60 hits per minute instead of 30 does not double the damage dealt by dark magic. However, a formula can estimate the amount of damage it could deal. By inputting hits per minute, it would output the damage dealt per minute from dark magic. This formula does not take monster life points into the equation.

<math>DPM_{Dark magic} = 3873.938 + (139.5048 \cdot H) - 0.7739869 \cdot H^2</math>,
where <math>H</math> is the number of hits the player deals in a minute.

The formula's DPM assumes using overloads, level 95/99 curses, tier 90 equipment, and perks—no Vulnerability, familiars, poison, or bakriminel bolts were used. The higher the player's damage per minute, the less of an effective increase in damage dark magic became. This would also mean a significant boost in damage if one was using a wand and shield combo, which is more noticeable than when dual-wielding or using a staff.

==Update history==
{{UH|
* {{UL|type=update|update=Patch Notes: Part 2 - Combat Style Modernisation|date=2 March 2026}}
** Removed from game.

* {{UL|type=patch|update=Forinthry Frontier, Ninja Strike, Game Jam! - This Week In RuneScape|date=27 February 2023}}
** The timer for an active Aura will no longer decrease while logged out.

* {{UL|type=hotfix|update=Patch Notes (24 October 2016)|date=18 October 2016}}
** The effects of an inactive Dark Magic aura will no longer trigger when using ranged attacks.

* {{UL|type=patch|update=Patch Notes (4 January 2016)|date=4 January 2016}}
** The Dark magic aura no longer inflicts damage after death.

* {{UL|type=patch|update=Update:New_Auras_-_Gauntlet_of_Souls|date=26 October 2015}}
** The Dark magic aura will now work with all combat styles, dealing damage corresponding to your main-hand weapon.

* {{UL|type=ninja|update=Patch Notes (31 March 2014)|date=31 March 2014}}
** The dark magic aura no longer causes damage to creatures while they should be immune.

* {{UL|type=ninja|update=Patch Notes (24 March 2014)|date=24 March 2014}}
** The Dark Magic aura has been made significantly more powerful and triggers more often. Now does magic damage rather than poison damage.

* {{UL|type=update|update=Loyalty Programme - Batch 3|date=6 December 2011}}
** Added to game.
}}

==Trivia==
* This aura was made significantly more powerful due to a Ninja Team fix on 24 March 2014{{CiteForum|url = http://services.runescape.com/m=forum/forums.ws?15,16,62,65332971|title = Patch Notes 24/03/2014|forum = Patch Notes|postdate = 24 March 2014|archiveurl=https://reldo.runescape.wiki/i/5767189|archivedate=24 March 2014}}. Previously, dark magic dealt around 98 damage on about 2% of its hits, making it fairly weak. Additionally, it could not damage poison-immune monsters like Glacors and ganodermic beasts because the damage was counted as poison. This aura was further updated on 26 October 2015, allowing it to work for any combat style - it previously only activated for magic attacks.
* Prior to the release of War's Retreat, the aura could be bought from the Loyalty Programme Shop for 42,500 Membership Loyalty Points.

==References==
{{Reflist}}

{{Auras}}
{{War's Retreat}}
