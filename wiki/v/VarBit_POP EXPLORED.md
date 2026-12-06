# VarBit/POP EXPLORED

Bron: https://runescape.wiki/w/VarBit/POP_EXPLORED (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37313673 · 2026-12-02

{{Infobox Var
|type=Varbit
|index=17458
|name=POP_EXPLORED
|content=Player-owned port
|class=Bitmap
}}
Stores the Players total distanced travelled in Ports.

<syntaxhighlight lang="lua" line>
local REGIONS = {
    { "The Arc", 0, 4999, },
    { "The Skull", 5000, 39999,},
    { "The Hook", 40000, 139999,},
    { "The Scythe", 140000, 449999,},
    { "The Bowl", 450000, 1199999},
    { "The Pincers", 1200000, 2299999},
    { "The Loop", 2300000, 4099999},
    { "The Shield", 4100000, 6000000},   
}

</syntaxhighlight>

{{Similar Vars}}
