# VarPlayer/PRAYER POINTS VAR

Bron: https://runescape.wiki/w/VarPlayer/PRAYER_POINTS_VAR (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37307407 · 2026-11-29

{{Infobox Var
|type=Varplayer
|index=3274
|name=PRAYER_POINTS_VAR
|content=Prayer points
|class=
}}
This var corresponds to the player's current prayer points. This is the var that is updated when the player's prayer points change during a <code>VarTransmit</code> event.

To make sense of the value, it must be bitwise AND'ed it with <code>0x7FFF</code>

{{Similar Vars}}
