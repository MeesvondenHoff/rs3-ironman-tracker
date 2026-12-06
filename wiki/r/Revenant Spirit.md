# Revenant Spirit

Bron: https://runescape.wiki/w/Revenant_Spirit (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37259414 · 2026-11-13
Categorieën: Pet unlock items

{{Infobox Item
|name = Revenant Spirit
|image = 
|release = 11 March 2019
|update = Bounty Hunter Reward Redistribution
|members = Yes
|quest = No
|tradeable = No
|equipable = No
|stackable = No
|disassembly = No
|actions = Unlock Pet, Destroy
|value = 0
|alchable = No
|destroy = This item cannot be reclaimed if destroyed.
|kept = alwaysinclwild
|examine = Use this item to unlock different versions of the revenant pet. You will need to use it before another can be obtained.
|weight = 0.5
|configname = dmbh_pet_rev_drop
|id = 47660
}}

The Revenant Spirit is a rare drop from revenants, being rarer from lower level revenants. It can be used to unlock a Revenant Pet. By default, players automatically start with imps and work their way up to dragon. If the player already possessed the revenant pet from the now-removed Bounty Hunter, then it automatically unlocks the next skin for it. As the player obtains more revenant skins, the drop rate for the next spirit in line will become increasingly rarer. As with the revenants' unique drops, higher levelled revenants have a better chance of dropping their spirit. Revenant spirits are indicated with a tier 3 loot beam.

If the player does not redeem a revenant spirit and rolls another one while killing Revenants, then a message will appear stating {{RSFont|You missed out on a Revenant Spirit as you already own one.}} There is no use in holding revenant spirits, so they should be claimed immediately upon being obtained.

==Drop chance==
The drop chance of the revenant spirit scales with two values: the combat level of the revenant being killed, and the number of pets already owned. It is calculated as such:

<math>
\begin{align}
base & = (\text{number of pets} + 1) \times 250 \\
chance & = \frac{1}{\left \lfloor base \times \frac{150}{\text{revenant combat level}} \right \rfloor}
\end{align}
</math>

There are four revenant goblins, each with a separate combat level, which are all considered individually (i.e. there is not a single value for goblin - each of the four versions uses their own combat level in the calculation).

The following calculator can be used to calculate individual chances, or use the 'All' revenant to show all for that pet number - combined with 'show all' to see all of the chances.
{{Calc use|Template:Revpet}}
{{form calculator
|page = Revenant Spirit
|template = Revpet
|form=revPetIn
|result=revPetOut
|outputtype=verticaltable
|tablecss=min-width:30em;
|param1 = rev
|label1 = Revenant killed
|default1 = Imp
|range1 = Imp,Goblin (level 16),Goblin (level 19),Goblin (level 22),Goblin (level 28),Icefiend,Pyrefiend,Hobgoblin,Vampyre,Werewolf,Cyclops,Hellhound,Demon,Ork,Dark beast,Knight,Dragon,All
|type1 = select
|param2 = pet
|label2 = Current pet owned
|default2 = None
|range2 = None,Imp,Goblin,Icefiend,Pyrefiend,Hobgoblin,Vampyre,Werewolf,Cyclops,Hellhound,Demon,Ork,Dark beast,Knight,Dragon,Show all
|type2 = select
}}

==Drop sources==
{{Drop sources|Revenant Spirit}}

==Transcript==
{{Hastranscript|item}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (1 April 2019)|date=1 April 2019}}
** Revenant spirits will no longer try to drop on F2P.

* {{UL|type=patch|update=Patch Notes (18 March 2019)|date=18 March 2019}}
** The revenant spirit pet item now appears with a loot beam when dropped.

* {{UL|type=update|update=Bounty Hunter Reward Redistribution|date=11 March 2019}}
** Added to game.
}}

{{Revenants}}
