# Ability queueing

Bron: https://runescape.wiki/w/Ability_queueing (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36959942 · 2026-03-08
Categorieën: Interface

{{#vardefine:abilitysize|30}}

 
Ability queueing, also known as queueing, is a toggleable option found in the Settings interface under Gameplay → Combat & Action Bar → Action Bar. The in-game description is {{RSFont|Trying to trigger an ability on cooldown will set it to activate once ready.}} This applies for abilities that are on their own internal cooldown as well as the global cooldown (GCD). In addition Magic spells such as Air Surge, Vulnerability, etc. can also be queued. Ability queueing can only occur by clicking/pressing an ability on an action bar; abilities cannot be queued from the ability book.

==Player interaction==
The main function of ability queuing is to either queue an ability during global cooldown at a time before global cooldown ends such that it is cast after global cooldown, or for the ability to be cast when it's no longer on internal cooldown (and the player is not on global cooldown). It can be used with the Full Manual and Revolution Combat Modes. It cannot be used with the Classic Combat Mode. If ability queueing is enabled, it does not mean all abilities cast by the player are queued. Only abilities that have the queueing icon, a rotating yellow circle , are queued. During combat, an ability can only be queued if the icon is present at least one game tick earlier before cast. If a player attempts to queue an ability to cast sooner than this, the ability will not be considered queued. 

A queued ability can be cancelled by switching any action bar or by pressing/clicking on the queued ability again, early enough such that the icon disappears at least one game tick before it is cast. Furthermore, a queued ability can be bypassed if the player manually clicks or presses another ability on the tick before the queued ability is set to be cast. If this is done, the ability that was previously queued remains queued.

Ability queueing provides some additional effects, some of which are detrimental to the player.

==Movement stalling==

A queued offensive ability (one that needs to interact with a target, typically able to cause damage) will always force the player to stop moving for casting the ability. This happens even if the player is spam clicking in an attempt to try to keep moving. The table below lists abilities that do not cause movement stalling.

{| class="wikitable" style="text-align:center;"
|-
! colspan="2" | Abilities that do not cause movement stalling
|-
! Ability book || Abilities
|-
| Melee || {{Ability clickpic|Bladed Dive}}
|-
| Magic || {{Ability clickpic|Golden Touch|Surge|Magma Tempest (Targeted)}}
|-
| Ranged || {{Ability clickpic|Escape|Quiver ammo slot 1|Quiver ammo slot 2}}
|-
| Defence || {{Ability clickpic|Aggression|Unsullied|Devotion|Anticipation|Preparation|Resonance|Divert}}<br/>{{Ability clickpic|Provoke|Reflect|Revenge|Immortality|Barricade|Natural Instinct}}
|-
| Constitution || {{Ability clickpic|Limitless|Ingenuity of the Humans|Slayer's Insight|Kuradal's Favour|Demon Slayer|Dragon Slayer}}<br/>{{Ability clickpic|Undead Slayer|Eat Food|Siphon|Incite|Reprisal|Guthix's Blessing|Ice Asyulum|}}
|}

==Tick timing==
Many queued abilities cast on the specific ticks behave differently compared to abilities that are not queued under the same conditions. These scenarios usually involve the queued ability being cast on the same tick as the player takes damage or the final tick of a buff provided to the player before it runs out. Some of these are also affected by revolution(++) attempting to trigger the ability.

===Interaction with Defence abilities===

"On-tick defensives" are defensive abilities that are cast by the player on the same tick as an enemy attack lands on the player. Queued defensive abilities affect the player on this specific game tick and the outcome depends on when the attack lands on the player with respect to when the enemy has cast their attack. Because of this, the distance between the player and the enemy is a factor as attacks may land on different ticks if the distance is small or large.

Defensive abilities that are queued during GCD have the option to be queued on 3 different ticks before the defensive is cast and it is these ticks that determine whether or not the attack will be affected by the on-tick defensive cast. "On-tick defensives" that have the queueing symbol  appear over the ability for 1 game tick before cast will not work.

If the queueing symbol appears over an upcoming on-tick defensive ability:
* 2 ticks before cast, the player has to be 1 or 2 tiles away from the enemy. Any farther and the attack will not be affected by the on-tick defensive.
* 3 ticks before cast, the player has to be between (inclusively) 1 to 5 tiles from the enemy.
If the player is 6 or more tiles away from the enemy, queued "on-tick defensives" will not work.

Because of this, it is possible for a player to be killed while casting a queued on-tick Resonance/Divert, Barricade, or Immortality because their respective effects do not apply on the specific game tick they are cast.

===Final tick of buffs===

These buffs will not apply on the final tick if the player is attempting to trigger the ability through either ability queueing or through revolution(++). Revolution can still be the active Combat Mode and ability queueing can still be enabled, but in order to receive the buff on the ability on the final tick, it has to be manually cast.

====Affected====
* Greater Barge: The player has a total of 6 seconds (10 game ticks) to cast a melee combo ability as a damage-over-time (DoT). However, if the player attempts to cast one of these melee combo abilities on the last game tick of the buff, it will not be applied as DoT and instead will be cast as a normal channelled ability.
* Limitless and Ingenuity of the Humans: If a threshold is to be cast on the final tick of the Limitless buff while under 50% adrenaline, it will not trigger. If it is attempted through ability queueing, the threshold ability will remain queued. If an ability is to be cast on the final tick of the Ingenuity of the Humans buff, it will not receive the buff of 100% hit chance.
* Berserk and Rampage: If the player casts an ability at the end of the damage boosting ultimate Berserk (boost is a maximum of 34 game ticks) or the Dragon battleaxe's special attack, Rampage (boost is a maximum of 101 game ticks), it will not receive the boost.

====Unaffected====
* Sunshine, Death's Swiftness, and greater variants: The issue with having a queued ability or a revolution ability trigger on the final tick for a regular (52 game ticks, buff duration: 1 tick after cast, 51 game ticks total) or a Planted Feet (64 game ticks, buff duration: 1 tick after cast, 63 game ticks total) Sunshine or Death's Swiftness does not apply. There does not appear to be any difference between an ability cast on the final tick of the buff for a manual trigger, a revolution trigger, or a queueing trigger.
* Blackhole and Split Soul: The special attack of the Zaros godsword, Blackhole (35 game ticks), and the special attack of the Eldritch crossbow, Split Soul (25 game ticks), are unaffected by an ability triggered through queueing or revolution. Blackhole always provides the boost on the last tick and Split Soul never does because the damage splat from Split Soul is always delayed by one tick from the initial hitsplat (the latest an ability can be cast is the 24th game tick ).

==Losing target==
With ability queueing enabled, one can lose a target by:

* Right-clicking the 'Provoke' option (not the ability) on an equipped tier 80 shield from Daemonheim (Chaotic kiteshield, Farseer kiteshield, Eagle-eye kiteshield) or on an equipped tier 90 shield from Barrows: Rise of the Six (Malevolent kiteshield, Vengeful kiteshield, Merciless kiteshield) after the player's target is killed
* Attempting to use a special attack after the target is killed. This does not work with the following special attacks:
:* Dragon battleaxe's special attack, Rampage
:* Zaros godsword's special attack, Blackhole
:* Staff of light's special attack, Power of Light
:* Staff of darkness' special attack, Power of Darkness
:* Decimation's special attack, Locate
:* Eldritch crossbow's special attack, Split Soul

==Usage of spells during global cooldown==
With ability queueing enabled, it is possible to use magic auto-attacks and other spells such as Vulnerability, Entangle, etc. during global cooldown. Most notably this can be used for Prisms and Shield Dome. This is not possible if ability queueing is disabled.

This is one of the few ability queueing specific interactions that can be beneficial to the player.

===Releasing a stalled ability during global cooldown===

Because these spells can be used during global cooldown, the player can use them to release stalled abilities during global cooldown. This is not possible if ability queueing is disabled.

==Saving a tick with Rapid Fire==
If the player does the following with Rapid Fire, a tick can be saved: Perform an ability, call it ability 1. Then during GCD, queue another ability, call it ability 2. Use Rapid Fire on tick so that ability 2 remains on cooldown. Ability 2 will remain queued, even after another GCD passes after the cast of Rapid Fire and will automatically launch as the full channel of Rapid Fire ends such that ability 2 lands early.

==Other interactions==
Though the majority of abilities can be queued, some abilities cannot be queued under any circumstance, one ability can only be queued without a target, and one ability can be queued independently of the ability queueing toggle.

{| class="wikitable" style="text-align:center;"
|-
! Ability book || Cannot be queued || Can only be queued<br/>without a target || Independent<br/>ability queueing
|-
| Melee || {{Ability clickpic|Bladed Dive}} || {{NA}} || {{NA}}
|-
| Magic || {{Ability clickpic|Golden Touch|Surge|Magma Tempest (Targeted)}} || {{NA}} || {{NA}}
|-
| Ranged || {{Ability clickpic|Escape|Quiver ammo slot 1|Quiver ammo slot 2}} || {{NA}}|| {{NA}}
|-
| Defence || {{Ability clickpic|Aggression|Unsullied}} || {{Ability clickpic|Provoke}} || {{NA}}
|-
| Constitution || {{Ability clickpic|Limitless|Ingenuity of the Humans|Slayer's Insight|Kuradal's Favour}}<br/>{{Ability clickpic|Demon Slayer|Dragon Slayer|Undead Slayer|Eat Food}} || {{NA}}|| {{Ability clickpic|Regenerate}}
|}

==Update history==
{{UH|
* {{UL|type=patch|update=RSAhead & Treasure Hunter Winding Down - This Week In RuneScape|date=12 January 2026}}
** As part of our game health and integrity focus this year, we've reviewed and optimised the default settings for first-time players. Some examples include (list is not exhaustive): 
*** Turned off by default: 
**** Ability queueing

* {{UL|type=patch|update=Black Friday Bundles - This Week In RuneScape|date=21 November 2022}}
** Removed some clunkiness from Greater Barge:
*** The Greater Barge buff is no longer lost if players click a target.
*** Fixed some issues that prevented Greater Barge from working correctly if queued.

* {{UL|type=patch|update=Update:This Week In RuneScape: Combat Cleanup Strike|date=14 March 2022}}
** Fixed an issue where Reprisal couldn't be activated without a target and with the ability queue turned on.

* {{UL|type=hidden|update=Update:This Week In RuneScape: Wintumber Yak Track & Advent Calendar|date=29 November 2021}}
**  With ability queueing enabled, certain special attacks are now possible to cast through the Essence of Finality ability while the player does not have a target.

* {{UL|type=patch|update=This Week In RuneScape: The Spring Festival Begins!|date=29 March 2021}}
** The time you can perform an Ability after using Snipe is now correct.

* {{UL|type=patch|update=Patch_Notes_(28_January_2019)|date=28 January 2019}}
** Queuing an ability will no longer be used a cycle earlier when used after the Snipe ability.
** Players can now reliably queue abilities while they are currently channeling an ability such as Concentrated Blast

* {{UL|type=patch|update=Patch_Notes_(21_January_2019)|date=21 January 2019}}
** Ability queuing will no longer stop the buff from Needle strike going to the following ability.
** Ability queuing will no longer stall the players movement after using an ability.
** Ability queuing no longer stops 'on-tick' heals with the Resonance ability.

* {{UL|type=patch|update=Patch Notes (8 January 2018)|date=8 January 2018}}
** It is now easier to consistently cast debuff and bind spells while revolution is active in combat. These spells still obey the global cooldown and may now be cast via ability queuing on the action bar.

* {{UL|type=patch|update=Patch Notes (13 November 2017)|date=13 November 2017}}
** The Cleave ability can now be used by Revolution while action bar slot 6 has a queued ability.

* {{UL|type=hotfix|update=Patch Notes (12 June 2017)|date=12 June 2017}}
** Queuing threshold & ultimate abilities in certain situations no longer halts revolution until the queued ability is triggered.

* {{UL|type=patch|update=Patch Notes (9 May 2016)|date=9 May 2016}}
** Ability and special attack queuing in Legacy interface mode now behaves correctly.

* {{UL|type=patch|update=Patch Notes (14 September 2015)|date=14 September 2015}}
** Queuing abilities on cooldown will no longer wait an extra tick before triggering.

* {{UL|type=patch|update=Patch Notes (1 July 2014)|date=1 July 2014}}
** Ability queuing has been altered to fire abilities at the same rate as Full Manual.

* {{UL|type=patch|update=Patch Notes (3 March 2014)|date=3 March 2014}}
** A selection of non-combat spells can no longer activate the ability queuing system.
}}

==Trivia==
* Though the patch notes from 21 January 2019 state that movement stalling and 'on-tick' heals with Resonance were patched, these issues still exist in the game.

==Notes==
{{reflist|group=note}}

{{Interface}}
