# Skeleton Warrior/Hit timings

Bron: https://runescape.wiki/w/Skeleton_Warrior/Hit_timings (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36929029 · 2026-02-03

If the tick where the Conjure ability is activated is tick 0:
* Your next ability will be used on tick 3 (i.e. after the global cooldown (GCD))
* Without Commands:
** First damage done by the Skeleton lands on tick 7
*** This can be viewed as a 5-tick conjure animation time, then 2-tick attack animation time
** Damage lands every 5 ticks thereafter (so tick 12, 17, ...)
* With Spirit Pact III ({{ticks|100}} duration):
** Without Commands, the Skeleton's last hit is tick 102
** The Skeleton's duration bar vanishes at tick 105 and it begins the death animation
*** This can be viewed as the 100-tick duration beginning after the 5-tick conjure animation time
** Conjure is available again 1 tick later (subject to GCD)

===Command Skeleton Warrior details===
* Command is first available on tick 6. Revolution will use it immediately if there isn't something else before it.
* When used, text skeleton says {{RSChat|RAAAR!}} and the command duration bar appears under the conjure duration bar
** The skeleton begins hitting the tick following RAAAR
** If it were to deal a normal attack on the RAAAR tick, it will still do so and then it will deal the 10 Command hits
** Thus, using Command skips the skeleton's normal attack cooldown to make it attack at most 2 ticks after activating Command
** Convieniently, if no channeled abilities are used and you use Command as soon as it is available, it will always be used such that a normal attack is used on the RAAAR tick, maximising damage output
*** Command is available again 25 ticks after use, but the GCD will be in effect for 2 more ticks if only non-channelled abilities are used, meaning it will be able to be used 27 ticks after previous activation (thus RAAAR on tick 28). After the previous Command ended (11 ticks after activation), the skeleton would use normal attacks on 13,18,23,28 ticks after previous activation - so the 28th tick would be an attack on the RAAAR tick.
* There are 10 hits dealt by the command, ending on the 11th tick after activating Command
* After these attacks, the skeleton will hit again in 2 ticks, then resume normal attack speed (every 5 ticks thereafter)
* Example:
** If the skeleton hits on tick 10 (with the normal hit on tick 7), and command is activated on tick 11, it says RAAAR on tick 12 and then hits on ticks 13,14,15,16,17,18,19,20,21,22, then resumes normal attacks on tick 24
** If used on tick 6 (the normal hit would be on tick 7), the skeleton will hit on ticks 7,8,9,10,11,12,13,14,15,16,17, then on tick 19, 24, ...
* If used when the skeleton has less than its duration remaining, the skeleton will deal an attack on the tick it dies, and up to 2 ticks later.
** For example: if conjured on tick 0 (expires tick 105), and command used on tick 98: RAAAR on tick 99, attacks on ticks 100,101,102,103,104,105 (begins death animation here),106,107.
* Any remaining cooldown of the Command ability will be carry over to the Conjure ability when the skeleton's timer expires
** This does not apply if the skeleton is deconjured instantly by unequipping the equipped conduit

===Command Skeleton Warrior details table===
{| class="wikitable" style="text-align:center;"
! Tick !! colspan="5" | Command hit timings
|-
| 0 || class="table-bg-blue" colspan="5" | Skeleton Warrior attacks normally
|-
| 1 || class="table-bg-orange" | Command activated || {{NA|-}} || {{NA|-}} || {{NA|-}} || {{NA|-}}
|-
| 2 || class="table-bg-yellow" | {{RSChat|RAAAR!}} || class="table-bg-orange" | Command activated || {{NA|-}}  || {{NA|-}} || {{NA|-}}
|-
| 3 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | {{RSChat|RAAAR!}} || class="table-bg-orange" | Command activated || {{NA|-}}  || {{NA|-}}
|-
| 4 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | {{RSChat|RAAAR!}} || class="table-bg-orange" | Command activated || {{NA|-}}
|-
| 5 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-green" | {{RSChat|RAAAR!}} & Attack || class="table-bg-red" | Normal attack & Command activated
|-
| 6 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | {{RSChat|RAAAR!}} 
|-
| 7 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 8 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 9 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 10 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 11 || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 12 || class="table-bg-yellow" | Attack & Command ends || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 13 || {{NA|-}} || class="table-bg-yellow" | Attack & Command ends || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 14 || Normal attack || {{NA|-}} || class="table-bg-yellow" | Attack & Command ends || class="table-bg-yellow" | Attack || class="table-bg-yellow" | Attack
|-
| 15 || {{NA|-}} || Normal attack || {{NA|-}} || class="table-bg-yellow" | Attack & Command ends || class="table-bg-yellow" | Attack
|-
| 16 || {{NA|-}} || {{NA|-}} || Normal attack || {{NA|-}} || class="table-bg-yellow" | Attack & Command ends
|-
| 17 || {{NA|-}} || {{NA|-}} || {{NA|-}} || Normal attack || {{NA|-}}
|-
| 18 || {{NA|-}} || {{NA|-}} || {{NA|-}} || {{NA|-}} || Normal attack
|-
| 19 || Normal attack || {{NA|-}} || {{NA|-}} || {{NA|-}} || {{NA|-}}
|-
| 20 || {{NA|-}} || Normal attack || {{NA|-}} || {{NA|-}} || {{NA|-}}
|-
| 21 || {{NA|-}} || {{NA|-}} || Normal attack || {{NA|-}} || {{NA|-}} 
|-
| 22 || {{NA|-}} || {{NA|-}} || {{NA|-}} || Normal attack || {{NA|-}}
|-
| 23 || {{NA|-}} || {{NA|-}} || {{NA|-}} || {{NA|-}} || Normal attack
|-
| 24 || Normal attack || {{NA|-}} || {{NA|-}} || {{NA|-}} || {{NA|-}}
|-
| 25 || {{NA|-}} || Normal attack || {{NA|-}} || {{NA|-}} || {{NA|-}}
|-
| 26 || class="table-bg-orange" | Command available again || {{NA|-}} || Normal attack || {{NA|-}} || {{NA|-}}
|-
| 27 || {{NA|-}} || class="table-bg-orange" | Command available again || {{NA|-}} || Normal attack || {{NA|-}}
|-
| 28 || Normal attack || {{NA|-}} || class="table-bg-orange" | Command available again || {{NA|-}} || Normal attack
|-
| 29 || {{NA|-}} || Normal attack || {{NA|-}} || class="table-bg-orange" | Command available again || {{NA|-}}
|-
| 30 || {{NA|-}} || {{NA|-}} || Normal attack || {{NA|-}} || class="table-bg-orange" | Command available again
|}
