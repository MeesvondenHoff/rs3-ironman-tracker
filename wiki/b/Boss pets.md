# Boss pets

Bron: https://runescape.wiki/w/Boss_pets (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292751 · 2026-11-24

{{Otheruses|def=no|the Boss Pets achievements|Boss Pets achievements}}
{{HasCalculator|Calculator:Combat/Drop Rate}}

Boss pets are pets that resemble miniature boss monsters. There are two broad types of boss pets – those unlocked by specific item drop by the boss in question, and those unlocked by other means.

Unlocking all boss pets is one of the requirements for the golden version of the title {{TitleAnchor|t=Final Boss|c=#FAB402|loc=p}}.

==Mechanics==
The mechanics for the drop chance of the unlock item for boss pets are as follows:{{CiteForum|author = Mod Ryan|url = http://services.runescape.com/m=forum/a=13/sl=0/forums.ws?373,374,807,65550979,goto,1|archivedate=9 February 2015|archiveurl=https://archive.ph/ZkWyc|title = Boss pets - Drop rates!|forum = Ninja Team|postdate = 9 January 2015|name =ryan forum}}

* Each boss has a base drop chance of the item, represented as <math>\frac{1}{x}</math>. For example, General Graardor's decaying tooth has a base drop chance of <math>\frac{1}{2{,}500}</math>.
** Bosses with a hard mode or challenge mode have a drop chance that is typically 2 to 5 times higher when killed in that mode. For example, the decaying tooth is <math>\frac{1}{1{,}000}</math> in hard mode.
* Each boss has an associated threshold, which is a number <math>y</math>. For example, General Graardor's threshold is 500. This number relates to the total kills of the boss recorded in the player's Beasts tab in the Adventures interface.
** The thresholds are usually <math>\frac{1}{5}</math> of the drop chance's denominator. For bosses with multiple pets, this is multiplied by the number of pets. For example, the Dagannoth Kings have a base drop chance of <math>\frac{1}{1{,}500}</math>. One-fifth of 1,500 is 300, but there are 3 Dagannoth King pets, so the threshold is <math>3 \times 300</math>, or 900. This multiplication does not apply to Vindicta & Gorvek or the Twin Furies.
** This threshold is shared among multi-encounter bosses, since individual kills at these bosses are not tracked separately. For example, Legiones have a <math>\frac{1}{750}</math> drop chance each, with a threshold of 900. Killing Legio Primus 900 times increases the drop chance to <math>\frac{2}{750}</math> for all Legiones.
* Every time the player reaches a kill count that is a whole multiple of the threshold, the numerator of the drop chance increases by 1.
** This is rounded down, so having 1,999 recorded General Graardor kills is treated the same as 1,000 recorded General Graardor kills.
** For bosses with a hard mode or challenge mode, the two kill counts are added together when checking the number of times the threshold has been met. These kills are weighted equally; i.e. 1 hard mode kill has the same effect on increasing the drop chance as 1 normal mode kill does.
** The numerator is capped at 10, so the drop chance will no longer increase once the threshold has been passed 9 times.
* For example, a player with 964 General Graardor kills and 603 hard mode General Graardor kills has 1,567 total kills, so their decaying tooth drop chance numerator is increased by 3, giving a drop chance of <math>\frac{4}{2{,}500} = \frac{1}{625}</math> in normal mode and <math>\frac{4}{1{,}000} = \frac{1}{250}</math> in hard mode.

The chance <math>f</math> of receiving a boss pet on any particular kill is:

:<math>f = \frac{1 + \min\left(\left\lfloor \frac{K + K_H}{D \cdot P \div 5} \right\rfloor\right), 9)}{D}</math>

Where:
* <math>K</math> is your normal mode kill count
* <math>K_H</math> is your hard mode kill count
* <math>D</math> is the denominator of the base drop rate
* <math>P</math> is the number of pets available from the boss
** This formula means that every time the killcount value (<math>K + K_H</math>) is reached, the numerator of the chance of receiving a pet increments by 1: <math>f = \frac{1 + \min( \lfloor {thresholds\ hit} \rfloor, 9)}{D}</math>

In the common case where <math>K_H=0, P=1</math>, this simplifies to

:<math>f = \frac{1 + \min\left(\left\lfloor \frac{5K}{D} \right\rfloor\right), 9)}{D}.</math>

Most bosses have a threshold that is exactly one-fifth of the basic pet drop chance denominator.

By taking the variable drop rate into account, one can calculate the expected value of the number of pet drops after a given number of kills. Ignoring hard mode kills, and assuming that the boss's pet threshold is approximately one-fifth of the drop rate, the average number of kills required to get a pet drop is about half of the base drop rate denominator. For example, Rasial, the First Necromancer has a base pet chance of 1 in 1,500 with a threshold of 300, and the average number of kills required to get Miso's collar is about 697.

==Boss pets unlocked by item drops==
These boss pets are all unlocked by receiving a specific item drop from the respective boss, which is awarded in addition to the usual loot. A server-wide broadcast occurs when a player receives a boss pet unlock item.

When a player uses the item, the item is consumed and the boss pet is unlocked with the message: {{RSFont|As you touch the artefact, a familiar face approaches you. {{RSFont|Congratulations! You have unlocked the pet: <nowiki><pet unlocked></nowiki>.|color=#00BD00}}}}

Pets can be obtained while LootShare is active; however, they are not distributed via LootShare. Boss pets are always given to the player who would have obtained the drop if LootShare was not active. For majority of bosses, this is the player who dealt the most damage in the kill.

Each of these pets can be examined (by any player) to display the number of kills their owner has against the corresponding boss. They can also be used to override Summoning familiars from the boss pets section of the pets interface. If used this way, the overridden familiar will also show the relevant boss killcount upon being examined, beneath the normal familiar examine.

The first batch of these pets was added in the boss pets update on 5 January 2015. 

{| class="wikitable lighttable sortable sticky-header" data-tableid="Achievements list"
! colspan="2" | Boss pet
! Boss
! colspan="2" | Unlock item
! Base denominator<br />(hard/challenge mode){{NamedRef|"ryan forum"}}
! Threshold{{NamedRef|"ryan forum"}}
|- data-rowid="{{Achievement ID|TzRek-Jad (achievement)}}"
| {{plinkt|TzRek-Jad}}
| TzTok-Jad <br/>TokHaar-Jad <br/>TzekHaar-Jad
| {{plinkt|Tzhaar egg}}
| 
| 
|- data-rowid="{{Achievement ID|King Black Dragonling (achievement)}}"
| {{plinkt|King Black Dragonling}}
| King Black Dragon
| {{plinkt|King black dragon scale}}{{Refn|group=n|name=summoning|Level 99 Summoning is required to summon the pet, but it is not required to receive the drop.}}
| 1,000{{CiteNews|author=Runescape Team|url=https://secure.runescape.com/m=news/patch-notes-late-game-rebalance#bossdrop|title=Patch Notes: Late-Game Rebalance|newsdate=23 November 2026|name=lategamerebalance}}
| 100{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Kalphite Grublet (achievement)}}"
| {{plinkt|Kalphite Grublet}}
| Kalphite Queen
| {{plinkt|Kalphite egg}}{{Refn|group=n|Unlocks both forms of the Kalphite Queen.}}
| 1,000{{NamedRef|lategamerebalance}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Rex Hatchling (achievement)}}"
| {{plinkt|Rex hatchling}}
| Dagannoth Rex
| {{plinkt|Shrivelled dagannoth claw}}
| 1,500{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Prime Hatchling (achievement)}}"
| {{plinkt|Prime hatchling}}
| Dagannoth Prime
| {{plinkt|Dagannoth egg}}
| 1,500{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Supreme Hatchling (achievement)}}"
| {{plinkt|Supreme hatchling}}
| Dagannoth Supreme
| {{plinkt|Dagannoth scale}}
| 1,500{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Ellie (achievement)}}"
| {{plinkt|Ellie}}
| Chaos Elemental
| {{plinkt|Ribs of chaos}}
| 2,500{{NamedRef|"ryan forum"}}
| 500{{NamedRef|"ryan forum"}}
|- data-rowid="{{Achievement ID|Molly (achievement)}}"
| {{plinkt|Molly (pet)|pic=Molly (pet) icon|txt=Molly}}
| Giant mole
| {{plinkt|Rotten fang}}
| 1,000 (500 in hard mode){{NamedRef|lategamerebalance}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Chick'arra (achievement)}}"
| {{plinkt|Chick'arra}}
| Kree'arra
| {{plinkt|Giant feather}}
| 2,500 (1,000 in hard mode){{NamedRef|lategamerebalance}}
| 500{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Commander Miniana (achievement)}}"
| {{plinkt|Commander Miniana}}
| Commander Zilyana
| {{plinkt|Auburn lock}}
| 2,500 (1,000 in hard mode){{NamedRef|lategamerebalance}}
| 500{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|General Awwdor (achievement)}}"
| {{plinkt|General Awwdor}}
| General Graardor
| {{plinkt|Decaying tooth}}
| 2,500 (1,000 in hard mode){{NamedRef|lategamerebalance}}
| 500{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|K'ril Tinyroth (achievement)}}"
| {{plinkt|K'ril Tinyroth}}
| K'ril Tsutsaroth
| {{plinkt|Severed hoof}}
| 2,500 (1,000 in hard mode){{NamedRef|lategamerebalance}}
| 500{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Nexterminator (achievement)}}"
| {{plinkt|Nexterminator}}
| Nex
| {{plinkt|Blood-soaked feather}}
| 2,000{{NamedRef|"ryan forum"}}
| 400{{NamedRef|"ryan forum"}}
|- data-rowid="{{Achievement ID|Reeves (achievement)}}"
| {{plinkt|Reeves}}
| Nex, Angel of Death
| {{plinkt|Blood tentacle}}
| 2,500{{NamedRef|lategamerebalance}}
| 500{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Corporeal Puppy (achievement)}}"
| {{plinkt|Corporeal Puppy}}
| Corporeal Beast
| {{plinkt|Corporeal bone}}
| 2,000{{NamedRef|lategamerebalance}}
| 400{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Shrimpy (achievement)}}"
| {{plinkt|Shrimpy}}
| Har-Aken
| {{plinkt|Volcanic shard}}
| 200{{NamedRef|"ryan forum"}}
| 40{{NamedRef|"ryan forum"}}
|- data-rowid="{{Achievement ID|Queen Black Dragonling (achievement)}}"
| {{plinkt|Queen Black Dragonling}}
| Queen Black Dragon
| {{plinkt|Queen Black Dragon scale}}{{NamedRef|"summoning"|group="n"}}
| 1,000{{NamedRef|lategamerebalance}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Kalphite Grubling (achievement)}}"
| {{plinkt|Kalphite Grubling}}
| Kalphite King
| {{plinkt|Kalphite claw}}
| 1,000{{NamedRef|lategamerebalance}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Legio Primulus (achievement)}}"
| {{plinkt|Legio Primulus}}
| Legio Primus
| {{plinkt|Corrupted Ascension signet I}}
| 750{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Legio Secundulus (achievement)}}"
| {{plinkt|Legio Secundulus}}
| Legio Secundus
| {{plinkt|Corrupted Ascension signet II}}
| 750{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Legio Tertiolus (achievement)}}"
| {{plinkt|Legio Tertiolus}}
| Legio Tertius
| {{plinkt|Corrupted Ascension signet III}}
| 750{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Legio Quartulus (achievement)}}"
| {{plinkt|Legio Quartulus}}
| Legio Quartus
| {{plinkt|Corrupted Ascension signet IV}}
| 750{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Legio Quintulus (achievement)}}"
| {{plinkt|Legio Quintulus}}
| Legio Quintus
| {{plinkt|Corrupted Ascension signet V}}
| 750{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Legio Sextulus (achievement)}}"
| {{plinkt|Legio Sextulus}}
| Legio Sextus
| {{plinkt|Corrupted Ascension signet VI}}
| 750{{NamedRef|lategamerebalance}}
| 900{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Vitalis (achievement)}}"
| {{plinkt|Vitalis (pet)|pic=Vitalis (pet) icon|txt=Vitalis}}
| Vorago
| {{plinkt|Ancient summoning stone}}
| 1,000 (500 in hard mode){{NamedRef|lategamerebalance}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Bombi (achievement)}}"
| {{plinkt|Bombi}}
| Vorago
| {{plinkt|Ancient artefact}}
| 50 in hard mode{{NamedRef|lategamerebalance}}
| {{NA}}{{Refn|group=n|name=no threshold|This drop does not use the kill threshold system to improve drop chance.}}
|- data-rowid="{{Achievement ID|Barry (achievement)}}"
| {{plinkt|Barry}}
| Araxxor
| {{plinkt|Araxyte egg}}{{Refn|group=n|name=araxyte|This drop can only be obtained after all six Araxyte pet skins have been obtained. The first egg used unlocks Barry; the second, Mallory.}}
| 500{{NamedRef|"ryan forum"}}
| 200{{NamedRef|"ryan forum"}}
|- data-rowid="{{Achievement ID|Mallory (achievement)}}"
| {{plinkt|Mallory}}
| Araxxi
| {{plinkt|Araxyte egg}}{{NamedRef|group=n|araxyte}}
| 500{{NamedRef|"ryan forum"}}
| 200{{NamedRef|"ryan forum"}}
|- data-rowid="{{Achievement ID|Diddyzag (achievement)}}"
| {{plinkt|Diddyzag}}
| Beastmaster Durzag
| {{plinkt|Durzag's helmet}}
| 300{{CiteForum|author = Mod William|url = http://services.runescape.com/m=forum/forums.ws?15,16,255,65882972|archivedate=20 February 2017|archiveurl={{fullurl:Update:Patch Notes (20 February 2017)}}|title = Patch Notes (20 February 2017)|forum = Recent Game Updates|postdate = 20 February 2017|quote = Two new boss pets have been added to the game, Yakaminu (Yakamaru) and Diddyzag (Beastmaster Durzag). They are a requirement for the golden Final Boss title, and have a 1/300 drop rate, with a threshold of 60 kills. They can be won in an "off-loot" kill, and will still be awarded if a player is disconnected or leaves the group after winning the pet, before managing to claim it.|name = "common mazcab rates"|notes = Mod William: "Two new boss pets have been added to the game, Yakaminu (Yakamaru) and Diddyzag (Beastmaster Durzag). They are a requirement for the golden Final Boss title, and have a 1/300 drop rate, with a threshold of 60 kills. They can be won in an "off-loot" kill, and will still be awarded if a player is disconnected or leaves the group after winning the pet, before managing to claim it."}}
| 60{{NamedRef|"common mazcab rates"}}
|- data-rowid="{{Achievement ID|Yakaminu (achievement)}}"
| {{plinkt|Yakaminu}}
| Yakamaru
| {{plinkt|Yakamaru's helmet}}
| 300{{NamedRef|"common mazcab rates"}}
| 60{{NamedRef|"common mazcab rates"}}
|- data-rowid="{{Achievement ID|Greg (achievement)}}"
| {{plinkt|Greg}}
| Gregorovic
| {{plinkt|Faceless mask}}
| 2,000 (1,000 in challenge mode){{Refn|group=n|name=gwd2 rep|Drop chance is not affected by the drop increase reward from reputation.}}{{CiteTwitter|author = Mod Ramen|url = https://twitter.com/JagexRamen/status/715109321491800069|quote = Drop rates are 1/2000 normal mode, 1/1000 challenge mode and 400 threshhold|date = 30 March 2016|archiveurl = https://reldo.runescape.wiki/i/108424|archivedate = 17 January 2019|notes = In response to the question: "Threshes were said to be the same as nex. I haven't seen this confirmed though, maybe kyle can?"|name = gwd2 rate}}
| 400{{NamedRef|"gwd2 rate"}}
|- data-rowid="{{Achievement ID|Lilwyr (achievement)}}"
| {{plinkt|Lilwyr}}
| Helwyr
| {{plinkt|Twisted antler}}
| 2,000 (1,000 in challenge mode){{NamedRef|group=n|gwd2 rep}}{{NamedRef|gwd2 rate}}
| 400{{NamedRef|"gwd2 rate"}}
|- data-rowid="{{Achievement ID|Ava (achievement)}}"
| {{plinkt|Ava (pet)|txt=Ava|pic=Ava (pet) icon}}
| The Twin Furies
| {{plinkt|Avaryss' braid}}
| 2,000 (1,000 in challenge mode){{NamedRef|group=n|gwd2 rep}}{{Refn|group=n|name=gwd2 paired|One roll for each pet per kill of the boss.}}{{NamedRef|"gwd2 rate"}}{{CiteTwitter|author = Mod Ramen|url = https://twitter.com/JagexRamen/status/715117487331913728|quote = i've allowed it to roll once for each of pets which is why they seem so common|date = 30 March 2016|archiveurl = https://reldo.runescape.wiki/i/97573|archivedate = 17 January 2019|notes = In response to the question: "I assume it's just 1/2k > Pick one of the two for Twin Furies? Or is there conditions for a specific one?"|name =gwd2 paired rate}}
| 400{{NamedRef|"gwd2 rate"}}
|- data-rowid="{{Achievement ID|Nylessa (achievement)}}"
| {{plinkt|Nylessa}}
| The Twin Furies
| {{plinkt|Nymora's braid}}
| 2,000 (1,000 in challenge mode){{NamedRef|group=n|gwd2 rep}}{{NamedRef|group=n|gwd2 paired}}{{NamedRef|gwd2 rate}}{{NamedRef|gwd2 paired rate}}
| 400{{NamedRef|"gwd2 rate"}}
|- data-rowid="{{Achievement ID|Vindiddy (achievement)}}"
| {{plinkt|Vindiddy}}
| Vindicta
| {{plinkt|Imbued blade slice}}
| 2,000 (1,000 in challenge mode){{NamedRef|group=n|gwd2 rep}}{{NamedRef|group=n|gwd2 paired}}{{NamedRef|gwd2 rate}}{{NamedRef|gwd2 paired rate}}
| 400{{NamedRef|"gwd2 rate"}}
|- data-rowid="{{Achievement ID|Rawrvek (achievement)}}"
| {{plinkt|Rawrvek}}
| Vindicta
| {{plinkt|Glimmering scale}}{{NamedRef|"summoning"|group="n"}}
| 2,000 (1,000 in challenge mode){{NamedRef|group=n|gwd2 rep}}{{NamedRef|group=n|gwd2 paired}}{{NamedRef|gwd2 rate}}{{NamedRef|gwd2 paired rate}}
| 400{{NamedRef|"gwd2 rate"}}
|- data-rowid="{{Achievement ID|Tess (achievement)}}"
| {{plinkt|Tess}}
| Telos, the Warden
| {{plinkt|Telos' tendril}}
| 1,400 (700){{Refn|group=n|name=Tess|1,400 in encounters of 99% or lower enrage, 700 in encounters of 100%+ enrage.}}{{CiteTwitter|author = Mod Ramen|quote = 1400|url = https://twitter.com/JagexRamen/status/749944306589458432|date = 4 July 2016|archiveurl = https://reldo.runescape.wiki/i/99389|archivedate = 17 January 2019|notes = In response to the question: "Is the Telos pet 1/1400 below 100% enr, or 1/1050?"}}
| 300
|- data-rowid="{{Achievement ID|Minister}}"
| {{plinkt|The Minister}}
| The Magister
| {{plinkt|Soul fragment (The Magister)|txt=Soul fragment}}
| 500{{NamedRef|lategamerebalance}}
| 100{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Solly (achievement)}}"
| {{plinkt|Solly}}
| Solak, Guardian of the Grove
| {{plinkt|Imbued bark shard}}
| 1,000{{NamedRef|lategamerebalance}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Kuroryu (achievement)}}"
| {{plinkt|Kuroryu}}
| Seiryu the Azure Serpent
| {{plinkt|Chipped black stone crystal}}
| 300 (solo), 1,000 (duo), 1,500 (trio){{CiteTwitter|author = Mod Orion|url = https://twitter.com/JagexOrion/status/1050061039402913793|quote = Futon has 245 kills: You have a 4x higher chance to receive the pet on solo mode. You have not yet reached the threshold on group mode. That's a 4/300 (1/75) drop chance in solo. You remain on a 1/1500 in group. … I was actually wrong. It's a 5/300 (1/60) chance on solo. Regular roll + threshold + threshold + threshold + threshold.|date = 10 October 2018|archiveurl = https://reldo.runescape.wiki/i/96400|archivedate = 17 January 2019|notes = An example of the combined killcount threshold given in response to a player.|name = "ed drop rates"}}{{CiteTwitter|author = Mod Orion|url = https://twitter.com/JagexOrion/status/1050062597809197056|quote = Correct. We're VERY happy that our systems allow us to re-use the previous elite dungeon code for new ones.|date = 10 October 2018|archiveurl = https://reldo.runescape.wiki/i/103315|archivedate = 17 January 2019|notes = In response to the question: "Oh one more thing - does this same system work for ed1 (and is it likely that it will be like this for ed3?)"|name = "ed shared rates"}}{{CiteTwitter|author = Mod Orion|url = https://twitter.com/JagexOrion/status/1129401161663094786|quote = Elite dungeon duo pet rates and thresholds btw|date=17 May 2019|archiveurl=https://reldo.runescape.wiki/i/97602|archivedate=17 May 2019}}
| 60 (solo), 200 (duo), 300 (trio){{Refn|group=n|name=combined kc|Solo and group killcounts are combined to determine the threshold that has been reached.}}{{Refn|group=n|Originally had a threshold of 250 for solo and 1000 for a group.}}{{CiteForum|author = Mod Shauny|url = http://services.runescape.com/m=forum/forums.ws?15,16,915,66027207|archivedate=1 October 2018|archiveurl=https://reldo.runescape.wiki/i/5770519|title = Patch Notes (16 July 2018)|forum = Recent Game Updates|postdate = 16 July 2018|name = "16 July 2018 patch notes"|notes = Mod Shauny: "Nex:AoD, Solak and Seiryu's boss pet threshold modifiers are now at one fifth of their base random chance."}}{{CiteTwitter|author = Mod Orion|url = https://twitter.com/JagexOrion/status/1050046061665050630|quote = I've just looked at the code again. A month or two ago, I altered the thresholds to be more consistent. The thresholds are combined and have been for a while.|date = 10 October 2018|archiveurl = https://reldo.runescape.wiki/i/98117|archivedate = 17 January 2019|name = "combined ed thresholds"}}{{CiteTwitter|author = Mod Orion|url = https://twitter.com/JagexOrion/status/1010683407523774465?s=09|quote = I believe it's 250 solo and 1k group|date=24 June 2018|archiveurl = http://archive.is/5kzlQ|archivedate = 17 January 2019|notes = In response to the question: "whats the threshold of the new pet I can't find if it was stated anywhere"}}
|- data-rowid="{{Achievement ID|Bisdi (achievement)}}"
| {{plinkt|Bisdi}}
| Black stone dragon
| {{plinkt|Inert black stone crystal}}
| 300 (solo), 1,000 (duo), 1,500 (trio){{NamedRef|"ed drop rates"}}{{NamedRef|"ed shared rates"}}
| 60 (solo), 200 (duo), 300 (trio){{NamedRef|"combined kc"|group="n"}}{{NamedRef|"16 July 2018 patch notes"}}{{NamedRef|combined ed thresholds}}
|- data-rowid="{{Achievement ID|Ambi (achievement)}}"
| {{plinkt|Ambi}}
| The Ambassador
| {{plinkt|Umbral urn}}
| 300 (solo), 1,000 (duo), 1,500 (trio){{NamedRef|ed drop rates}}{{NamedRef|ed shared rates}}
| 60 (solo), 200 (duo), 300 (trio){{NamedRef|group=n|combined kc}}{{NamedRef|16 July 2018 patch notes}}{{NamedRef|combined ed thresholds}}
|- data-rowid="{{Achievement ID|Raklette (achievement)}}"
| {{plinkt|Raklette}}
| Raksha, the Shadow Colossus
| {{plinkt|Broken shackle}}
| 1,000{{CiteTwitter|author = Mod Ryan|url = https://twitter.com/JagexRyan/status/1342385893810827270|quote = Merry Christmas everyone! Raksha pet drop is 1/1000 with a threshold of 200.|date = 25 December 2020|archiveurl = https://reldo.runescape.wiki/i/102512|archivedate = 25 December 2020|name = "raksha pet"}}
| 200{{NamedRef|raksha pet}}
|- data-rowid="{{Achievement ID|Bagra (achievement)}}"
| {{plinkt|Bagra}}
| Orikalka
| {{plinkt|Pristine Bagrada rex egg}}
| 1,200{{NamedRef|lategamerebalance}}
| 960{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Pavo (achievement)}}"
| {{plinkt|Pavo}}
| Pthentraken
| {{plinkt|Pristine Pavosaurus rex egg}}
| 1,200{{NamedRef|lategamerebalance}}
| 960{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Corbi (achievement)}}"
| {{plinkt|Corbi}}
| Rathis
| {{plinkt|Pristine Corbicula rex egg}}
| 1,200{{NamedRef|lategamerebalance}}
| 960{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Kerry (achievement)}}"
| {{plinkt|Kerry}}
| Kerapac, the bound
| {{plinkt|Kerapac's mask piece}}
| 3,000 (1,500 in hard mode){{Refn|group=n|Chance per loot pile; Kerapac gives 3 drops per kill.}}{{CiteNews|author=Jagex|url=https://secure.runescape.com/m=news/elder-god-wars-dungeon-drop-rates|title=Elder God Wars Dungeon: Drop Rates|newsdate=20 December 2021|name=gwd3 drop rates}}
| 500{{NamedRef|"gwd3 drop rates"}}
|- data-rowid="{{Achievement ID|Gladys (achievement)}}"
| {{plinkt|Gladys}}
| Arch-Glacor
| {{plinkt|Glacor core}}
| 3,000-18,000{{Refn|group=n|Chance per loot pile; Arch-Glacor gives 3 drops per kill in normal mode. Denominator depends on the number of mechanics enabled in the Arch-Glacor fight: 18,000 for 0 mechanics; 15,000 for 1 mechanic; 12,000 for 2 mechanics; 9,000 for 3 mechanics; 6,000 for 4 mechanics; 3,000 for 5 mechanics.}} (1,000 in hard mode){{NamedRef|"gwd3 drop rates"}}
| 500{{NamedRef|"gwd3 drop rates"}}
|- data-rowid="{{Achievement ID|Little Sus (achievement)}}"
| {{plinkt|Little Sus}}
| Croesus
| {{plinkt|Croesus's enriched root}}
| 1,000{{Refn|group=n|Rolled once per kill regardless of contribution score.}}{{NamedRef|"gwd3 drop rates"}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Little Zuk (achievement)}}"
| {{plinkt|Little Zuk}}
| TzKal-Zuk
| {{plinkt|TzKal-Zuk's armour piece}}
| 500 (300 in hard mode){{NamedRef|"gwd3 drop rates"}}
| 100{{NamedRef|"gwd3 drop rates"}}
|- data-rowid="{{Achievement ID|Zammo the Rak (achievement)}}"
| {{plinkt|Zammo the Rak|pic=Zammo the rak}}
| Zamorak, Lord of Chaos
| {{plinkt|Jewels of Zamorak}}
| 500 (300 in solo mode){{CiteNews|author=Jagex|url=https://secure.runescape.com/m=news/zamorak-drop-rates|title=Zamorak Drop Rates|newsdate=2 September 2022|name=zamorak drop rates}}
| 100{{NamedRef|"zamorak drop rates"}}
|- data-rowid="{{Achievement ID|Herman (achievement)}}"
| {{plinkt|Herman}}
| Hermod, the Spirit of War
| {{plinkt|Hermod's armour spike}}
| 2,000{{CiteNews |author=Jagex |url=https://secure.runescape.com/m=news/necromancy-combat-changes--beta-update |title=Necromancy Combat Changes & Beta Update |newsdate=20 October 2023 |name=necrorates}}
| 400{{NamedRef|necrorates}}
|- data-rowid="{{Achievement ID|Miso (achievement)}}"
| {{plinkt|Miso}}
| Rasial, the First Necromancer
| {{plinkt|Miso's collar}}
| 1,500{{NamedRef|necrorates}}
| 300{{NamedRef|necrorates}}
|- data-rowid="{{Achievement ID|Vorki (achievement)}}"
| {{plinkt|Vorki}}
| Zemouregal & Vorkath
| {{plinkt|Vorkath's claw}}
| 2,000 (1,000 in hard mode)
| 400
|- data-rowid="{{Achievement ID|Baby Osseous (achievement)}}"
| {{plinkt|Baby Osseous}}
| Osseous
| {{plinkt|Calcified heart}}
| 1,200{{NamedRef|lategamerebalance}}
| 960{{NamedRef|lategamerebalance}}
|- data-rowid="Clawdie"
| {{plinkt|Clawdie}}{{Refn|group=n|This boss pet is not required for Insane Final Boss. It cannot be obtained if Sunlight Sands is not active.}}
| Clawdia
| {{plinkt|Clawdia's shell clippings}}
| 50{{CiteTwitter|author=Mod Luma|url=https://x.com/JagexLuma/status/1943339073013174531|quote=1/50 with a threshold of 10|date=10 July 2025|archiveurl=https://archive.ph/GdvK2|archivedate=10 July 2025|notes=In response to: "permission to ask about the drop rate of Clawdia's pet? (Clawdia's shell clippings)".}}
| 10
|- data-rowid="{{Achievement ID|Neffie (achievement)}}"
| {{plinkt|Neffie}}
| Nakatra, Devourer Eternal
| {{plinkt|Nefthys' tooth}}
| 400 (240 in hard mode){{CiteNews|url=https://secure.runescape.com/m=news/drop-rates-revealed-sanctum-of-rebirth-osseous-and-daemonheim-archaeology|author=The RuneScape Team|title=Drop Rates Revealed: Sanctum of Rebirth, Osseous, and Daemonheim Archaeology!|date=23 August 2024}}
| 80
|- data-rowid="{{Achievement ID|Edie (achievement)}}"
| {{plinkt|Edie}}
| The Gate of Elidinis
| {{plinkt|Fragment of the Gate}}
| 1,000{{NamedRef|lategamerebalance}}
| 200{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Amaskitty (achievement)}}"
| {{plinkt|Amaskitty}}
| Amascut, the Devourer
| {{plinkt|Amascut's promise}}
| 500 (300 in enrage mode){{CiteNews|url=https://secure.runescape.com/m=news/drop-rates-revealed-amascut-goddess-of-destruction|author=The Runescape Team|title=Drop Rates Revealed: Amascut, Goddess of Destruction|date=12 September 2025}}
| 100
|- data-rowid="Snowdrop"
| {{plinkt|Snowdrop}}{{Refn|group=n|This boss pet is not required for Insane Final Boss. It cannot be obtained if Christmas Village is not active.}}
| Snowverload
| {{plinkt|Snowverload's nose}}
| 25
| 5
|- data-rowid="{{Achievement ID|Flesh-hatchling Mhekarnahz (achievement)}}"
| {{plinkt|Flesh-hatchling Mhekarnahz}}
| Flesh-hatcher Mhekarnahz
| {{plinkt|Mhekarnahz's eye}}
| 800{{CiteNews|author=Jagex|url=https://secure.runescape.com/m=news/graphical-rendering-boss-rates--more|title=Graphical Rendering, Boss Rates & More!|newsdate=26 May 2026|name=Havenhythe drop rates}}
| 200{{NamedRef|"Havenhythe drop rates"}}
|- data-rowid="{{Achievement ID|Ivarsson (achievement)}}"
| {{plinkt|Ivarsson}}
| Ivar, King of Bones
| {{plinkt|Ivar's loincloth}}
| 500{{NamedRef|lategamerebalance}}
| 100{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Needlemouse (achievement)}}"
| {{plinkt|Needlemouse}}
| Silverquill, the Dreadhog
| {{plinkt|Silverquill's blood-filled cyst}}
| 500{{NamedRef|lategamerebalance}}
| 100{{NamedRef|lategamerebalance}}
|- data-rowid="{{Achievement ID|Karmini Ghrazi}}"
| {{plinkt|Lady Karmini}}
| The Ghrazi Blood Knights
| {{plinkt|Ghrazi Fauld}}
| 500 (300 in hard mode)
| 100
|}  

<dt>Notes</dt>
{{Reflist|group="n"}}

==Boss pets unlocked through other methods==
The following pets can also be found in the Boss Pets achievements.

Mega Ducklings and the Barrows brothers bobbleheads are also required for the achievement Insane Final Boss.
{| class="wikitable lighttable sortable" data-tableid="Achievements list"
! colspan="2" | Boss pet
! Boss
! Unlock method and notes
|- data-rowid="{{Achievement ID|Ahrim Bobblehead}}"
| {{plinkt|Ahrim the Bobbled|pic=Ahrim bobblehead}}
| Ahrim the Blighted
| Craft using 250 malevolent energy and Barrows - Ahrim's set.
|- data-rowid="{{Achievement ID|Dharok Bobblehead}}"
| {{plinkt|Dharok the Bobbled|pic=Dharok bobblehead}}
| Dharok the Wretched
| Craft using 250 malevolent energy and Barrows - Dharok's set.
|- data-rowid="{{Achievement ID|Guthan Bobblehead}}"
| {{plinkt|Guthan the Bobbled|pic=Guthan bobblehead}}
| Guthan the Infested
| Craft using 250 malevolent energy and Barrows - Guthan's set.
|- data-rowid="{{Achievement ID|Karil Bobblehead}}"
| {{plinkt|Karil the Bobbled|pic=Karil bobblehead}}
| Karil the Tainted
| Craft using 250 malevolent energy and Barrows - Karil's set.
|- data-rowid="{{Achievement ID|Torag Bobblehead}}"
| {{plinkt|Torag the Bobbled|pic=Torag bobblehead}}
| Torag the Corrupted
| Craft using 250 malevolent energy and Barrows - Torag's set.
|- data-rowid="{{Achievement ID|Verac Bobblehead}}"
| {{plinkt|Verac the Bobbled|pic=Verac bobblehead}}
| Verac the Defiled
| Craft using 250 malevolent energy and Barrows - Verac's set.
|- data-rowid="Dave"
| {{plinkt|Dave}}
| Araxxi
| Obtained as a drop when Araxxor appears in melee form. This pet unlocks directly from the loot interface, with no item to claim.
|- data-rowid="Steve"
| {{plinkt|Steve}}
| Araxxi
| Obtained as a drop when Araxxor appears in ranged form. This pet unlocks directly from the loot interface, with no item to claim.
|- data-rowid="Pete"
| {{plinkt|Pete}}
| Araxxi
| Obtained as a drop when Araxxor appears in magic form. This pet unlocks directly from the loot interface, with no item to claim.
|- data-rowid="Gavin"
| {{plinkt|Gavin}}
| Araxxi
| Kill Araxxi after reducing Araxxor's life points to 0 with the reflective damage dealt from attacking a mirrorback spider. Requires having one of Dave, Steve or Pete unlocked.
|- data-rowid="Lana"
| {{plinkt|Lana}}
| Araxxi
| Kill Araxxi after Araxxor has been healed for 160,000 life points by the spiders that hang down from the ceiling of the hive. Requires having one of Dave, Steve or Pete unlocked.
|- data-rowid="Bill"
| {{plinkt|Bill (pet)|txt=Bill}}
| Araxxi
| Kill Araxxi after she has absorbed 100% of the highly acidic spiders that can spawn in phase 3. Requires having one of Dave, Steve or Pete unlocked.
|- data-rowid="{{Achievement ID|Mega Ducklings (achievement)}}"
| {{plinkt|Mega ducklings}}
| Mega Duck
| Bring Mega Duck to the coast of South Feldip Hills. The chance to unlock this pet is 1/20.{{CiteVideo|url = S56itBXcdRA|title = RS Ninja Team - Boss Pets, Wildywyrm and Combat Improvements!|author = RuneScape|date = 9 December 2014|archiveurl=https://archive.org/details/rs-ninja-team-boss-pets-wildywyrm-and-combat-improvements|archivedate=3 June 2021}}
|- data-rowid="{{Achievement ID|Lil' Tuzzy (achievement)}}"
| {{plinkt|Lil' Tuzzy}}{{Refn|group=n|Not required for Insane Final Boss.|name=NoIFB}}
| Beastmaster Durzag
| This pet unlocks directly from the loot interface, with no item to claim. The chance to receive this pet is 1/800 with a threshold of 160.{{CiteReddit|url=https://www.reddit.com/r/runescape/comments/1shkqqz/can_have_confirmation_about_whether_lil_tuzzy_has/ofdizfi/|author=Mod Azanna|title=Can have confirmation about whether Lil Tuzzy has a threshold, and if so, what the threshold is?|date=10 April 2026|quote=Heyo, Just had a chat with the Dev's who worked on it and Tuzzy now has a drop of 1/800 with a threshold of 1/160. It retains the "roll only happens if neither Achto armour nor Mazcab ability codex was rolled successfully." restriction.|archiveurl=https://archive.ph/owteq|archivedate=10 April 2026}}
|- data-rowid="{{Achievement ID|Krar Jnr (achievement)}}"
| {{plinkt|Krar Jnr|pic=Krar jnr}}{{NamedRef|group=n|NoIFB}}
| Beastmaster Durzag
| Very rarely found in Nemi Forest.
|- data-rowid="{{Achievement ID|Raksha, the Shadow Colossus (unorthodox)}}"
| {{plinkt|Shadow manifestation (pet)|pic=Shadow manifestation (pet)|txt=Shadow manifestation}}{{NamedRef|group=n|NoIFB}}
| Raksha, the Shadow Colossus
| Unlocked by completing the achievement Raksha, the Shadow Colossus (unorthodox).
|- data-rowid="{{Achievement ID|Reclaiming their Anima}}"
| {{plinkt|Anima-golem (pet)|pic=Anima-golem (pet)|txt=Anima-golem}}{{NamedRef|group=n|NoIFB}}
| Telos, the Warden
| Unlocked by completing the achievement Reclaiming their Anima.
|}

<dt>Notes</dt>
{{Reflist|group="n"}}

==Boss pet totals==
The table below displays the total number of boss pets obtained by players up to the respective dates shown. This information was posted by Jagex staff members via social media and is not routinely reported.
{| class="wikitable sortable sticky-header align-left-1" style="text-align:right;"
! Pet
! 29 Jan 2015{{CiteTwitter|author = Mod Porky|url = https://twitter.com/JagexPorky/status/560788034204229634|date = 29 January 2015|quote = Who wants to know how many boss pets have been unlocked? <nowiki>http://i.imgur.com/iAdN1hG.png</nowiki>|notes = The referenced table contains the transcription of the attached image.|archiveurl=https://archive.is/LZHuL|archivedate=30 May 2020}}
! 18 Sep 2015{{CiteTwitter|author = RuneScape|url = https://twitter.com/RuneScape/status/646361886712311808|date = 22 September 2015|quote = Confirmed. The Kalphite Grublet is the rarest pet. Gratz if you have one! <nowiki>#RSDevQA http://twitch.tv/runescape</nowiki>|notes = The referenced table contains the transcription of the attached image.|archiveurl=https://reldo.runescape.wiki/i/97596|archivedate=30 May 2020}}
! 15 Mar 2016{{CiteTwitter|author = Mod Ramen|url = https://twitter.com/JagexRamen/status/709684364322447360|quote = Here is a little something for all of you curious about how many people own Vitalis, Bombi and Raid pets|date = 15 March 2016|archiveurl=https://reldo.runescape.wiki/i/107503|archivedate=30 May 2020}}
! 4 May 2016{{CiteReddit|url = https://www.reddit.com/r/runescape/comments/4hv81g/god_wars_dungeon_2_a_stats_megadump/|title = God Wars Dungeon 2 - A Stats Megadump!|date = 4 May 2016|author = Mod Shauny|archiveurl=https://reldo.runescape.wiki/i/104056|archivedate=30 May 2020}}
! 16 Aug 2016{{CiteReddit|url = https://www.reddit.com/r/runescape/comments/50dx07/tldw_226_qa_data_stream/|title = TL;DW 226 - Q&A + Data Stream!|author = ImRubic|date = 30 August 2016|archiveurl=https://reldo.runescape.wiki/i/108823|archivedate=30 May 2020}}
! 25 Apr 2017{{CiteTwitter|url = https://twitter.com/JagexShauny/status/856888177751183360/|title = Here's something you may enjoy IFB & FB numbers & Boss Drops, enjoy!|date = 25 April 2017|author = Mod Shauny |archiveurl=http://archive.is/s1Pet |archivedate=28 October 2019}}
|-
| Mallory
| 114
| 1294
| {{na}}
| {{na}} 
| 3752
| 5800
|-
| Barry
| 241
| 1881
| {{na}}
| {{na}} 
| 4749
| 7171
|-
| Ellie
| 230
| 2095
| {{na}}
| {{na}} 
| 4207
| 5440
|-
| Commander Miniana
| 405
| 2454
| {{na}}
| {{na}} 
| 5285
| 6759
|-
| Corporeal Puppy
| 225
| 2041
| {{na}}
| {{na}} 
| 5304
| 7292
|-
| Prime hatchling
| 296
| 2392
| {{na}}
| {{na}} 
| 4228
| 5465
|-
| Rex hatchling
| 374
| 2592
| {{na}}
| {{na}} 
| 4694
| 6132
|-
| Supreme hatchling
| 327
| 2382
| {{na}}
| {{na}} 
| 4168
| 5352
|-
| General Awwdor
| 1011
| 5637
| {{na}}
| {{na}} 
| 12700
| 15730
|-
| Molly
| 95
| 1173
| {{na}}
| {{na}} 
| 2485
| 3315
|-
| Shrimpy
| 199
| 1688
| {{na}}
| {{na}} 
| 3225
| 3520
|-
| Kalphite Grubling
| 246
| 1739
| {{na}}
| {{na}} 
| 3199
| 3639
|-
| Kalphite Grublet
| 64
| 836
| {{na}}
| {{na}} 
| 1719
| 2223
|-
| King Black Dragonling
| 250
| 3581
| {{na}}
| {{na}} 
| 7800
| 10346
|-
| Chick'arra
| 679
| 4160
| {{na}}
| {{na}} 
| 8890
| 12399
|-
| K'ril Tinyroth
| 652
| 4851
| {{na}}
| {{na}} 
| 11208
| 15237
|-
| Legio Primulus
| 187
| 1187
| {{na}}
| {{na}} 
| 2248
| 2790
|-
| Legio Secundulus
| 201
| 1192
| {{na}}
| {{na}} 
| 2246
| 2832
|-
| Legio Tertiolus
| 171
| 1175
| {{na}}
| {{na}} 
| 2186
| 2746
|-
| Legio Quartulus
| 191
| 1202
| {{na}}
| {{na}} 
| 2287
| 2820
|-
| Legio Quintulus
| 205
| 1178
| {{na}}
| {{na}} 
| 2185
| 2732
|-
| Legio Sextulus
| 177
| 1171
| {{na}}
| {{na}} 
| 2215
| 2776
|-
| Mega ducklings
| 6269
| 15574
| {{na}}
| {{na}} 
| 19909
| 23000
|-
| Nexterminator
| 214
| 1627
| {{na}}
| {{na}} 
| 3865
| 5588
|-
| Queen Black Dragonling
| 515
| 3877
| {{na}}
| {{na}} 
| 7983
| 10499
|-
| Vitalis
| 182{{Refn|group=n|The Vitalis count was given by Mod Ryan on High Level Forums; the post with this count no longer exists.}}
| {{na}} 
| 489
| {{na}} 
| 591
| 720
|-
| Bombi
| {{na}}
| {{na}} 
| 640
| {{na}} 
| 941
| 1304
|-
| Krar Jnr
| {{na}}
| {{na}} 
| 1127
| {{na}} 
| 1953
| {{na}}
|-
| Lil' Tuzzy
| {{na}}
| {{na}} 
| 871
| {{na}} 
| 1266
| {{na}}
|-
| Ava
| {{na}}
| {{na}}
| {{na}} 
| 1206
| 3066
| 5788
|-
| Nylessa
| {{na}}
| {{na}}
| {{na}} 
| 1239
| 2974
| 5746
|-
| Lilwyr
| {{na}}
| {{na}}
| {{na}} 
| 475
| 1363
| 3351
|-
| Greg
| {{na}}
| {{na}}
| {{na}} 
| 432
| 1078
| 2707
|-
| Vindiddy
| {{na}}
| {{na}}
| {{na}} 
| 1151
| 4025
| 10611
|-
| Rawrvek
| {{na}}
| {{na}}
| {{na}} 
| 1104
| 3673
| 9716
|-
| Tess
| {{na}}
| {{na}}
| {{na}}
| {{na}} 
| 483
| 1950
|-
| Reeves
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 362
|-
| Diddyzag
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 2039
|-
| Yakaminu
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 1308
|-
| Ahrim the Bobbled
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 1009
|-
| Dharok the Bobbled
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 1058
|-
| Guthan the Bobbled
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 776
|-
| Karil the Bobbled
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 1393
|-
| Torag the Bobbled
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 802
|-
| Verac the Bobbled
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 859
|-
| TzRek-Jad
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| {{na}}
| 4009
|}
{{Reflist|group=n}}

==Update history==
{{Update history|
* {{UL|type=patch|update=Patch Notes: Late-Game Rebalance|date=23 November 2026}}
** A multitude of boss pet unlocks had their drop rate increased and their pet thresholds decreased. 
*** Croesus's enriched root had its threshold decreased, though there was no change its drop rate.
*** The base Araxyte pet now drops at a flat rate of 1/500, and enrage no longer factors into the rate.
*** Multiple players may now roll the ancient artefact pet to unlock Bombi.
*** The ancient summoning stone from Vorago can be obtained by any player who receives an enhanced drop pile, dropping at a flat 1/1,000 rate in normal mode and 1/500 in hard mode.

* {{UL|type=update|update=Patch Notes: Mid-Game Rebalance|date=20 July 2026}}
** TzRek-Jad no longer buyable with Thaler or Zeal. It has been moved onto Jad's drop table and collection log.

* {{UL|type=ninja|update=This Week In RuneScape - Activity Pets and Ninja'versary#Patch Notes|date=1 February 2021}}
** Broadcasts will now display at what XP threshold or kill count a skill or boss pet was obtained.

* {{UL|type=patch|update=Patch Notes (3 February 2020)|date=3 February 2020}}
** Boss pets will now show the correct player’s killcount when examined.

* {{UL|type=patch|update=Patch Notes (29 January 2018)|date=29 January 2018}}
** Pet examines now display the full kill count when a boss is prestiged.

* {{UL|type=patch|update=Patch Notes (9 May 2016)|date=9 May 2016}}
** Boss pet objects are no longer destroyed on death. Instead, they can be reclaimed from Death with a reclaim cost of 8000 coins each.

* {{UL|type=patch|update=Patch Notes (4 April 2016)|date=4 April 2016}}
** Boss pets from God Wars 2 now have a loot beam.

* {{UL|type=patch|update=Patch Notes (10 August 2015)|date=10 August 2015}}
** Players can once again interact with their boss pets via the familiar medallion.

* {{UL|type=ninja|update=Patch Notes (19 January 2015)|date=19 January 2015}}
** Boss pets will now show the tier 3 loot beam as the previously-used tier 1 loot beam was not always appearing.

* {{UL|type=update|update=Boss Pets: a Ninja Update|date=5 January 2015}}
** 26 new boss pets added to the game.
}}

==Trivia==
* The Queen Black Dragonling and Dagannoth hatchlings were originally not planned to be released with the other pets, due to the Queen Black Dragon being "too big" and the Dagannoth Kings having old models and animations. Due to player feedback, they were included with the other pets.
* The original concept was to allow players to obtain the pets by either getting the item as a drop, or by gambling reaper points for a random pet. The latter idea was scrapped.
* For a short while after the update, players would get a notification in the chatbox upon login saying "Your favourite bosses can now be obtained as pets, so what are you waiting for? Get out and catch them all!" This is a reference to the {{wp|Pokémon}} franchise.
* In the first batch of boss pets, all examine texts were plays on their larger counterparts' examines.

==References==
{{Reflist}}

{{Boss pets}}
