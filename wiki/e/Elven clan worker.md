# Elven clan worker

Bron: https://runescape.wiki/w/Elven_clan_worker (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37319983 · 2026-12-03
Categorieën: Thieving

{{Redirect|Prifddinas worker|the outfit|Prifddinian worker's outfit}}
{{Current VoS}}
Elven clan workers are elves found in the eight districts of Prifddinas. They can be pickpocketed for various loots starting at level 91 Thieving, and are noteworthy for dropping hard and elite clue scrolls at a fairly frequent rate. Experience is increased by 20% when the Voice of Seren is in the clan's district. Boosts may be used if the player does not have the required Thieving level.

Like most other pickpocket targets, elven workers are automatically pickpocketed, so there is no need to repeatedly click on the NPC. 

There are three "strikes" when pickpocketing the workers:
* Strike one - the worker will say {{RSChat|What was that?|color=yellow|bg=black}} and a game message will appear stating {{RSFont|You have raised Clan (name) suspicions. 1 out of 3 strikes.|color=red}}
* Strike two - the worker will say {{RSChat|What are you doing?|color=yellow|bg=black}} and a game message will appear stating {{RSFont|Clan (name) is starting to notice your sneaky ways. 2 out of 3 strikes. They'll catch you the next time.|color=red}}
* Strike three - the worker will say {{RSChat|You think clan (name) is easily fooled? We will be watching you (player name).|color=yellow|bg=black}} and a game message will appear stating that {{RSFont|Oh dear, they've caught you and they've warned the rest of clan (name).|color=red}} All workers of that clan will be alert of the player and cannot be pickpocketed for 20 minutes.

During the first two strikes, players cannot pickpocket from the target that caught them for a brief amount of time; attempting to do so will state that they are too alert to be pickpocketed from.

Players can avoid being locked out entirely by simply pickpocketing another worker (or refreshing their Crystal Mask spell) before getting caught. Like other NPCs, a sound cue will play when the player's success chance drops below 100%, and the message {{RSChat|Your pickpocketing target becomes aware of your presence|color=yellow|bg=black}} will show up in the chatbox.

After 20 minutes have passed from the third strike, a message will appear stating {{RSFont|Clan (name) has forgotten about your pickpocketing.|color=#ffcc00}}, and they can be pickpocketed from again. This can be lowered to 15 minutes with the use of an active Totem of Crystal. The cooldown can be skipped completely by using an Elf thieving reset token. Of note, the timer will continue to decrease when lobbied or logged off.

{| class="wikitable sortable" style="text-align:right;"
! Elven worker !! {{skill clickpic|Thieving}} !! XP !! VoS XP
|-
| Iorwerth worker || 91|| 151.4|| 181.68
|-
| Ithell worker || 92|| 157.5|| 189
|-
| Cadarn worker || 93|| 163.5|| 196.2
|-
| Amlodd worker|| 94|| 169.5|| 203.4
|-
| Trahaearn worker|| 95|| 175.6|| 210.72
|-
| Hefin worker|| 96|| 181.6|| 217.92
|-
| Crwys worker|| 97|| 187.6|| 225.12
|-
| Meilyr worker|| 98|| 193.7|| 232.44
|}

==Best experience==
{{Calc use|Template:Elven worker}}
The form below will create a table of worker experience, sorted from best to worst, based on your Thieving level and the current Voice of Seren.
<div class="jcConfig">
 template  = Elven worker
 form       = xForm
 result      = xResult
 param     = level|Level|99|int
 param     = vos|||voiceofseren
 param     = current|Use current VoS?|false|toggleswitch||false=selfDefinedVoS
 param     = selfDefinedVoS|Self-defined Voice of Seren||group|vos1,vos2
 param     = vos1|Voice 1|Amlodd|select|Amlodd,Cadarn,Crwys,Hefin,Iorwerth,Ithell,Meilyr,Trahaearn
 param     = vos2|Voice 2|Cadarn|select|Amlodd,Cadarn,Crwys,Hefin,Iorwerth,Ithell,Meilyr,Trahaearn
 param     = boost|Abyssal lurker?|No|select|No,Yes
</div>

<div id="xForm">This text will disappear if the form is loaded properly. If it is not loading, you may need to check that you have JavaScript enabled and functioning properly.</div>

<div id="xResult">This text will disappear if the form is submitted.</div>

==Money making guide==
{{Mmgsection|Pickpocketing elven workers}}

==Dialogue==
{{Hasdialogue|npc}}

==Update history==
{{UH|
* {{UL|type=patch|update=December 2nd Mega-Patch Notes|date=2 December 2026}}
** Pickpocketing NPCs XP has been rebalanced. For more information on why this change has been implemented, please visit our previous blog

* {{UL|type=patch|update=Patch Notes: Early-Game Rebalance|date=16 February 2026}}
** Now, when you start pickpocketing a target, you'll have a base 75% success rate at the level you unlock that target. For example, when you hit level 10 and start stealing from Farmers, you start with a 75% chance. This increases by 1% for every level above the unlock level, so by level 35, you're at 100%. On top of that, most targets get an extra "10-level boost" for your next 10 pickpockets. After those 10, your success rate drops by 1% per additional pickpocket until you either fail or switch to another target, which resets the count and the success rate. And of course, all other buffs still apply, giving invisible boosts on top of this.
*** This behaviour replaced the original mechanics of elven clan pickpocketing, where suspicion was shared across the workers in each clan and the chance would not reset upon getting caught once or twice.
*** The 1% decrease per pickpocket was adjusted to 0.25% per pickpocket on 19 February 2026

* {{UL|type=patch|update=February's Month Ahead & New Quest|date=2 February 2026}}
** Fixed an issue that prevented pickpocketing in Prifddinas to fail.

* {{UL|type=ninja|update=Patch Notes (12 February 2018)|date=12 February 2018}}
** The number of times a player can be caught thieving in Prifddinas now starts to cool down after being caught once.

* {{UL|type=patch|update=Patch Notes (10 April 2017)|date=10 April 2017}}
** Prifddinas thieving clan cooldown timers were added to the buff bar.

* {{UL|type=patch|update=Patch Notes (18 January 2016)|date=18 January 2016}}
** Messages for being caught when picking Prifddinas elves' pockets will now include the clan's name.
}}

==Trivia==
* Elven clan workers were the first NPCs to offer continuous pickpocketing, before this feature was rolled out to majority of Thieving NPCs alongside a rework of the Sticky Fingers relic power on 7 November 2022.

{{Prifddinas}}
