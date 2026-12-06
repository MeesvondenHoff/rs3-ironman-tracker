# Treasure Trails/Rewards

Bron: https://runescape.wiki/w/Treasure_Trails/Rewards (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37312760 · 2026-12-01
Categorieën: Treasure Trails rewards

{{Incomplete|Post-Master Clues/Rework}}
{{Cleanup|The article incorrectly refers to chances per casket as chances per clue. (A trail leading to a casket has multiple clues.)}}
This page is about the mechanics of how a Treasure Trail's rewards are determined and calculations from this to determine drop chances of each reward.

Most treasure trails operate on a series of drop tables with associated chances to access. They start with an initial table which contains all the rewards common to all levels of trails - sweets, meerkats, god pages, etc - and a chance to enter the treasure trail's rare table, containing all of the clue's specific rewards (some of which may be on subtables within the rare table).

The vocabulary used here can be confusing, so here are a number of definitions of terms used on this page:
* Droptable<br />A list of things that can be dropped and their associated chances. Can contain another droptable.
* (Droptable) slot<br />One of the things on the droptable. This may be an item or another droptable.
* Reward spot<br />A place on the treasure trail reward interface which can contain an item. A treasure trail generates at least 2 of these per reward. Each tier of treasure trail has a minimum number of reward spots it will create, and then it will add 0-2 extra spots randomly.<br />If the same item is generated for multiple spots, they will combine into one stack (commonly occurs with runes), which may make a treasure trail appear to generate less than it should.
* 1/x<br />The value given in the column is the x value in the 1/x. So a value of 15 in the column means the chance is 1/15, or 1-in-15.
* x SF<br />The value in the column has been rounded to x {{wp|significant figures}}.
* Roll<br />Generate a random number in order to choose a droptable slot, or other number needing to be generated randomly. Each number is equally likely to occur, giving rolls a uniform distribution.
* Any text with a {{hover|dotted underline|Like this!}} has hover text with further explanation.

In order to calculate the per-treasure trail chances, one needs to use a {{wp|binomial distribution}}, taking the number of trials n to be the average number of reward spots of that treasure trail tier, and p to be the per-spot chance of getting the items, then calculating the probability of receiving greater than zero of the item. In statistics notation:

<math>\begin{align}
X \sim & Bin(average\ reward\ spots,per-spot\ chance) \\
& \text{Find } P(X > 0) \\
& = 1 - P(X = 0)
\end{align}</math>

