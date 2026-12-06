# Money making guide/Mining primal ores

Bron: https://runescape.wiki/w/Money_making_guide/Mining_primal_ores (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37228285 · 2026-11-04
Categorieën: MMG/Skilling

{{Mmgtable
|Define variables = {{#vardefine:best_ore|
  {{MaxPrice|format=item|link=no
    |Novite ore
    |Bathus ore
    |Marmaros ore
    |Kratonium ore
    |Argonite ore
    |Zephyrium ore
    |Gorgonite ore
    |Katagon ore
    |Fractite ore
  }}
}}
|Activity = Mining primal ores
|Image = 
|Skill = * {{mmgreq|Mining|100}} ({{mmgreq|Mining|109|required=recommended}})
* {{mmgreq|Summoning|75}}
* {{mmgreq|Strength|99|required=recommended}} for best rates
|Item = * {{mmgreq|Augmented pickaxe of life and death|required=recommended}} with Honed 6 and Refined 4 perks
* {{mmgreq|Primal pickaxe + 5}} at minimum for best rates
* {{mmgreq|Magic golem outfit|pic=Magic golem torso}}
* {{mmgreq|Grace of the elves}}
* {{mmgreq|Luck of the Dwarves}}
* {{mmgreq|Mining cape}}
* {{mmgreq|Enriched pontifex shadow ring}}
* {{mmgreq|Brooch of the Gods|required=recommended}}
* {{mmgreq|Tagga's corehammer|required=recommended}}
* {{mmgreq|Primal ore box}} if not using signs of the porter
|Experience1 = Mining
|Experience1num = 200000
|Input1 = Binding contract (gargoyle)
|Input1num = 1
|Input2 = Perfect juju mining potion (4)
|Input2num = 0.25
|Input3 = Sign of the porter VII
|Input3num = 3.5
|Input3value = {GETotalqty¦name1=Dragonstone necklace¦name2=Incandescent energy¦qty2=120}
|Output1 = {{#var:best_ore}}
|Output1num = 175
|Output2 = Primal stone spirit
|Output2num = 22.5
|Output3 = Igneous geode
|Output3num = 30
|Output3value = {GETotalqty¦name1=Uncut opal¦qty1=5/100 ¦name2=Uncut jade¦qty2=6/100 ¦name3=Uncut red topaz¦qty3=7/100 ¦name4=Uncut sapphire¦qty4=8/100 ¦name5=Uncut emerald¦qty5=9/100 ¦name6=Uncut ruby¦qty6=8/100 ¦name7=Uncut diamond¦qty7=5/100 ¦name8=Uncut dragonstone¦qty8=2/100 ¦name9=Spirit shards¦qty9=50/100}
|Output4 = Metamorphic geode
|Output4num = 1.2
|Output4value = {cvexpr¦{cvexpr¦op=+¦{cvexpr¦ {GETotal¦Dragon full helm¦Dragon helm¦Dragon chainbody¦Dragon platelegs¦Dragon plateskirt¦Dragon boots¦Dragon kiteshield¦Dragon sq shield¦Dragon 2h sword¦Dragon hasta¦Dragon halberd¦Dragon spear¦Dragon battleaxe¦Dragon claw¦Dragon longsword¦Dragon mace¦Dragon scimitar¦Dragon warhammer¦Off-hand dragon battleaxe¦Off-hand dragon claw¦Off-hand dragon longsword¦Off-hand dragon mace¦Off-hand dragon scimitar¦Off-hand dragon warhammer}¦/¦24} ¦ {GETotalqty ¦name1=Uncut onyx¦qty1=1/10 ¦name2=Onyx dust¦qty2=10*9/10 ¦name3=Concentrated alloy bar¦qty3=5.5 ¦name4=Enriched alloy bar ¦name5=Hydrix bolt tips¦qty5=37.5 ¦name6=Banite stone spirit¦qty6=50 ¦name7=Light animica stone spirit¦qty7=20 ¦name8=Dark animica stone spirit¦qty8=20 ¦name9=Primal stone spirit¦qty9=20} ¦2000000}¦/¦14}
|Output5 = Deathspore arrow tips
|Output5num = 250
|Output5note = Requires Tagga's corehammer
|Location = Empty Throne Room mine
|Category = Gathering
|Members = Yes
|Intensity = Low
|Details = This is an excellent way to mine fairly AFK for a long period of time, and the metamorphic geode does provide some additional income over time, but it is highly dependent on luck and having the Refined perk. Alternatively, the player can use the Fortune perk to occasionally mine an extra ore. Stone spirit and ore prices fluctuate significantly on the Grand Exchange, so be sure to test prices before heavily investing in materials. For a close approximation of ore mined per hour (of pure mining) based on your levels and gear, see the mining rate calculator. {{#ifexpr: {{GEP|primal stone spirit}} > {{GEP|{{#var:best_ore}}}}|It is not recommended to use primal stone spirits as they currently cost more than the most profitable ore ({{lc:{{#var:best_ore}}}}).|It is recommended to use primal stone spirits as they currently cost less than the most profitable ore ({{lc:{{#var:best_ore}}}}).}} Be sure to check before mining as Grand Exchange prices may fluctuate.

Further profit could be achieved via the following means:

* A grace of the elves allows Seren spirits to spawn, which reward the player with an item from the rare drop table. It can also be charged with signs of the porter to bank items. However, be aware that the grace of the elves has a high upfront cost as it becomes permanently untradeable once equipped for the first time.
* Having a Luck of the Dwarves equipped allows the player to obtain the best drops from Seren spirits and also increases the chance of getting metamorphic geodes.
* Tagga's corehammer gives the player +10% critical strike chance and +35 critical strike damage. It also has a 9% chance of producing deathspore arrow tips.

This guide assumes the player is mining {{lc:{{#var:best_ore}}}}, which is currently the most valuable based on Grand Exchange prices. The following table compares the value of the ore produced per hour if mining other ores:
}}
{| class="wikitable sortable"
! colspan="2" class="unsortable" | Ore !! GE price !! GE Volume !! GP per hour !! Difference in profit from mining {{lc:{{#var:best_ore}}}}
|-
| {{plinkt|Novite ore}} || {{Coins|{{GEP|Novite ore}}}} || {{GEVolume|Novite ore}} || {{Coins|175*{{GEP|Novite ore}}}} || {{Coins|175*({{GEP|Novite ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Bathus ore}} || {{Coins|{{GEP|Bathus ore}}}} || {{GEVolume|Bathus ore}} || {{Coins|175*{{GEP|Bathus ore}}}} || {{Coins|175*({{GEP|Bathus ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Marmaros ore}} || {{Coins|{{GEP|Marmaros ore}}}} || {{GEVolume|Marmaros ore}} || {{Coins|175*{{GEP|Marmaros ore}}}} || {{Coins|175*({{GEP|Marmaros ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Kratonium ore}} || {{Coins|{{GEP|Kratonium ore}}}} || {{GEVolume|Kratonium ore}} || {{Coins|175*{{GEP|Kratonium ore}}}} || {{Coins|175*({{GEP|Kratonium ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Fractite ore}} || {{Coins|{{GEP|Fractite ore}}}} || {{GEVolume|Fractite ore}} || {{Coins|175*{{GEP|Fractite ore}}}} || {{Coins|175*({{GEP|Fractite ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Zephyrium ore}} || {{Coins|{{GEP|Zephyrium ore}}}} || {{GEVolume|Zephyrium ore}} || {{Coins|175*{{GEP|Zephyrium ore}}}} || {{Coins|175*({{GEP|Zephyrium ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Argonite ore}} || {{Coins|{{GEP|Argonite ore}}}} || {{GEVolume|Argonite ore}} || {{Coins|175*{{GEP|Argonite ore}}}} || {{Coins|175*({{GEP|Argonite ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Katagon ore}} || {{Coins|{{GEP|Katagon ore}}}} || {{GEVolume|Katagon ore}} || {{Coins|175*{{GEP|Katagon ore}}}} || {{Coins|175*({{GEP|Katagon ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Gorgonite ore}} || {{Coins|{{GEP|Gorgonite ore}}}} || {{GEVolume|Gorgonite ore}} || {{Coins|175*{{GEP|Gorgonite ore}}}} || {{Coins|175*({{GEP|Gorgonite ore}} - {{GEP|{{#var:best_ore}}}})}}
|-
| {{plinkt|Promethium ore}} || {{Coins|{{GEP|Promethium ore}}}} || {{GEVolume|Promethium ore}} || {{Coins|175*{{GEP|Promethium ore}}}} || {{Coins|175*({{GEP|Promethium ore}} - {{GEP|{{#var:best_ore}}}})}}
|}
