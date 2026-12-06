# Putrid Zombie/Hit timings

Bron: https://runescape.wiki/w/Putrid_Zombie/Hit_timings (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36942374 · 2026-02-18

If the tick where the Conjure ability is activated is tick 0:
* Your next ability will be used on tick 3 (i.e. after the global cooldown (GCD))
* First damage done by the Zombie lands on tick 7
** This can be viewed as a 5-tick conjure animation time, then 2-tick attack animation time
** Damage lands every 6 ticks thereafter (so tick 13, 19, ...)
* The first poison hit occurs on tick 9, and every 3 ticks thereafter (12, 15, 18, ...)
* With Spirit Pact III ({{ticks|100}} duration):
** The Zombie's last hit is tick 103
** The Zombie will deal poison damage on tick 105 and 108
** The Zombie's duration bar vanishes at tick 105 and it begins the death animation
*** This can be viewed as the 100-tick duration beginning after the 5-tick conjure animation time
* The Conjure ability has a 50-tick cooldown before it can be used again - this applies if the zombie is deconjured early by unequipping the conduit, or exploded by using the Command. If it expires normally (when the timer runs out), the cooldown will have already finished so it can be used again immediately.
** That is, with precise timing, you can use the Conjure ability on tick 105. This if difficult to do with the regular ability (since the Command is available), but Conjure Undead Army makes it much easier.

===Command Putrid Zombie details===
* Command is first available on tick 6. Revolution will use it immediately if there isn't something else before it.
* Immediately upon use, the zombie will no longer move, even if you teleport away (which normally forces conjures to move to you)
* Three ticks after use, the zombie says {{RSChat|Gah!!}} or {{RSChat|Blueeurghh!}}
* The following tick the explosion occurs: dealing damage, removing the buff bar icon, and the zombie vanishes
* When the command is activated, the zombie will no longer attack (except if an attack happened on the tick the command was activated). Poison hits will continue up until (and including) the tick of the zombie's chat message
* If the command is activated at the very end of the zombie's timer, the normal death tick is ignored - the command will take priority and the zombie will explode after it would normally deconjure (e.g., if Commanded on tick 104 (of 105), it would chat on tick 107 and explode on 108).
* Example:
** Zombie attacks tick 7, 13. Poison hits 9, 12, 15, 18. If command is used on tick 18: the zombie says something on tick 21 and explodes on tick 22; the normal attack that would happen on tick 19 does not, but poison does hit on tick 18 and 21.

===Putrid Zombie hit timings table===
{| class="wikitable" style="text-align:center;"
! Tick !! Actions
|-
| 0 || class="table-bg-purple" | Conjure Putrid Zombie activated
|-
| 1 || {{NA|-}}
|-
| 2 || {{NA|-}}
|-
| 3 || {{NA|-}}
|-
| 4 || {{NA|-}}
|-
| 5 || {{NA|-}}
|-
| 6 || class="table-bg-yellow" | Command available
|-
| 7 || class="table-bg-blue" | Zombie hit
|-
| 8 || {{NA|-}}
|-
| 9 || class="table-bg-green" | Poison hit
|-
| 10 || {{NA|-}}
|-
| 11 || {{NA|-}}
|-
| 12 || class="table-bg-green" | Poison hit
|-
| 13 || class="table-bg-blue" | Zombie hit
|-
| colspan="2" | ...
|-
| 97 || class="table-bg-blue" | Zombie hit
|-
| 98 || {{NA|-}}
|-
| 99 || class="table-bg-green" | Poison hit
|-
| 100 || {{NA|-}}
|-
| 101 || {{NA|-}}
|-
| 102 || class="table-bg-green" | Poison hit
|-
| 103 || class="table-bg-blue" | Zombie hit
|-
| 104 || {{NA|-}}
|-
| rowspan="3" | 105 || class="table-bg-red" | Zombie deconjures
|-
| class="table-bg-green" | Poison hit
|-
| class="table-bg-purple" | Conjure ability can be used
|-
| 106 || {{NA|-}}
|-
| 107 || {{NA|-}}
|-
| 108 || class="table-bg-green" | Poison hit
|-
| 109 || {{NA|-}}
|-
| 110 || {{NA|-}}
|-
| 111 || class="table-bg-yellow" | Second zombie's Command available
|-
| 112 || class="table-bg-blue" | Second zombie's first hit
|-
| 113 || {{NA|-}}
|-
| 114 || class="table-bg-green" | Second zombie's first poison hit
|-
| ... || {{na|...}}
|}

