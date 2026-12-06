# VarBit/WILD ESSENCE MINE ESSENCE DEPOSIT LARGE 5

Bron: https://runescape.wiki/w/VarBit/WILD_ESSENCE_MINE_ESSENCE_DEPOSIT_LARGE_5 (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37307225 · 2026-11-29

{{Infobox Var
|type=Varbit
|index=62289
|name=WILD_ESSENCE_MINE_ESSENCE_DEPOSIT_LARGE_5
|content=Large essence deposit
|class=Counter
}}
Represents the state of one of the large essence deposits in the Exalted Quarry.

The variable changes from 0 to 60 when the vein is cracked. It then reduces by one for each essence slab mined, until it reaches the depleted state. After a timeout expires, the variable is set back to 0.

{| class="wikitable" 
|-
! Value
! State
|-
| 0
| Initial (uncracked) state
|-
| 1-15
| Depleted state
|-
| 16-60
| Cracked state.
|}

{{Similar Vars}}
