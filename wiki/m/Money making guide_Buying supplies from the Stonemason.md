# Money making guide/Buying supplies from the Stonemason

Bron: https://runescape.wiki/w/Money_making_guide/Buying_supplies_from_the_Stonemason (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36522786 · 2024-09-13
Categorieën: MMG/Recurring

{{Mmgtable recurring
|Define variables=

{{#vardefine:limestone_qty|{{#ifexpr:{{GEP|Limestone brick}} > {{GEValue|Limestone brick}} and {{GEVolume|Limestone brick|,=no}} > 10 * 500|500|0}}}}
{{#vardefine:marble_qty|{{#ifexpr:{{GEP|Marble block}} > {{GEValue|Marble block}} and {{GEVolume|Marble block|,=no}} > 10 * 30|30|0}}}}
{{#vardefine:gold_qty|{{#ifexpr:{{GEP|Gold leaf}} > {{GEValue|Gold leaf}} and {{GEVolume|Gold leaf|,=no}} > 10 * 30|30|0}}}}
{{#vardefine:magic_qty|{{#ifexpr:{{GEP|Magic stone}} > {{GEValue|Magic stone}} and {{GEVolume|Magic stone|,=no}} > 10 * 30|30|0}}}}
|Activity = Buying supplies from the Stonemason
|Image = 
|Activity Time = 7
|Recurrence Time = 24 hours
|Skill = None
|Quest = None
|Other = None
|Other Benefits = None
|Input1 = Coins
|Input1value = 1
|Input1num =
    {{#var:limestone_qty}} * {{GEValue|Limestone brick}}
  + {{#var:marble_qty}} * {{GEValue|Marble block}}
  + {{#var:gold_qty}} * {{GEValue|Gold leaf}}
  + {{#var:magic_qty}} * {{GEValue|Magic stone}}
|Output1 = Limestone brick
|Output1num = {{#var:limestone_qty}}
|Output2 = Marble block
|Output2num = {{#var:marble_qty}}
|Output3 = Gold leaf
|Output3num = {{#var:gold_qty}}
|Output4 = Magic stone
|Output4num = {{#var:magic_qty}}
|Location = Keldagrim
|Category = Collecting
|Details = The Keldagrim Stonemason shop run by the Stonemason in Keldagrim supplies a small number of expensive construction materials. One of these, gold leaves is consistently profitable to buy from him and sell on the Grand Exchange. Purchase the items listed in the Outputs section above with non-zero quantities; those listed at zero quantity are either not profitable or do not have a high enough trade volume to support reliable sales.

The easiest way to get to the Stonemason is using the Luck of the Dwarves teleport, which brings the player just north-east of his shop. Alternatively, use the Keldagrim trapdoor in the north-west corner of the Grand Exchange. The Stonemason's shop is located in the southernmost part of Keldagrim West. Buy all of his limestone bricks — this should take 18 trips to the bank, which is found to the north-west. In the past his other stock has occasionally been profitable, but this is often not the case as those items see little use and can be obtained in small amounts at lower costs - either from the Bandit Duty Free shop in the case of marble blocks and gold leaf, or as a rare reward from Menaphite gift offerings for magic stone.

Once you've collected all the materials you want to buy, you can sell them on the Grand Exchange.
}}
