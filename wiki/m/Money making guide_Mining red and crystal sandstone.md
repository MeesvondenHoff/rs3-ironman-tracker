# Money making guide/Mining red and crystal sandstone

Bron: https://runescape.wiki/w/Money_making_guide/Mining_red_and_crystal_sandstone (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37037758 · 2026-05-11

<tabber>
Red sandstone=
{{Mmgtable
|Define variables =

{{#vardefine:potion flasks per hour|{{Round|((3600/321.5)*28)|-0}}}}

|Activity         = Mining red sandstone and turning it into flasks
|Version          = Red sandstone
|Image            = 
|Skill            = 
*{{mmgreq|Mining|81}}
*{{mmgreq|Crafting|89}}
*{{mmgreq|Agility|29|required=recommended}} for agility shortcut
*{{mmgreq|Summoning|50|required=recommended}} for waterfiend
|Item             = 
*Any pickaxe
*{{mmgreq|Augmentation#Tools|txt=Augmented pickaxe|pic=Augmentor}} with {{perk link|Honed|6}} and {{perk link|Fortune|3}} for additional yield
*{{mmgreq|Glassblowing pipe}} stored on the toolbelt
*{{mmgreq|Collector's insignia}} for additional yield
*{{mmgreq|Artificer's measure}} for additional yield
*{{mmgreq|Grace of the elves}} and {{mmgreq|Luck of the Dwarves}} for seren spirits
|Quest            = 
*{{mmgreq|As a First Resort|required=recommended}} for access to a nearby bank and Robust glass machine
|Experience1      = Crafting
|Experience1num   = {{#var:potion flasks per hour}} * 100
|Experience2      = Mining
|Experience2num   = 63990
|Output1          = Potion flask
|Output1num       = {{#var:potion flasks per hour}}
|Location         = Oo'glog red sandstone
|Category         = Gathering
|Members          = Yes
|Intensity        = Moderate
|Details          = Potion flasks are used for herblore potions. To get these flasks, mine the rock, turn the sandstone into glass and blow the glass into flasks (which are tradeable). You can use a beast of burden to store the sandstone.

The above output is assuming 110 Mining, 110 Strength, and using a primal pickaxe + 5.

The added value of a {{mmgreq|Binding contract (waterfiend)}} is {{Coins|{{#expr:({{GEP|Potion flask}}+{{GEP|Crystal flask}})*75*0.05-{{GEP|Binding contract (waterfiend)}} round 0}}}} if not using an insignia, {{Coins|{{#expr:({{GEP|Potion flask}}+{{GEP|Crystal flask}})*75*20/19*0.05-{{GEP|Binding contract (waterfiend)}} round 0}}}} if using an uncharged insignia and {{Coins|{{#expr:({{GEP|Potion flask}}+{{GEP|Crystal flask}})*75*10/9*0.05-{{GEP|Binding contract (waterfiend)}} round 0}}}} if using a charged insignia.

{{Checklist|
* Mine 28 red sandstone from the Oo'glog red sandstone rock
* Run through the nearby shortcut to the robust glass machine and create 28 robust glass
* Click on the robust glass and create 28 potion flasks
* Bank the potion flasks and run back to the red sandstone rock via the ability shortcut
}}}}

===Location===
{| class="wikitable 
|-
! Location
! Map
! Transportation
|-
| Oo'glog red sandstone
| {{Map|mtype=square|x=2586|y=2875|squareX=10|squareY=10}}
| Oo'glog lodestone
|}

|-|
Crystal-flecked sandstone=

{{Mmgtable
|Define variables =

{{#vardefine:crystal flasks per hour|{{Round|((3600/317.6)*28)|-0}}}}

|Activity         = Mining crystal-flecked sandstone and turning it into flasks
|Version          = Crystal-flecked sandstone
|Image            = 
|Skill            = 
*{{mmgreq|Mining|81}}
*{{mmgreq|Crafting|89}}
*{{mmgreq|Summoning|50|required=recommended}} for waterfiend
|Item             = 
*Any pickaxe
*{{mmgreq|Augmentation#Tools|txt=Augmented pickaxe|pic=Augmentor}} with {{perk link|Honed|6}} and {{perk link|Fortune|3}} for additional yield
*{{mmgreq|Glassblowing pipe}} stored on the toolbelt
*{{mmgreq|Collector's insignia}} for additional yield
*{{mmgreq|Artificer's measure}} for additional yield
*{{mmgreq|Master camouflage outfit|pic=Master camouflage body}} for teleporting
*{{mmgreq|Grace of the elves}} and {{mmgreq|Luck of the Dwarves}} for seren spirits
|Quest            = 
*{{mmgreq|Plague's End}}
|Experience1      = Crafting
|Experience1num   = {{#var:crystal flasks per hour}} * 150
|Experience2      = Mining
|Experience2num   = 63990
|Output1          = Crystal flask
|Output1num       = {{#var:crystal flasks per hour}}
|Location         = Ithell crystal sandstone
|Category         = Gathering
|Members          = Yes
|Intensity        = Moderate
|Details          = Crystal flasks are used for Herblore potions. To get these flasks, mine the rock, turn the sandstone into glass and blow the glass into flasks (which are tradeable). You can use a Beast of Burden to store the sandstone.

The above output is assuming 110 Mining, 110 Strength, and using a primal pickaxe + 5.

The added value of a {{mmgreq|Binding contract (waterfiend)}} is {{Coins|{{#expr:({{GEP|Potion flask}}+{{GEP|Crystal flask}})*75*0.05-{{GEP|Binding contract (waterfiend)}} round 0}}}} if not using an insignia, {{Coins|{{#expr:({{GEP|Potion flask}}+{{GEP|Crystal flask}})*75*20/19*0.05-{{GEP|Binding contract (waterfiend)}} round 0}}}} if using an uncharged insignia and {{Coins|{{#expr:({{GEP|Potion flask}}+{{GEP|Crystal flask}})*75*10/9*0.05-{{GEP|Binding contract (waterfiend)}} round 0}}}} if using a charged insignia.

{{Checklist|
* Mine 28 crystal-flecked sandstone from the Ithell crystal sandstone rock
* Run to the nearby robust glass machine and create 28 crystal glass
* Click on the crystal glass and create 28 crystal flasks
* Bank the crystal flasks and run back to the crystal-flecked sandstone rock
}}
}}

===Location===
{| class="wikitable 
|-
! Location
! Map
! Transportation
|-
| Ithell crystal sandstone
| {{Map|mtype=square|x=2144|y=3354|squareX=10|squareY=10}}
| Prifddinas lodestone
|}

If going for blessed flask, do not turn the sandstone into glass!
</tabber>

The dynamic calculator Calculator:Mining/Sandstone calculates the number of sandstone to expect and the expected profit.
