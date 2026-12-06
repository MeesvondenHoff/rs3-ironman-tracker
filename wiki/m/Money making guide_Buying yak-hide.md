# Money making guide/Buying yak-hide

Bron: https://runescape.wiki/w/Money_making_guide/Buying_yak-hide (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37035853 · 2026-05-07
Categorieën: MMG/Recurring

{{Mmgtable recurring
|Define variables = 

{{#vardefine:contraband yak produce|(70*50)}}

|Activity = Buying Yak-hide packs
|Image = 
|Activity Time = 1
|Recurrence Time = 1 week
|Skill = 
*{{mmgreq|Fletching|25}}
*{{mmgreq|Construction|20}}
*{{mmgreq|Woodcutting|54}}
*{{mmgreq|Crafting|46}}
*{{mmgreq|Agility|40}}
|Quest = 
* {{mmgreq|The Fremennik Isles}}
* {{mmgreq|The Fremennik Trials}}
|Input1 = Coins
|Input1num = {{#expr:0{{#ifexpr:{{GEValue|Yak-hide}}<{{GEP|Yak-hide}}|+(
{{#var:contraband yak produce}})*
{{GEValue|Yak-hide}}}}}}
|Input1value = 1

|Output1 = Yak-hide
|Output1num = {{#ifexpr:{{GEValue|Yak-hide}}<{{GEP|Yak-hide}}|{{#expr:
{{#var:contraband yak produce}}}}|0}}
|Output1note = {{#ifexpr:{{GEValue|Yak-hide}}>={{GEP|Yak-hide}}|Not currently profitable}}

|Location = {{NPC map|npcname=Vanligga Gastfrihet|x=2407|y=3813|r=7|caption=Vanligga Gastfrihet on Jatizso}}
|Category = Collecting
|Details = After completing The Fremennik Isles, Vanligga Gastfrihet will sell you 70 Yak-hide packs per week.

There are multiple ways to get to Jatizso, but the easiest are using a Rellekka tablet and running north to the Rellekka dock, using the Fremennik Province lodestone, using the Lunar Isle lodestone and using the Lady Zay and Lokar Searunner to get to Rellekka, or by simply toggling the Enchanted lyre teleport to Jatizso, after completion of the elite Fremennik Tasks.

Once on the island, head to the store and purchase the 70 Yak-Hide packs. Additionally, one can use Surge to travel nearly instantly to Vanligga Gastfrihet by moving one square northwest from the square immediately north of the banker Magnus Gram and using Surge. Alternatively, by clicking on Vanligga and immediately using Surge.  After you have bought all of them, you can sell them on the Grand Exchange, where they should sell quickly as they are popular Summoning tertiaries.
}}
Yak-hide packs respawn gradually over 1 week. They can be bought at any time with the reduced stock.
