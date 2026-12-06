# Grand Exchange improvements

Bron: https://runescape.wiki/w/Grand_Exchange_improvements (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37131255 · 2026-07-30
Categorieën: update overviews

The Grand Exchange improvements was an update on 27 July 2026, as part of the Road to Restoration. It provides a number of improvements to the Grand Exchange.

* 17 June 2026 - Road to Restoration - GE Improvements Preview - preview blog
* 27 July 2026 - The Week Ahead: GE Improvements, Capes and the HCIM Leaderboards - launch

==Interface changes==
The Grand Exchange interface was altered to provide more information and some quality-of-life improvements.

* When starting a new buy offer, the search bar is automatically focused.
* When selecting an item in a search, the search is not cleared and other items can be selected.
* If no search is currently entered, recently selected items, and favourited items, are shown.
* Buying items now shows the amount of the item's buy limit already used and a timer showing when the limit resets.
* The default quantity to buy is 1 instead of 0.
** If the quantity of items is 1, pressing +10/+100/+1K/+Lim sets the quantity to that value, ignoring the 1 (i.e. pressing +1K will set the quantity to 1000 instead of 1001).
* A Recent Trading Price indicator has been added below the current market price. It shows the average value of the last 10 completed trades.
* +20%/-20% can be right-clicked (or long-pressed) to set a custom percentage (1-99).
** By default these now show ... and will prompt you for a percentage when clicked.
** The buttons can be set independently.
* You can now directly edit offers in the offer menu. The explicit Edit mode for offers (which cancelled and relisted your offer) has been removed.

===Search updates===
A number of shortcuts have been added to aid searching for items. The search bar also supports standard keyboard shortcuts, including Ctrl+A to select all text and Ctrl+V to paste. Ironman players are not shown items they cannot purchase.

These search terms act as an expanded search, or sometimes return specific items.
{| class="wikitable mw-collapsible mw-collapsed"
|+ Show search shortcuts →
|-
| abs
| Armadyl battlestaff
|-
| ags
| Armadyl godsword
|-
| aos
| Amulet of souls
|-
| baxe
| Battleaxes
|-
| bbc
| Blightbound crossbow, off-hand Blightbound crossbow
|-
| bgs
| Bandos godsword
|-
| bolg<br>botlg
| Bow of the Last Guardian
|-
| botg
| Brooch of the Gods
|-
| bsa
| Black stone arrows, black stone arrow tips
|-
| cc
| Christmas cracker
|-
| db
| Dark bow
|-
| dbane
| Jas dragonbane arrow, Jas demonbane arrow<br>Dragon bane 2h sword, longsword, off-hand longsword, square shield (and broken versions)
|-
| dfs
| Dragonfire shield, dragonfire deflector, dragonfire ward, dragonfire shroud
|-
| dh
| Barrows - Dharok's set and its components (and broken versions)
|-
| dtb
| Deathtouch bracelet
|-
| ecb
| eldritch crossbow and pieces
|-
| eof
| Essence of Finality amulet, essence of finality ornament kit
|-
| ezk<br>zuk
| Ek-ZekKil
|-
| fsoa
| Fractured Staff of Armadyl
|-
| gbarge
| Greater Barge ability codex
|-
| gchain
| Greater Chain ability codex
|-
| gflurry
| Greater Flurry ability codex
|-
| gfury
| Greater Fury ability codex
|-
| gote
| Grace of the elves
|-
| grico
| Greater Ricochet ability codex
|-
| gs
| GWD godswords and shards, and Zaros godsword (and dormant)
|-
| gsun
| Greater Sunshine ability codex
|-
| hsr
| Hazelmere's signet ring
|-
| ioh<br>ioth
| Ingenuity of the Humans ability codex
|-
| lotd
| Luck of the Dwarves
|-
| obsidian
| Obsidian equipment: toktz-xil-ak, toktz-xil-ek, toktz-xil-ul, toktz-ket-xil, toktz-mej-tal, am-hej, am-zi, berserker necklace, Ek-ZekKil
|-
| ovl
| Holy aggroverload recipe, overload ingredient set
|-
| osh
| Orlando Smith's hat
|-
| phat
| All partyhats
|-
| rod
| Ring of death
|-
| rof
| Ring of Fortune
|-
| sbow
| Saradomin bow
|-
| sgb
| Seren godbow (and dormant)
|-
| sgs
| Saradomin godsword
|-
| soa<br>msoa
| Spear of Annihilation, masterwork Spear of Annihilation
|-
| soil
| All archaeology soil
|-
| sol
| Staff of light
|-
| sos
| Staff of Sliske (and dormant)
|-
| swh
| Statius Warhammer, corrupt Statius's warhammer
|-
| zbow
| Zamorak bow<br>Zaryte bow (and shards)
|-
| zgs
| Zamorak godsword<br>Zaros godsword (and dormant)
|-
|}

Additionally, several prefixes were added which are expanded in searches. They are instantly replaced when typed. An underscore represents a space.

{| class="wikitable mw-collapsible mw-collapsed"
|+ Show search prefixes →
|-
| 2a
| second-age_
|-
| 3a
| third age_
|-
| abby
| abyssal_
|-
| addy
| adamant_
|-
| d_
| dragon_
|-
| dhide
| dragonhide
|-
| g_
| granite_
|-
| mw
| masterwork_
|-
| obby
| obsidian
|-
| r_
| rune_
|-
| scimmy
| scimitar
|-
| tmw
| trimmed masterwork_
|}

==Technical changes==
* An item's market price can now change by up to 20% each time it is recalculated (instead of 5%).
* The trade volume required to trigger a price update was reduced.

===API===
Completed trade data is now sent to the RuneScape Wiki, which is aggregated on prices.runescape.wiki/rs (https://prices.runescape.wiki/rs). This is much like the Old School RuneScape Wiki's version using Runelite.

Please see RuneScape:Real-time Prices for access to the prices API.

==Other changes==
The buy limit of a number of items was increased:

{| class="wikitable align-right-2 align-right-3"
! Items
! Previous limit
! New limit
|-
| Potions, including flasks, powerburst, mixes, all doses, etc<br>Potion flask, Crystal flask<br>Unfinished juju potions
| 1,000<br>(100 in some cases)
| 2,500
|-
| Darts, including off-hands
| 1,000
| 25,000
|-
| Gems, including uncut (excluding onyx and hydrix)
| 5,000
| 10,000
|-
| Crystal key, loop half, tooth half
| 100
| 1,000
|-
| Elemental staves, including battle, mystic, and drops-only<br>Staff, battlestaff
| 1,000
| 5,000
|-
| Grapes, Jug of wine
| 1,000
| 5,000
|-
| Adrenaline crystal, inert adrenaline crystal
| 500
| 1,000
|}