Most spreadsheet programs can do this natively. One can verify these values using a {{wp|Wolfram Alpha}} query, such as this (https://www.wolframalpha.com/input/?i=P%5BX%3E0%5D+for+X~binomial+distribution%2C+n%3D5+p%3D3%2F25600) for barrows dye from a hard treasure trail; in Microsoft Excel or Google Sheets, this is performed using <code>=1-BINOMDIST(0,5,3/25600,true)</code> (see documentation: Excel (https://support.office.com/en-gb/article/BINOM-DIST-function-c5ae37b6-f39c-4be2-94c2-509a1480770c), Sheets (https://support.google.com/docs/answer/3093987)).

==General mechanism==
Each treasure trail tier, when completed, first decides how many rewards are given. This is the minimum amount (2 for easy, 3 for medium, 4 for hard and elite), with the result of a 0-2 roll added. Since it is equally likely to be 0, 1, or 2, the average is 1, so the average number of rewards the treasure trail will give is the minimum plus one.

Once the number of rewards are chosen, the rewards are generated. This is usually a series of rolls:
* The first roll is against the common reward table
** Most of the slots contain the 'common' rewards of the treasure trail (runes, normal staves, normal gear, materials, etc); none of these are treasure-trail-specific rewards
** One slot leads to the global table, which contains god pages, meerkats, sweets, etc
** One slot leads to the rare table for that treasure trail
* If the global or rare table is obtained, another roll is performed
** Depending on the result of the second roll, a third (or more) roll may be performed to determine precise rewards

==Global table==
{{Main|Treasure Trails/Rewards/Any level}}
The table that all treasure trails can pull rewards from (which includes god pages, meerkat pouches and scrolls, purple sweets, bonus XP stars, etc) is positioned in the top level droptable for each treasure trail tier. This means each treasure trail tier has a different chance to access it.

If the treasure trail doesn't generate a reward by the time it reaches its last reward spot, it will give an item from this table.

Biscuits have a cap of 200 - once this cap is met, further biscuit rewards are replaced by purple sweets.

==Easy==
{{Main|Treasure Trails/Rewards/Easy}}
Easy treasure trails generate a minimum of 2 reward spots and a maximum of 4, giving an average of 3 rewards.
{| class="wikitable"
|+
!Image
!Name
|-
|{{plinkp|Willow composite bow}} {{plinkp|Yew composite bow}} {{plinkp|Magic composite bow}}
|Willow, yew, or magic composite bows
|-
|{{plinkp|Black full helm (t)}}{{plinkp|Black platebody (t)}}{{plinkp|Black platelegs (t)}}{{plinkp|Black plateskirt (t)}}{{plinkp|Black kiteshield (t)}}
|A piece of Black trimmed armour set (lg) or (sk)
|-
|{{plinkp|Black full helm (g)}}{{plinkp|Black platebody (g)}}{{plinkp|Black platelegs (g)}}{{plinkp|Black plateskirt (g)}}{{plinkp|Black kiteshield (g)}}
|A piece of Black gold-trimmed armour set (lg) or (sk)
|-
|{{plinkp|Black beret}} {{plinkp|Blue beret}} {{plinkp|White beret}}
|Black, blue, or White beret
|-
|{{plinkp|Highwayman mask}}
|Highwayman mask
|-
|{{plinkp|Wizard hat (t)}} {{plinkp|Wizard robe top (t)}} {{plinkp|Wizard robe skirt (t)}}
|Wizard hat (t), Wizard robe top (t), or Wizard robe skirt (t)
|-
|{{plinkp|Wizard hat (g)}} {{plinkp|Wizard robe top (g)}} {{plinkp|Wizard robe skirt (g)}}
|Wizard hat (g), Wizard robe top (g), or Wizard robe skirt (g)
|-
|{{plinkp|Studded body (t)}} {{plinkp|Studded chaps (t)}}
|Studded body (t) or Studded chaps (t)
|-
|{{plinkp|Studded body (g)}} {{plinkp|Studded chaps (g)}}
|Studded body (g) or Studded chaps (g)
|-
|{{plinkp|Black helm (h1)}}{{plinkp|Black platebody (h2)}}{{plinkp|Black platelegs (h3)}}{{plinkp|Black plateskirt (h4)}}{{plinkp|Black shield (h5)}}
|A piece of Black heraldic armour (h1—h5)
|-
|{{plinkp|Blue elegant blouse}} {{plinkp|Green elegant shirt}} {{plinkp|Red elegant shirt}}
|A piece of Blue, Green, or Red elegant outfit
|-
|{{plinkp|Bob shirt (purple)}} {{plinkp|Bob shirt (red)}} {{plinkp|Bob shirt (blue)}} {{plinkp|Bob shirt (green)}} {{plinkp|Bob shirt (black)}}
|A Bob shirt
|-
|{{plinkp|Flared trousers}} {{plinkp|Sleeping cap}} {{plinkp|Powdered wig}} {{plinkp|Pantaloons}}
|Flared trousers, Sleeping cap, Powdered wig, or Pantaloons
|-
|{{plinkp|Saradomin robe top}} {{plinkp|Saradomin robe legs}} {{plinkp|Guthix robe top}} {{plinkp|Guthix robe legs}} {{plinkp|Zamorak robe top}} {{plinkp|Zamorak robe legs}}
|Saradomin, Guthix, or Zamorak robe top or legs
|-
|{{plinkp|Amulet of magic (t)}}
|Amulet of magic (t)
|-
|{{plinkp|Black cane}}
|Black cane
|-
|{{plinkp|Spiked helmet}}
|Spiked helmet
|-
|{{plinkp|Suitcase}} {{plinkp|Off-hand suitcase}}
|Suitcase or Off-hand suitcase
|-
|{{plinkp|Bonus XP star (small)}}
|Bonus XP star (small)
|}

==Medium==
{{Main|Treasure Trails/Rewards/Medium}}
Medium treasure trails generate a minimum of 3 reward spots and a maximum of 5, giving an average of 4 rewards.

The chance of getting any medium-treasure-trail-specific item is about 1/3 per casket. 

The medium treasure trail reward table has 74 slots, each containing 1 unique item from the list of medium treasure trail rewards with the following exceptions:

* Strength Amulet (t) has 3 slots on the table.
* Pith helmet has 2 slots on the table.
* The five animal masks (Sheep, Penguin, Bat, Cat, Wolf) share 1 slot on the table. From there it is a 1/5 roll to determine which mask is received.
* The briefcase and off-hand briefcase share 1 slot on the table. From there it is a 1/2 roll to determine which briefcase is received.
* The three checkered shirts share 1 slot on the table. From there it is a 1/3 roll to determine which shirt is received.
* Each set of elegant takes 1 slot of the table, totaling 4 slots for the 4 sets. Each slot then has a 1/2 roll to determine if the top or bottom piece is received.

From this information one can estimate it is around a 1/222 chance per casket to hit a specific slot on the table, making animal masks the rarest medium treasure trail item with a 1/1110 chance per casket at getting a specific mask.

As we were not provided specific information for medium treasure trails like we were hard, elite, and masters, this information has been determined off of a sample of 16500 medium caskets.
{| class="wikitable"
|+
!Image
!Name
|-
|{{plinkp|Yew composite bow}}{{plinkp|Magic composite bow}}
|Yew or magic composite bow
|-
|{{plinkp|Adamant full helm (t)}}{{plinkp|Adamant platebody (t)}}{{plinkp|Adamant platelegs (t)}}{{plinkp|Adamant plateskirt (t)}}{{plinkp|Adamant kiteshield (t)}}
|A piece of Trimmed adamant armour
|-
|{{plinkp|Adamant full helm (g)}}{{plinkp|Adamant platebody (g)}}{{plinkp|Adamant platelegs (g)}}{{plinkp|Adamant plateskirt (g)}}{{plinkp|Adamant kiteshield (g)}}
|A piece of Gold-trimmed adamant armour
|-
|{{plinkp|Ranger boots}}
|Ranger boots
|-
|{{plinkp|Wizard boots (t)}}
|Wizard boots (t)
|-
|{{plinkp|Black headband}}{{plinkp|Red headband}}{{plinkp|Brown headband}}
|Black, red, or brown headbands
|-
|{{plinkp|Red boater}}{{plinkp|Orange boater}}{{plinkp|Blue boater}}{{plinkp|Green boater}}{{plinkp|Black boater}}
|Red, orange, blue, green, or black boaters
|-
|{{plinkp|Green dragonhide body (t)}}{{plinkp|Green dragonhide chaps (t)}}
|A piece of Trimmed green dragonhide armour
|-
|{{plinkp|Green dragonhide body (g)}}{{plinkp|Green dragonhide chaps (g)}}
|A piece of Gold-trimmed green dragonhide armour
|-
|{{plinkp|Adamant helm (h1)}}{{plinkp|Adamant platebody (h2)}}{{plinkp|Adamant platelegs (h3)}}{{plinkp|Adamant plateskirt (h4)}}{{plinkp|Adamant shield (h5)}}
|A piece of Adamant heraldic armour (h1—h5)
|-
|{{plinkp|Black elegant shirt}}{{plinkp|Black elegant legs}}{{plinkp|White elegant blouse}}{{plinkp|White elegant skirt}}{{plinkp|Purple elegant shirt}}{{plinkp|Purple elegant legs}}
|A piece of Black, White, or Purple elegant costumes
|-
|{{plinkp|Saradomin mitre}}{{plinkp|Guthix mitre}}{{plinkp|Zamorak mitre}}
|Saradomin, Guthix, or Zamorak mitre
|-
|{{plinkp|Saradomin cloak}}{{plinkp|Guthix cloak}}{{plinkp|Zamorak cloak}}
|Saradomin, Guthix, or Zamorak cloak
|-
|{{plinkp|Armadyl robe top}}{{plinkp|Armadyl robe legs}}{{plinkp|Bandos robe top}}{{plinkp|Bandos robe legs}}{{plinkp|Ancient robe top}}{{plinkp|Ancient robe legs}}
|Armadyl, Bandos, or Ancient robe top or legs
|-
|{{plinkp|Penguin mask}}{{plinkp|Sheep mask}}{{plinkp|Bat mask}}{{plinkp|Cat mask}}{{plinkp|Wolf mask}}
|Penguin, Sheep, Bat, Cat, or Wolf animal masks.
|-
|{{plinkp|Strength amulet (t)}}
|Amulet of strength (t)
|-
|{{plinkp|Adamant cane}}
|Adamant cane
|-
|{{plinkp|Pith helmet}}
|Pith helmet
|-
|{{plinkp|Briefcase}}{{plinkp|Off-hand briefcase}}
|Briefcase, Off-hand briefcase
|-
|{{plinkp|Blue checkered shirt}}{{plinkp|Green checkered shirt}}{{plinkp|Purple checkered shirt}}
|Blue, Green, or Purple checkered shirt
|-
|{{plinkp|Bonus XP star (medium)}}
|Bonus XP star (medium)
|}

==Hard==
{{Main|Treasure Trails/Rewards/Hard}}
Hard treasure trail rewards begin with a droptable with 16 slots. One of these enters the hard-treasure-trail-specific droptable containing 96 slots; this table is documented below. Of the top level droptable, some of the remaining slots leads to the Treasure Trails/Rewards/Any level, and the remaining 14 are assigned to general reward items (mahogany planks, rune equipment, etc). (Technically the top level table is much larger than 16, but simplifies to very close to 1/16 to access the rare table.)

Hard treasure trails generate a minimum of 4 reward spots and a maximum of 6, giving an average of {{#vardefineecho:rewardspertreasuretrail|5}} rewards.

;Notes
* All of the following items occupy one droptable slot on the rare table directly; a third roll is not performed
** The items grouped together are grouped for comparison only, they are not grouped in the table itself

{| class="wikitable align-right-3 align-right-4 align-right-5 align-right-6"
|+ Rare table
! colspan="2" | Item
! Droptable slots<br />occupied
! Per-reward-spot<br />(1/x)
! Per-casket approx.<br />(1/x)
! Per-casket exact<br />5 SF
|-
| Any god-trimmed rune armour
| rowspan="2" | 15 total pieces:<br />{{plinkp|Rune full helm (Guthix)}} {{plinkp|Rune platebody (Guthix)}} {{plinkp|Rune platelegs (Guthix)}} {{plinkp|Rune plateskirt (Guthix)}} {{plinkp|Rune kiteshield (Guthix)}}<br />{{plinkp|Rune full helm (Saradomin)}} {{plinkp|Rune platebody (Saradomin)}} {{plinkp|Rune platelegs (Saradomin)}} {{plinkp|Rune plateskirt (Saradomin)}} {{plinkp|Rune kiteshield (Saradomin)}}<br />{{plinkp|Rune full helm (Zamorak)}} {{plinkp|Rune platebody (Zamorak)}} {{plinkp|Rune platelegs (Zamorak)}} {{plinkp|Rune plateskirt (Zamorak)}} {{plinkp|Rune kiteshield (Zamorak)}}
{{/t|15|102.9}}
| Any specific part
{{/t|1|1544}}
|-
| Any trimmed rune armour
| rowspan="2" | 10 total pieces:<br />{{plinkp|Rune full helm (t)}} {{plinkp|Rune platebody (t)}} {{plinkp|Rune platelegs (t)}} {{plinkp|Rune plateskirt (t)}} {{plinkp|Rune kiteshield (t)}}<br />{{plinkp|Rune full helm (g)}} {{plinkp|Rune platebody (g)}} {{plinkp|Rune platelegs (g)}} {{plinkp|Rune plateskirt (g)}} {{plinkp|Rune kiteshield (g)}}
{{/t|10|154.4}}
| Any specific part
{{/t|1|1544}}
|-
| Any heraldic rune armour
| rowspan="2" | 25 total pieces:<br />{{plinkp|Rune helm (h1)}} {{plinkp|Rune platebody (h1)}} {{plinkp|Rune platelegs (h1)}} {{plinkp|Rune plateskirt (h1)}} {{plinkp|Rune shield (h1)}}<br />{{plinkp|Rune helm (h2)}} {{plinkp|Rune platebody (h2)}} {{plinkp|Rune platelegs (h2)}} {{plinkp|Rune plateskirt (h2)}} {{plinkp|Rune shield (h2)}}<br />{{plinkp|Rune helm (h3)}} {{plinkp|Rune platebody (h3)}} {{plinkp|Rune platelegs (h3)}} {{plinkp|Rune plateskirt (h3)}} {{plinkp|Rune shield (h3)}}<br />{{plinkp|Rune helm (h4)}} {{plinkp|Rune platebody (h4)}} {{plinkp|Rune platelegs (h4)}} {{plinkp|Rune plateskirt (h4)}} {{plinkp|Rune shield (h4)}}<br />{{plinkp|Rune helm (h5)}} {{plinkp|Rune platebody (h5)}} {{plinkp|Rune platelegs (h5)}} {{plinkp|Rune plateskirt (h5)}} {{plinkp|Rune shield (h5)}}
{{/t|25|61.8}}
| Any specific part
{{/t|1|1544}}
|-
| Any trimmed dragonhide
| rowspan="2" | 4 total pieces:<br />{{plinkp|Blue dragonhide body (t)}} {{plinkp|Blue dragonhide chaps (t)}} {{plinkp|Blue dragonhide body (g)}} {{plinkp|Blue dragonhide chaps (g)}}
{{/t|4|386}}
| Any specific part
{{/t|1|1544}}
|-
| Any enchanted part
| rowspan="2" | 3 total pieces:<br />{{plinkp|Enchanted hat}} {{plinkp|Enchanted top}} {{plinkp|Enchanted robe}}
{{/t|3|514.7}}
| Any specific part
{{/t|1|1544}}
|-
| Any vestment part
| rowspan="2" | 12 total pieces:<br />{{plinkp|Guthix stole}} {{plinkp|Saradomin stole}} {{plinkp|Zamorak stole}}<br />{{plinkp|Guthix crozier}} {{plinkp|Saradomin crozier}} {{plinkp|Zamorak crozier}}<br />{{plinkp|Armadyl mitre}} {{plinkp|Bandos mitre}} {{plinkp|Ancient mitre}}<br />{{plinkp|Armadyl cloak}} {{plinkp|Bandos cloak}} {{plinkp|Ancient cloak}}
{{/t|12|128.7}}
| Any specific part
{{/t|1|1544}}
|-
| Any blessed dragonhide
| rowspan="2" | 12 total pieces:<br />{{plinkp|Blessed dragonhide coif (Guthix)}} {{plinkp|Blessed dragonhide body (Guthix)}} {{plinkp|Blessed dragonhide chaps (Guthix)}} {{plinkp|Blessed dragonhide vambraces (Guthix)}}<br />{{plinkp|Blessed dragonhide coif (Saradomin)}} {{plinkp|Blessed dragonhide body (Saradomin)}} {{plinkp|Blessed dragonhide chaps (Saradomin)}} {{plinkp|Blessed dragonhide vambraces (Saradomin)}}<br />{{plinkp|Blessed dragonhide coif (Zamorak)}} {{plinkp|Blessed dragonhide body (Zamorak)}} {{plinkp|Blessed dragonhide chaps (Zamorak)}} {{plinkp|Blessed dragonhide vambraces (Zamorak)}}
{{/t|12|128.7}}
| Any specific part
{{/t|1|1544}}
|-
| Any cavalier
| rowspan="2" | 3 total pieces:<br />{{plinkp|Tan cavalier}} {{plinkp|Dark cavalier}} {{plinkp|Black cavalier}}
{{/t|3|514.7}}
|-
| Any specific cavalier
{{/t|1|1544}}
|-
| colspan="2" | {{plink|Pirate's hat}}
{{/t|1|1544}}
|-
| colspan="2" | {{plink|Robin Hood hat}}
{{/t|1|1544}}
|-
| colspan="2" | {{plink|Amulet of fury (t)}}
{{/t|1|1544}}
|-
| colspan="2" | {{plink|Amulet of glory (t)}}
{{/t|1|1544}}
|-
| colspan="2" | {{plink|Top hat}}
{{/t|1|1544}}
|-
| colspan="2" | {{plink|Rune cane}}
{{/t|1|1544}}
|}

The remaining 6 droptable slots each lead to a different subtable. These are discussed here and then the chances of each item follow in another table.

# Animal masks<br />The animal mask droptable contains 3 slots, each assigned to an available animal mask (fox, unicorn, black unicorn).
# Dragon masks<br />The dragon mask droptable contains 3 slots, each assigned to an available dragon mask (green, blue, red).
# Sack of effigies<br />The sack of effigies droptable has 30 slots; one of these is the sack of effigies, and the remaining 29 lead to another droptable. This table has 120 slots; one is the explosive barrel and the remaining 119 are coins (25,000)
# Backstab table<br />The backstab droptable has 15 slots; one of these is the backstab cape, and the remaining 14 slots are coins (around 10,000).
# Dyes<br />The dyes table has 10 slots; one of these is shadow dye, and the remaining 9 lead to another droptable. This table has 5 slots; one is barrows dye and the remaining 4 are coins (around 20,000)
# Mega-rare<br />The 'mega rare' table contains 11 slots.
#* The parts of the gilded rune set take 1 slot each (5 total)
#* 4 slots are used by each potion set (1 slot each for 15 super energy, 15 super restore, 15 antifire, and 5 super 'sets' [attack, strength, defence])
#* 1 slot is a starved ancient effigy (or 2,500 coins if 5 effigies are already owned)
#* The final slot leads to another table. This final table has 12 slots, each occupied by a part of third age armour (mage, ranger, warrior sets).

* All of the following items are part of one of the above subtables and are not directly on the rare table; a third (and sometimes fourth) roll is performed to obtain them
{| class="wikitable align-right-3 align-right-4 align-right-5"
|+ Subtables
! colspan="2" | Item
! Per-reward-spot<br />(1/x)
! Per-casket approx.<br />(1/x)
! Per-casket exact<br />5 SF
|-
| Any animal mask
| rowspan="2" | 3 total:<br />{{plinkp|Fox mask}} {{plinkp|White unicorn mask}} {{plinkp|Black unicorn mask}}
{{/t2|1544}}
| Any specific mask
{{/t2|4632}}
|-
| Any dragon mask
| rowspan="2" | 3 total:<br />{{plinkp|Green dragon mask}} {{plinkp|Blue dragon mask}} {{plinkp|Red dragon mask}} 
{{/t2|1544}}
| Any specific mask
{{/t2|4632}}
|-
| colspan="2" | {{plink|Sack of effigies}}
{{/t2|46080}}
|-
| rowspan="3" | {{plink|Coins|pic=Coins 10000}}
| 10,000 from backstab table
{{/t2|1655}}
|-
| 20,000 from dyes table
{{/t2|2133}}
|-
| 25,000 from explosive barrel table
{{/t2|1557}}
|-
| colspan="2" | {{plink|Explosive barrel}}
{{/t2|185309}}
|-
| colspan="2" | {{plink|Backstab cape}}
{{/t2|23164}}
|-
| colspan="2" |{{plink|Shadow dye}}
{{/t2|15442}}
|-
| colspan="2" |{{plink|Barrows dye}}
{{/t2|8579}}
|-
| Any gilded rune
| rowspan="2" | 5 total parts:<br />{{plinkp|Rune full helm (Gilded)}} {{plinkp|Rune platebody (Gilded)}} {{plinkp|Rune platelegs (Gilded)}} {{plinkp|Rune plateskirt (Gilded)}} {{plinkp|Rune kiteshield (Gilded)}}
{{/t2|3397}}
| Any specific gilded
{{/t2|16987}}
|-
| Any potion set
| rowspan="2" | 4 total options:<br />15 {{plinkp|super energy (4)}}, 15 {{plinkp|super restore (4)}}, 15 {{plinkp|antifire (4)}},<br />or 5 of each of {{plinkp|Super attack (4)}}{{plinkp|Super strength (4)}}{{plinkp|Super defence (4)}}
{{/t2|4246}}
| Any specific potion set
{{/t2|16987}}
|-
| colspan="2" | {{plink|Starved ancient effigy}}
{{/t2|16987}}
|-
| Any third age part
| rowspan="2" | 12 total:<br />{{plinkp|Third age full helmet}} {{plinkp|Third age platebody}} {{plinkp|Third age platelegs}} {{plinkp|Third age kiteshield}}<br />{{plinkp|Third age mage hat}} {{plinkp|Third age robe top}} {{plinkp|Third age robe}} {{plinkp|Third age amulet}}<br />{{plinkp|Third age ranger coif}} {{plinkp|Third age ranger body}} {{plinkp|Third age ranger chaps}} {{plinkp|Third age vambraces}}
{{/t2|16987}}
| Any specific part
{{/t2|203840}}
|}
;Notes

==Elite==
{{Main|Treasure Trails/Rewards/Elite}}
Elite treasure trail rewards begin with a droptable with 14 slots. One of these enters the treasure-trail-specific droptable containing 56 slots; this table is documented below. Of the top level droptable, some of the remaining slots leads to the Treasure Trails/Rewards/Any level, and the remaining 12 are assigned to general reward items (mahogany planks, royal dragonhide, etc). (Technically the top level table is much larger than 14, but simplifies to very close to 1/14 to access the rare table.)

Elite treasure trails generate a minimum of 4 reward spots and a maximum of 6, giving an average of {{#vardefineecho:rewardspertreasuretrail|5}} rewards.

;Notes
* All of the following items occupy one droptable slot on the rare table directly; a third roll is not performed
**The items grouped together are grouped for comparison only, they are not grouped in the table itself

{| class="wikitable align-right-3 align-right-4 align-right-5 align-right-6"
|+ Rare table
! colspan="2" | Item
! Droptable slots<br />occupied
! Per-reward-spot<br />(1/x)
! Per-casket approx.<br />(1/x)
! Per-casket exact<br />5 SF
|-
| Any god-trimmed rune armour
| rowspan="2" | 15 total pieces:<br />{{plinkp|Rune full helm (Armadyl)}} {{plinkp|Rune platebody (Armadyl)}} {{plinkp|Rune platelegs (Armadyl)}} {{plinkp|Rune plateskirt (Armadyl)}} {{plinkp|Rune kiteshield (Armadyl)}}<br />{{plinkp|Rune full helm (Bandos)}} {{plinkp|Rune platebody (Bandos)}} {{plinkp|Rune platelegs (Bandos)}} {{plinkp|Rune plateskirt (Bandos)}} {{plinkp|Rune kiteshield (Bandos)}}<br />{{plinkp|Rune full helm (Ancient)}} {{plinkp|Rune platebody (Ancient)}} {{plinkp|Rune platelegs (Ancient)}} {{plinkp|Rune plateskirt (Ancient)}} {{plinkp|Rune kiteshield (Ancient)}}
{{/t|15|50.4}}
| Any specific part
{{/t|1|756}}
|-
| Any dragonhide god armour
| rowspan="2" | 12 total pieces:<br />{{plinkp|Blessed dragonhide coif (Armadyl)}} {{plinkp|Blessed dragonhide body (Armadyl)}} {{plinkp|Blessed dragonhide chaps (Armadyl)}} {{plinkp|Blessed dragonhide vambraces (Armadyl)}}<br />{{plinkp|Blessed dragonhide coif (Bandos)}} {{plinkp|Blessed dragonhide body (Bandos)}} {{plinkp|Blessed dragonhide chaps (Bandos)}} {{plinkp|Blessed dragonhide vambraces (Bandos)}}<br />{{plinkp|Blessed dragonhide coif (Zaros)}} {{plinkp|Blessed dragonhide body (Zaros)}} {{plinkp|Blessed dragonhide chaps (Zaros)}} {{plinkp|Blessed dragonhide vambraces (Zaros)}}
{{/t|12|63}}
|-
| Any specific part
{{/t|1|756}}
|-
| Any vestment part
| rowspan="2" | 6 total pieces:<br />{{plinkp|Armadyl stole}} {{plinkp|Bandos stole}} {{plinkp|Ancient stole}}<br />{{plinkp|Armadyl crozier}} {{plinkp|Bandos crozier}} {{plinkp|Ancient crozier}}
{{/t|6|126}}
| Any specific part
{{/t|1|756}}
|-
| Any animal staff
| rowspan="2" | 5 total pieces:<br />{{plinkp|Bat staff}} {{plinkp|cat staff}} {{plinkp|dragon staff}} {{plinkp|penguin staff}} {{plinkp|wolf staff}}
{{/t|5|151.2}}
| Any specific staff
{{/t|1|756}}
|-
| Any Robin Hood part
| rowspan="2" | 2 total pieces:<br />{{plinkp|Robin Hood tunic}} {{plinkp|Robin Hood tights}}
{{/t|2|756}}
| Any specific part
{{/t|1|1512}}
|-
| Any dragon armour kit
| rowspan="2" | 8 total pieces:<br />{{plinkp|Dragon full helm ornament kit (or)}} {{plinkp|Dragon platebody ornament kit (or)}} {{plinkp|Dragon platelegs/skirt ornament kit (or)}} {{plinkp|Dragon sq shield ornament kit (or)}}<br />{{plinkp|Dragon full helm ornament kit (sp)}} {{plinkp|Dragon platebody ornament kit (sp)}} {{plinkp|Dragon platelegs/skirt ornament kit (sp)}} {{plinkp|Dragon sq shield ornament kit (sp)}}
{{/t|8|94.5}}
| Any specific kit
{{/t|1|756}}
|-
| colspan="2" | {{plink|Fury ornament kit}}
{{/t|1|756}}
|}

The remaining 7 droptable slots each lead to a subtable. These are discussed here and then the chances of each item follow in another table.

# Dragon masks<br />The dragon mask droptable contains 6 slots, each assigned to an available dragon mask (black, frost, bronze, iron, steel, mithril).
# Effigy<br />The effigy droptable has 5 slots; one of these is an effigy, and the remaining 4 slots are coins (around 20,000).
# Bonus XP star<br />The star droptable has 20 slots; one of these is a bonus XP star, and the remaining 19 slots are coins (around 20,000).
#Hard/Elite dyes<br />The 'hard/elite dyes' table has 22 slots; one of these is shadow dye, and the remaining 21 lead to another droptable. This table has 16 slots; one is ice dye and the remaining 15 lead to yet another droptable. This final table has 12 slots; one is barrows dye and the remaining 11 is a re-roll token (elite).
# Third age dye<br />The third age dye table has 70 slots; one is third age dye, and the remaining 69 lead to another droptable. This table has 40 slots; 1 is the sack of effigies, and the remaining 39 lead to yet another droptable. This final table has 20 slots; one is the backstab cape and the remaining 19 is a triskelion piece.
#Blood dye   The blood dye table has 70 slots; one is blood dye, and the remaining 69 lead to another droptable. This table has 2 slots; 1 is the dragon cane, and the other is 100,000 coins.
# Mega-rare<br />The 'mega rare' table contains 51 slots.
#* One of these slots leads to a second table containing the 5 slots, each assigned to one of the 5 parts third age druidic
#* The remaining 50 slots also lead to another table; this one contains 3 slots, each assigned to one of the 3 god bows

* All of the following items are part of one of the above subtables and are not directly on the rare table; a third (and sometimes fourth) roll is performed to obtain them
{| class="wikitable align-right-3 align-right-4 align-right-5"
|+ Subtables
! colspan="2" | Item
! Per-reward-spot<br />(1/x)
! Per-casket approx.<br />(1/x)
! Per-casket exact<br />5 SF
|-
| Any dragon mask
| rowspan="2" | 6 total:<br />{{plinkp|Black dragon mask}} {{plinkp|Frost dragon mask}} {{plinkp|Bronze dragon mask}} <br />{{plinkp|Iron dragon mask}} {{plinkp|Steel dragon mask}} {{plinkp|Mithril dragon mask}}
{{/t2|756}}
|-
| Any specific mask
{{/t2|4536}}
|-
| rowspan="3" | {{plink|Coins|pic=Coins 10000}}
| 20,000 from effigy table
{{/t2|910}}
|-
| 20,000 from star table
{{/t2|766}}
|-
| 100,000 from missing a blood dye
{{/t2|839}}
|-
| colspan="2" | {{plink|Starved ancient effigy}}
{{/t2|756}}
|-
| colspan="2" | {{plink|Shadow dye}}
{{/t2|16632}}
|-
| colspan="2" | {{plink|Barrows dye}}
{{/t2|9293}}
|-
| colspan="2" | {{plink|Third Age dye}}
{{/t2|52920}}
|-
| colspan="2" | {{plink|Ice dye}}
{{/t2|12672}}
|-
| colspan="2" | {{plink|Blood dye}}
{{/t2|52920}}
|-
| colspan="2" | {{plink|Re-roll token (elite)}}
{{/t2|929}}
|-
| colspan="2" | {{plink|Dragon cane}}
{{/t2|1534}}
|-
| colspan="2" | {{plink|Sack of effigies}}
{{/t2|29542}}
|-
| colspan="2" | {{plink|Backstab cape}}
{{/t2|15732}}
|-
| colspan="2" | {{plinkp|Crystal triskelion fragment 1}}{{plinkp|Crystal triskelion fragment 2}}{{plinkp|Crystal triskelion fragment 3}} Crystal triskelion fragment
{{/t2|828}}
|-
| Any god bow
| rowspan="2" | 3 total:<br />{{plinkp|Guthix bow}} {{plinkp|Saradomin bow}} {{plinkp|Zamorak bow}}
{{/t2|771}}
| Any specific bow
{{/t2|2314}}
|-
| Any third age druidic part
| rowspan="2" | 5 total:<br />{{plinkp|Third age druidic wreath}} {{plinkp|Third age druidic robe top}} {{plinkp|Third age druidic robe bottom}} {{plinkp|Third age druidic cloak}} {{plinkp|Third age druidic staff}}
{{/t2|38314}}
| Any specific part
{{/t2|191570}}
|}

;Notes

==Master==
{{See also|Treasure Trails/Rewards/Master}}

===Obtaining===
* Most sources of elite clues have a 1% chance of upgrading to a master clue instead, including monster drops, Treasure chest decoration, etc.
* After completing Pieces of Hate, the Skeletal horror has a 1/12 (8.33%) chance to drop a master clue instead of an elite clue.
* When opening treasure trail reward caskets, the following chances apply to get a master clue:
** Elite: 1/5 (20%)
** Hard: 1/15 (6.66%)
** Medium: 1/30 (3.33%)
** Easy: 1/50 (2%)

===Initial rolls===
Master clues always have 6 rolls.

The first roll will have a 100/1400 chance of accessing the rare table, and will access the common table otherwise. If the rare table is missed, the denominator is decreased by 25 down to a maximum chance of 100/1325. If tier 4 luck is equipped, the denominator is reduced by 1% (from 1400 to 1386). Tier 4 luck is taken into account before bad luck mitigation is applied. If the roll is successful, the denominator reverts to 1400.{{fact}}

The chances are summarised below:

{| class="wikitable align-left-1 align-center-2 align-center-4" style="text-align:right;"
! rowspan="2" | Missed rolls
! colspan="2" | Next roll chance
! colspan="2" | Next roll chance (T4 luck)
|-
! Fraction
! Percent
! Fraction
! Percent
|-
| 0
| 100/1400
| 7.14%
| 100/1386
| 7.22%
|-
| 1
| 100/1375
| 7.27%
| 100/1361
| 7.35%
|-
| 2
| 100/1350
| 7.41%
| 100/1336
| 7.49%
|-
| 3
| 100/1325
| 7.55%
| 100/1311
| 7.63%
|}

===Weighted average chance===

The overall chance of a rare from a specific slot can be calculated by accounting for the scaling chance. It is confirmed that this increased rare chance is consistent for every roll of the casket, regardless of any rare rolls earlier in the casket. For the sake of some simplicity in the calculation, the original chance of 1/14 is used. Tier 4 luck only adds a 1400/1386 modifier.

Because the bad luck mitigation remains consistent for every roll in the casket, we have a continuous loop through a system with 4 states. To find the weighted chance of receiving a rare we need to calculate the chance to not receive a rare in any of the 6 rolls of the casket.<br>
State 0: your first ever casket, or your casket after receiving a rare roll. The chance of not receiving a rare is can be calculated with <math>\left(1 - \frac{100}{1400}\right)^6</math> which gives us 64.1%<br>
State 1: Bad luck mitigation (BLM) step 1. Chance of no rares is <math>\left(1 - \frac{100}{1375}\right)^6</math>, or 63.6%.<br>
State 2: BLM step 2. Chance of no rare is <math>\left(1 - \frac{100}{1350}\right)^6</math>, or 63.0%.<br>
State 3: Maximum BLM. Chance of no rare is  <math>\left(1 - \frac{100}{1325}\right)^6</math>, or 62.4%.<br>

These states feed into each other. For example: from state 0 you can return to state 0 by receiving a rare, with a chance of <math>
1-\left(\frac{1300}{1400}\right)^6
</math>, or you can reach state 1, with a chance of <math>
\left(\frac{1300}{1400}\right)^6
</math>. You cannot skip steps, so reaching state 2 and state 3 from state 0 is impossible. 
This corresponds to the matrix:
<math>
\begin{bmatrix}
1-(1300/1400)^6&(1300/1400)^6&0&0\\
1-(1275/1375)^6&0&(1275/1375)^6&0\\
1-(1250/1350)^6&0&0&(1250/1350)^6\\
1-(1225/1325)^6&0&0&(1225/1325)^6
\end{bmatrix}
</math>

Because it is a continuous system we can use the fact that in a long distribution <math>v_{{\infty}}P = v_{{\infty}}</math>
We then solve for the steady state vector <math>v</math>.
We first rewrite the equation, and factor out <math>v</math>, which leads to the equation:
<math>v(P - 1) = 0</math>

In matrix multiplication an identity matrix I is the equivalent of 1. With that, we can rewrite the whole equation to:
<math>
\begin{bmatrix}
a&b&c&d
\end{bmatrix}
\times \left(
\begin{bmatrix}
1-(1300/1400)^6&(1300/1400)^6&0&0\\
1-(1275/1375)^6&0&(1275/1375)^6&0\\
1-(1250/1350)^6&0&0&(1250/1350)^6\\
1-(1225/1325)^6&0&0&(1225/1325)^6
\end{bmatrix}
 - 
\begin{bmatrix}
1&0&0&0
\\0&1&0&0
\\0&0&1&0
\\0&0&0&1
\end{bmatrix}
\right)</math>

Solving this equation results in the calculated weighted average of a rare roll being 7.31% or 7.39% with tier 4 luck. This translates to a 36.6% chance to receive at least one rare per casket, or a 36.9% chance with tier 4 luck. This in turn averages to a rare table rate of 43.88% per casket or a 44.33% with tier 4 luck, after taking into account the possibility of multiple rare rolls within the same casket.

===Rewards===
If the rare table is successfully rolled, you then roll between 1 and 42 to determine which reward is obtained. Each of the following occupies one slot of this table, giving them a 1/42 (2.38%) chance to be chosen.

* {{plink|Flaming sword enchantment}}
* {{plink|Hobby unicorn (white)}}
* {{plink|Hobby unicorn (black)}}
* {{plink|Pyjama top}}
* {{plink|Pyjama bottoms}}
* {{plink|Pyjama slippers}}
* {{plink|Heavy chest}}
* {{plink|Bag of clues}}
* {{plink|Ring of coins}}
* {{plink|Ring of trees}}
* {{plink|Adamant dragon mask}}
* {{plink|Rune dragon mask}}
* {{plink|Dragonstone dragon mask}}
* {{plink|Onyx dragon mask}}
* {{plink|Hydrix dragon mask}}
* {{plink|Gilded boater}}
* {{plink|Gilded cavalier}}
* {{plink|Samurai kasa}}
* {{plink|Reaper ornament kit}}
* {{plink|Soul ornament kit}}
* {{plink|Tuxedo jacket}}
* {{plink|Tuxedo trousers}}
* {{plink|Tuxedo shoes}}
* {{plink|Tuxedo gloves}}
* {{plink|Tuxedo cravat}}
* {{plink|Evening bolero}}
* {{plink|Evening dipped skirt}}
* {{plink|Evening shoes}}
* {{plink|Evening gloves}}
* {{plink|Evening masquerade mask}}
* {{plink|Heated tea flask}}
* {{plink|Pack yak mask}}

The following continue with a 1/42 chance to be chosen, but then do additional rolls to determine specific rewards
* A 1/2 roll for either {{plink|Golden thread}} or {{plink|Elemental impetus}}
* A 1/3 roll for one of {{plink|Round glasses (black)}}, {{plink|Round glasses (green)}}, or {{plink|Round glasses (blue)}}
* A 1/3 roll for one of {{plink|Stylish glasses (black)}}, {{plink|Stylish glasses (green)}}, or {{plink|Stylish glasses (blue)}}
* A 1/3 roll for one of {{plink|Half-moon spectacles (black)}}, {{plink|Half-moon spectacles (green)}}, or {{plink|Half-moon spectacles (blue)}}
* A 1/180 roll for {{plink|Orlando Smith's hat}}
** If this fails, receive an {{plink|Elemental battlestaff}} instead
* A 1/28 roll for a {{plink|Shadow dye}}
** If failed, a 1/19 roll for an {{plink|Ice dye}}
*** If failed, a 1/14 roll for a {{plink|Barrows dye}}
**** If failed, get a {{plink|Re-roll token (master)}}
* A 1/85 roll for a {{plink|Third Age dye}}
** If failed, a 1/60 roll for an {{plink|Sack of effigies}}
*** If failed, a 1/30 roll for a {{plink|Backstab cape}}
**** If failed, get a {{plinkp|Crystal triskelion fragment 1}}{{plinkp|Crystal triskelion fragment 2}}{{plinkp|Crystal triskelion fragment 3}} Triskelion fragment (the next one in order)
* A 1/90 roll for a {{plink|Blood dye}}
** If failed, get {{coins|200000}}
* A 1/5 roll for an {{plink|Ancient effigy}}
** If failed, get a {{plinkp|Crystal triskelion fragment 1}}{{plinkp|Crystal triskelion fragment 2}}{{plinkp|Crystal triskelion fragment 3}} Triskelion fragment (the next one in order)
* A roll out of 300 for:
** (1/300) A 1/3 roll for {{plink|Second-Age full helm}}, {{plink|Second-Age platebody}}, {{plink|Second-Age platelegs}}
** (1/300) A 1/3 roll for {{plink|Second-Age mage mask}}, {{plink|Second-Age robe top}}, {{plink|Second-Age robe bottom}}
** (1/300) A 1/3 roll for {{plink|Second-Age range coif}}, {{plink|Second-Age range top}}, {{plink|Second-Age range legs}}
** (1/300) {{plink|Second-Age sword}}
** (1/300) {{plink|Second-Age staff}}
** (1/300) {{plink|Second-Age bow}}
** (294/300) If the Second-Age rolls fail, a second 300 roll is made:
*** (195/300) {{plink|Re-roll token (master)}}
*** (105/300) {{coins|500000}}

===Simplified===
While the reward tables above describe the full behaviour, it is usually easier to have a simplified 'flattened' table, as the full behaviour can be represented as just a simple chance.

* From rare table simply multiplies out the above table to be a 'flat' table
* After rare roll uses base rate without bad luck mitigation
* Overall per casket uses the chances calculated in the #Weighted average chance section above
* Percentages are rounded to 4 significant figures to a minimum of 4 decimal places

{| class="wikitable sticky-header align-left-1" style="text-align:right;"
! rowspan="3" | Item(s)
! rowspan="2" colspan="2" | Chance from rare table
! colspan="4" | Chance after rare roll
! colspan="4" | Overall chance per casket
|-
! colspan="2" | Normal
! colspan="2" | T4 luck
! colspan="2" | Normal
! colspan="2" | T4 luck
|-
! Percent
! Fraction
! Percent
! Fraction
! Percent
! Fraction
! Percent
! Fraction
! Percent
! Fraction
|-
| <poem>Simple items (each)
{{plinkp|Flaming sword enchantment}}{{plinkp|Hobby unicorn (white)}}{{plinkp|Hobby unicorn (black)}}{{plinkp|Pyjama top}}{{plinkp|Pyjama bottoms}}{{plinkp|Pyjama slippers}}
{{plinkp|Heavy chest}}{{plinkp|Bag of clues}}{{plinkp|Ring of coins}}{{plinkp|Ring of trees}}{{plinkp|Gilded boater}}{{plinkp|Gilded cavalier}}
{{plinkp|Adamant dragon mask}}{{plinkp|Rune dragon mask}}{{plinkp|Dragonstone dragon mask}}{{plinkp|Onyx dragon mask}}{{plinkp|Hydrix dragon mask}}{{plinkp|Samurai kasa}}
{{plinkp|Tuxedo jacket}}{{plinkp|Tuxedo trousers}}{{plinkp|Tuxedo shoes}}{{plinkp|Tuxedo gloves}}{{plinkp|Tuxedo cravat}}
{{plinkp|Evening bolero}}{{plinkp|Evening dipped skirt}}{{plinkp|Evening shoes}}{{plinkp|Evening gloves}}{{plinkp|Evening masquerade mask}}
{{plinkp|Reaper ornament kit}}{{plinkp|Soul ornament kit}}{{plinkp|Heated tea flask}}{{plinkp|Pack yak mask}}
</poem>
| 2.3810%
| 1/42
| 0.1701%
| 1/588
| 0.1718%
| ≈1/582
| 1.0449%
| ≈1/95.71
| 1.0555%
| ≈1/94.77
|-
| Upgrade items (each)<br />{{plinkp|Golden thread}}{{plinkp|Elemental impetus}}
| 1.1905%
| 1/84
| 0.08503%
| 1/1176
| 0.08589%
| ≈1/1164
| 0.5224%
| ≈1/191.4
| 0.5277%
| ≈1/189.5
|-
| <poem>Glasses (each)
{{plinkp|Round glasses (black)}}{{plinkp|Round glasses (green)}}{{plinkp|Round glasses (blue)}}
{{plinkp|Stylish glasses (black)}}{{plinkp|Stylish glasses (green)}}{{plinkp|Stylish glasses (blue)}}
{{plinkp|Half-moon spectacles (black)}}{{plinkp|Half-moon spectacles (green)}}{{plinkp|Half-moon spectacles (blue)}}
</poem>
| 0.7937%
| 1/126
| 0.05669%
| 1/1764
| 0.05726%
| ≈1/1746
| 0.3483%
| ≈1/287.1
| 0.3518%
| ≈1/284.3
|-
| {{plink|Elemental battlestaff}}
| 2.3677%
| ≈1/42.23
| 0.1691%
| ≈1/591.3
| 0.1708%
| ≈1/585.4
| 1.0390%
| ≈1/96.2
| 1.0496%
| ≈1/95.3
|-
| {{plink|Orlando Smith's hat}}
| 0.01323%
| 1/7560
| 0.0009448%
| 1/105,840
| 0.0009544%
| ≈1/104,781
| 0.005805%
| ≈1/17,227
| 0.005864%
| ≈1/17,054
|-
| {{plink|Shadow dye}}
| 0.08503%
| 1/1176
| 0.006074%
| 1/16,464
| 0.006135%
| ≈1/16,299
| 0.0373%
| ≈1/2680
| 0.0377%
| ≈1/2652
|-
| {{plink|Ice dye}}
| 0.1208%
| ≈1/827.5
| 0.008631%
| ≈1/11,586
| 0.008718%
| ≈1/11,470
| 0.0530%
| ≈1/1886
| 0.0536%
| ≈1/1867
|-
| {{plink|Barrows dye}}
| 0.1554%
| ≈1/643.7
| 0.01110%
| ≈1/9011
| 0.01121%
| ≈1/8921
| 0.0682%
| ≈1/1467
| 0.0689%
| ≈1/1452
|-
| {{plink|Third Age dye}}
| 0.02801%
| 1/3570
| 0.002001%
| 1/49,980
| 0.002021%
| ≈1/49480
| 0.0123%
| ≈1/8135
| 0.0124%
| ≈1/8053
|-
| {{plink|Sack of effigies}}
| 0.03922%
| 1/2550
| 0.002801%
| ≈1/35,700
| 0.002829%
| ≈1/35,343
| 0.0172%
| ≈1/5811
| 0.0174%
| ≈1/5752
|-
| {{plink|Backstab cape}}
| 0.07712
| ≈1/1297
| 0.005509%
| ≈1/18,153
| 0.005565%
| ≈1/17,971
| 0.0338%
| ≈1/2955
| 0.0342%
| ≈1/2925
|-
| {{plink|Blood dye}}
| 0.02646%
| 1/3780
| 0.001890%
| 1/52,920
| 0.001909%
| ≈1/52391
| 0.0116%
| ≈1/8614
| 0.0117%
| ≈1/8527
|-
| {{plink|Ancient effigy}}
| 0.4762%
| 1/210
| 0.03401%
| 1/2940
| 0.03436%
| ≈1/2911
| 0.2090%
| ≈1/479
| 0.2111%
| ≈1/473.7
|-
|Any Second-Age
{{plinkp|Second-Age full helm}}{{plinkp|Second-Age platebody}}{{plinkp|Second-Age platelegs}} {{plinkp|Second-Age sword}}

{{plinkp|Second-Age mage mask}}{{plinkp|Second-Age robe top}}{{plinkp|Second-Age robe bottom}}{{plinkp|Second-Age staff}}

{{plinkp|Second-Age range coif}}{{plinkp|Second-Age range top}}{{plinkp|Second-Age range legs}}{{plinkp|Second-Age bow}}
|0.0476%
|1/2100
|0.0034%
|1/29,400
|0.0034%
|≈1/29,100
|0.02090%
|≈1/4785
|0.02111%
|≈1/4737
|-
|Second-age (specific style)
{{plinkp|Second-Age full helm}}{{plinkp|Second-Age platebody}}{{plinkp|Second-Age platelegs}} {{plinkp|Second-Age sword}}

{{plinkp|Second-Age mage mask}}{{plinkp|Second-Age robe top}}{{plinkp|Second-Age robe bottom}}{{plinkp|Second-Age staff}}

{{plinkp|Second-Age range coif}}{{plinkp|Second-Age range top}}{{plinkp|Second-Age range legs}}{{plinkp|Second-Age bow}}
|0.0159%
|1/6,300
|0.0011%
|1/88,200
|0.0011%
|≈1/87,300
|0.006966%
|≈1/14,356
|0.007036%
|≈1/14,212
|-
| <poem>Second-Age armour (each)
{{plinkp|Second-Age full helm}}{{plinkp|Second-Age platebody}}{{plinkp|Second-Age platelegs}}
{{plinkp|Second-Age mage mask}}{{plinkp|Second-Age robe top}}{{plinkp|Second-Age robe bottom}}
{{plinkp|Second-Age range coif}}{{plinkp|Second-Age range top}}{{plinkp|Second-Age range legs}}
</poem>
| 0.002646%
| 1/37,800
| 0.0001890%
| 1/529,200
| 0.0001909%
| 1/523,908
| 0.001161%
| ≈1/86,137
| 0.001173%
| ≈1/85,271
|-
| <poem>Second-Age weapons (each)
{{plinkp|Second-Age sword}}{{plinkp|Second-Age staff}}{{plinkp|Second-Age bow}}
</poem>
| 0.007937%
| 1/12,600
| 0.0005669%
| 1/176,400
| 0.0005726%
| 1/174,636
| 0.003483%
| ≈1/28,712
| 0.003518%
| ≈1/28,423
|-
| {{plink|Re-roll token (master)}} (failed dyes)
| 2.0197%
| ≈1/49.5
| 0.1443%
| ≈1/693.2
| 0.1457%
| ≈1/686.2
| 0.8863%
| ≈1/112.8
| 0.8953%
| ≈1/111.7
|-
| {{plink|Re-roll token (master)}} (failed Second Age)
| 1.5167%
| ≈1/65.93
| 0.1083%
| ≈1/923.1
| 0.1094%
| ≈1/913.8
| 0.6656%
| ≈1/150.3
| 0.6723%
| ≈1/148.7
|-
| {{plink|Re-roll token (master)}} (overall)
| 3.5353%
| ≈1/28.3
| 0.2526%
| ≈1/395.9
| 0.2552%
| ≈1/391.9
| 1.5519%
| ≈1/64.4
| 1.5677%
| ≈1/63.8
|-
| {{Coins|200000}} (failed blood dye)
| 2.3545%
| ≈1/42.47
| 0.1682%
| ≈1/594.6
| 0.1699%
| ≈1/588.7
| 1.0332%
| ≈1/96.8
| 1.0437%
| ≈1/95.8
|-
| {{Coins|500000}} (failed Second Age)
| 0.8167%
| ≈1/122.4
| 0.05833%
| ≈1/1714
| 0.05892%
| ≈1/1697
| 0.3584%
| ≈1/279
| 0.3620%
| ≈1/276.2
|-
| {{plink|Coins}} (overall)
| 3.1712%
| ≈1/31.53
| 0.2265%
| ≈1/441.5
| 0.2288%
| ≈1/437.1
| 1.3916%
| ≈1/71.9
| 1.4058%
| ≈1/71.1
|-
| {{plinkp|Crystal triskelion fragment 1}}{{plinkp|Crystal triskelion fragment 2}}{{plinkp|Crystal triskelion fragment 3}} Triskelion fragment (failed capes)
| 2.2366%
| ≈1/44.71
| 0.1598%
| ≈1/625.9
| 0.1614%
| ≈1/619.7
| 0.9815%
| ≈1/101.9
| 0.9915%
| ≈1/100.9
|-
| {{plinkp|Crystal triskelion fragment 1}}{{plinkp|Crystal triskelion fragment 2}}{{plinkp|Crystal triskelion fragment 3}} Triskelion fragment (failed effigy)
| 1.9048%
| 1/52.5
| 0.1361%
| 1/735
| 0.1374%
| ≈1/727.7
| 0.8359%
| ≈1/119.6
| 0.8444%
| ≈1/118.4
|-
| {{plinkp|Crystal triskelion fragment 1}}{{plinkp|Crystal triskelion fragment 2}}{{plinkp|Crystal triskelion fragment 3}} Triskelion fragment (overall)
| 4.1414%
| ≈1/24.15
| 0.2958%
| ≈1/338.1
| 0.2988%
| ≈1/334.7
| 1.8174%
| ≈1/55
| 1.8358%
| ≈1/54.5
|}

===Missed rolls reference tables===
When you roll on a missed roll item, here are the reference tables for Master, Elite, and Hard treasure trail caskets.

{| class="wikitable"
|+ Master casket - Missed roll table
|-
! Main item !! Missed roll item
|-
| {{plinkp|Orlando Smith's hat}} Orlando Smith's hat || {{plinkp|Elemental battlestaff}} Elemental battlestaff 
|-
| {{plinkp|Second-Age full helm}} Any Second-Age piece || {{plinkp|Re-roll token (master)}} Re-roll token (master) > {{plinkp|Coins}} 500k coins
|-
| {{plinkp|Blood dye}} Blood dye || {{plinkp|Coins}} 200k coins
|-
| {{plinkp|Third Age dye}} Third Age dye || {{plinkp|Sack of effigies}} Sack of effigies > {{plinkp|Backstab cape}} Backstab cape >{{plinkp|Crystal triskelion fragment 1}} Crystal triskelion fragment
|-
| {{plinkp|Shadow dye}} Shadow dye || {{plinkp|Ice dye}} Ice dye > {{plinkp|Barrows dye}} Barrows dye > {{plinkp|Re-roll token (master)}} Re-roll token (master) 
|-
| {{plinkp|Starved ancient effigy}} Starved ancient effigy || {{plinkp|Crystal triskelion fragment 1}} Crystal triskelion fragment 
|}

{| class="wikitable"
|+ Elite casket - Missed roll table
|-
! Main item !! Missed roll item
|-
| {{plinkp|Third age druidic wreath}} Any Third age druidic || {{plinkp|Guthix bow}} Any God bow
|-
| {{plinkp|Blood dye}} Blood dye || {{plinkp|Dragon cane}} Dragon cane > {{plinkp|Coins}} 100k coins
|-
| {{plinkp|Third Age dye}} Third Age dye || {{plinkp|Sack of effigies}} Sack of effigies > {{plinkp|Backstab cape}} Backstab cape >{{plinkp|Crystal triskelion fragment 1}} Crystal triskelion fragment
|-
| {{plinkp|Shadow dye}} Shadow dye || {{plinkp|Ice dye}} Ice dye > {{plinkp|Barrows dye}} Barrows dye > {{plinkp|Re-roll token (elite)}} Re-roll token (elite)
|-
| {{plinkp|Starved ancient effigy}} Starved ancient effigy || {{plinkp|Coins}} 10k coins
|}

{| class="wikitable"
|+ Hard casket - Missed roll table
|-
! Main item !! Missed roll item
|-
| {{plinkp|Third age full helmet}} Any Third age armour || {{plinkp|Rune full helm (Gilded)}} Any Gilded armour > {{plinkp|Super energy (4)}} Any potion > {{plinkp|Starved ancient effigy}} Starved ancient effigy
|-
| {{plinkp|Sack of effigies}} Sack of effigies || {{plinkp|Explosive barrel}} Explosive barrel > {{plinkp|Coins}} 2,500 coins
|-
| {{plinkp|Backstab cape}} Backstab cape || {{plinkp|Coins}} 5k coins
|-
| {{plinkp|Shadow dye}} Shadow dye || {{plinkp|Barrows dye}} Barrows dye > {{plinkp|Coins}} 10k coins
|}

==References==
All data sourced from the following (now-expired Twitch VODs):
* Easy: {{CiteVideo
| url = 4473703
| site = Twitch
| title = 10,000 Easy Clue Casket Rewards with Mods James and Wolf
| accessdate = 21:52, June 25, 2015 (UTC)
| author = RuneScape Twitch channel
| date = 28 April 2015
| lost = yes
}}
* Medium: {{CiteVideo
| url = 4724777
| site = Twitch
| title = 10,000 Medium Clue Caskets: Mods Simon + James Battle It Out!
| accessdate = 21:52, June 25, 2015 (UTC)
| author = RuneScape Twitch channel
| date = 5 May 2015
| lost = yes
}}
* Hard: {{CiteVideo
| url = 4963387
| site = Twitch
| title = RuneScape 3 - 10,000 Hard Clue Casket Rewards with Mods Simon and James!
| accessdate = 21:52, June 25, 2015 (UTC)
| author = RuneScape Twitch channel
| date = 12 May 2015
| lost = yes
}}
* Elite: {{CiteVideo
| url = 5217722
| site = Twitch
| title = <nowiki>[RS3]</nowiki> 10,000 Elite Clue Casket Rewards with Mods Simon and James!
| accessdate = 21:52, June 25, 2015 (UTC)
| author = RuneScape Twitch channel
| date = 19 May 2015
| lost = yes
}}

Highlight videos of the above streams are available on YouTube, however they don't contain all the content of the streams:
* Easy and medium: {{CiteVideo
| url = jTpq6epDVs8
| title = 10,000 Easy + Medium Clue Loots - RuneScape Stream Highlight
| accessdate = 23:10, May 6, 2016 (UTC)
| author = RuneScape YouTube channel
| date = 6 May 2015
| archiveurl = https://archive.ph/LYjaM
| archivedate = 29 May 2021
}}
* Hard: {{CiteVideo
| url = 2TGYUP4AUEA
| title = 10,000 Hard Clue Loots - RuneScape Stream Highlight
| accessdate = 23:10, May 6, 2016 (UTC)
| author = RuneScape YouTube channel
| date = 13 May 2015
| archiveurl = https://archive.ph/1UXpx
| archivedate = 29 May 2021
}}
* Elite: {{CiteVideo
| url = yTDS8R_ei7k
| title = 10,000 Elite Clue Loots - RuneScape Stream Highlight
| accessdate = 23:10, May 6, 2016 (UTC)
| author = RuneScape YouTube channel
| date = 20 May 2015
| archiveurl = https://archive.ph/eJCCd
| archivedate = 29 May 2021
}}

===Master clues===
Master clues rates were released later, via the RuneScape website. The functionality of bad luck mitigation has been confirmed by Mod Daze to be incorrect and needs to be updated on the website. The functionality of bad luck mitigation listed under #Weighted average chance is correct.
* {{PlainCiteGeneral
| url = https://www.runescape.com/master-clue-rates
| title = Master Clue Rates
| accessdate = 18:50, 5 July 2019 (UTC)
| author = Jagex
| date = 4 July 2019
| archiveurl = https://reldo.runescape.wiki/i/98676
| archivedate = 18:50, 5 July 2019 (UTC)
}}

==Update history==
{{UH|
* {{UL|type=ninja|update=This Week In RuneScape: Ninja Strike 26 - Souped Up Statues|date=13 September 2021}}
** Changed the Grand Exchange buy limit for full Treasure Trail item sets from from 2 to 50.
*** The buy limit remains a group restriction.

* {{UL|type=patch|update=Patch Notes (26 February 2018)|date=26 February 2018}}.
** Several existing Treasure Trail rewards such as hats, masks and shirts have been made available in F2P.
** Tweaks have been made to existing Treasure Trail drop tables, such as removing low-value seeds elite and improving coin values when failing to roll on certain rare rewards.
}}

==References==
{{reflist}}

{{Clue}}
{{Treasure trails rewards}}
{{Treasure trails rewards/Other}}
{{DEFAULTSORT:*}}