===Command Putrid Zombie timings table===
Three example uses of the command. 
<div class="flow-box-wrapper">
<div class="flow-box-content" style="max-width:calc(450px + 1em)">
<div class="flow-box-title">Early Command</div>
{| class="wikitable" style="text-align:center;"
! Tick !! Actions
|-
| 0 || class="table-bg-purple" | Conjure Putrid Zombie activated
|-
| colspan="2" | ...
|-
| 25 || class="table-bg-blue" | Zombie hit
|-
| 26 || class="table-bg-yellow" | Command used
|-
| 27 || class="table-bg-green" | Poison hit
|- 
| 28 || {{na|-}}
|-
| 29 || {{RSChat|Gah!!}} or similar
|-
| rowspan="3" | 30 || class="table-bg-red" | Zombie explodes, dealing damage and deconjuring
|-
| class="table-bg-green" | Poison hit
|-
| class="table-bg-purple" | Conjure ability is on cooldown for 20 ticks
|}</div>
<div class="flow-box-content" style="max-width:calc(450px + 1em)"><div class="flow-box-title">Later Command</div>
{| class="wikitable" style="text-align:center;"
! Tick !! Actions
|-
| 0 || class="table-bg-purple" | Conjure Putrid Zombie activated
|-
| colspan="2" | ...
|-
| 55 || class="table-bg-blue" | Zombie hit
|-
| 56 || {{NA|-}}
|-
| 57 || class="table-bg-green" | Poison hit
|-
| 58 || {{NA|-}}
|-
| 59 || {{NA|-}}
|-
| rowspan="2" | 60 || class="table-bg-green" | Poison hit
|-
| class="table-bg-yellow" | Command used
|-
| 61 || {{NA|Zombie does not hit}}
|-
| 62 || {{NA|-}}
|-
| rowspan="2" | 63 || class="table-bg-green" | Poison hit
|-
| {{RSChat|Blueeurghh!}} or similar
|-
| rowspan="2" | 64 || class="table-bg-red" | Zombie explodes, dealing damage and deconjuring
|-
| class="table-bg-purple" | Conjure ability can be used
|}</div>
<div class="flow-box-content" style="max-width:calc(450px + 1em)"><div class="flow-box-title">End of unlife Command</div>
{| class="wikitable" style="text-align:center;"
! Tick !! Actions
|-
| 0 || class="table-bg-purple" | Conjure Putrid Zombie activated
|-
| colspan="2" | ...
|-
| 97 || class="table-bg-blue" | Zombie hit
|-
| 99 || {{NA|-}}
|-
| 99 || class="table-bg-green" | Poison hit
|-
| 100 || {{NA|-}}
|-
| 101 || {{NA|-}}
|-
| 102 || class="table-bg-green" | Poison hit
|-
| rowspan="2" | 103 || class="table-bg-blue" | Zombie hit
|-
| class="table-bg-yellow" | Command used
|-
| 104 || {{NA|-}}
|-
| rowspan="2" | 105 || class="table-bg-green" | Poison hit
|-
| {{NA|Zombie does not deconjure}}
|-
| 106 || {{RSChat|Burrrr}} or similar
|-
| rowspan="2" | 107 || class="table-bg-red" | Zombie explodes, dealing damage and deconjuring
|-
| class="table-bg-purple" | Conjure ability can be used
|-
| rowspan="2" | 108 || class="table-bg-green" | Poison hit
|}</div>
</div>
