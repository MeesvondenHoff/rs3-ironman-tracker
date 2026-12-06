# Small cash bag

Bron: https://runescape.wiki/w/Small_cash_bag (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37311323 · 2026-12-01

{{R2Rbox/mtx}}
{{Infobox Item
|name = Small cash bag
|image = 
|release = 1 February 2013
|update = Squeal of Fortune: Cash Bags
|removal = 23 November 2026
|removalupdate = The Week Ahead: Ghrazi Blood Knights 4k, Late Game Rebalance & MTX Item Cleanup
|members = No
|quest = No
|tradeable = No
|bankable = No
|stacksinbank = No
|equipable = No
|stackable = No
|disassembly = No
|options = Open, Destroy
|value = 1000
|convert = 0
|alchable = No
|destroy = Your item will be destroyed permanently and it may not be reclaimable.
|kept = alwaysinclwild
|examine = Contains a small amount of coins.
|weight = 1.000
|configname = wof_cash_bag_small
|id = 27153
}}

The small cash bag was a common item won from Treasure Hunter or obtained from other sources. When opened, it would give the player coins based on the player's total level. This item was unavailable to Ironman Mode players.

If opened on a non-members server, members skills above level 5 (above level 20 for Archaeology and Necromancy) would not be counted towards the skill total for the calculation.

At maximum total level of 3,200, the cash amount was 11,059 or 12,522 coins (no amount in between).

A setting to auto-redeem cash bag prizes could be enabled in the Treasure Hunter interface.
{{clear|left}}

== Historic formula ==
The formula for coin value is unknown. Historically, the coins received from a small cash bag was a random number between <math>0.9X</math> and <math>1.1X</math>, where <math>X</math> depends on the player's total level.{{CiteGeneral|url=http://services.runescape.com/m=rswiki/en/Small_cash_bag|title=Small cash bag|author=RuneScape Wiki contributors|publisher=Jagex|accessdate=2017-01-05|archiveurl=https://reldo.runescape.wiki/i/14849250|archivedate=31 December 2015}} In the formula below, <math>L</math> is your total level.

<math>
X = 
\begin{cases}
750 + \left ( \frac{L}{27} - 1 \right ) \times 22 & \text{if }L < 324 \\
1000 + \left ( \frac{L}{27} - 12 \right ) \times 75 & \text{if }324 \le L < 1404 \\
4000 + \left ( \frac{L}{27} - 52 \right ) \times 125 & \text{if }1404 \le L < 2268 \\
8000 + \left ( \frac{L}{27} - 84 \right ) \times 133 & \text{if }L \ge 2268
\end{cases}
</math>

This means that it was possible to receive the following amounts of coins at the threshold total levels:
{| class="wikitable"
! Total level !! Coins
|-
| 38 || {{Cash bag value|size=small|level=38}}
|-
| 324 || {{Cash bag value|size=small|level=324}}
|-
| 1404 || {{Cash bag value|size=small|level=1404}}
|-
| 2268 || {{Cash bag value|size=small|level=2268}}
|-
| {{g|total level}} || {{Cash bag value|size=small|level={{g|total level}}}}
|}

==Drop sources==
{{Drop sources}}

==Transcript==
{{Hastranscript|item}}

==Update history==
{{UH|
* {{UL|type=update|update=The Week Ahead: Ghrazi Blood Knights 4k, Late Game Rebalance & MTX Item Cleanup|date=23 November 2026}}
** Removed from game.

* {{UL|type=patch|update=Patch Notes (11 March 2019)|date=11 March 2019}}
** Cash Bags have been adjusted to always be kept on death.

* {{UL|type=patch|update=Patch Notes (15 January 2018)|date=15 January 2018}}
** Players can now auto-redeem cash bags won from Treasure Hunter.

* {{UL|type=update|update=Squeal of Fortune: Cash Bags|date=1 February 2013}}
** Added to game.
}}

==References==
{{Reflist}}

{{Squeal of Fortune}}
{{Treasure Hunter}}
