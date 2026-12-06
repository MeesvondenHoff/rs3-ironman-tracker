# VarPlayer/POP PORT GOODS 2

Bron: https://runescape.wiki/w/VarPlayer/POP_PORT_GOODS_2 (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37307440 · 2026-11-29

{{Infobox Var
|type = Varplayer
|index = 3440
|name = POP_PORT_GOODS_2
|content = Player-owned port
|class = Bitmap
}}

Stores the quantities of certain trade goods owned by the player in player-owned port. Each resource occupies 8 bits, allowing a theoretical maximum of 255; however, the value is capped at 250.

{| class="wikitable"
|-
! Bit range
! Resource
! Extraction
|-
| 0–7
| Lacquer
| <code>value & 0xFF</code>
|-
| 8–15
| Chi
| <code>(value >> 8) & 0xFF</code>
|-
| 16–23
| Eastern pearls
| <code>(value >> 16) & 0xFF</code>
|-
| 24–31
| Koi scales
| <code>(value >> 24) & 0xFF</code>
|}

{{Similar Vars}}
