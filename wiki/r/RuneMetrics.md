# RuneMetrics

Bron: https://runescape.wiki/w/RuneMetrics (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37226952 · 2026-11-03
Categorieën: Subscription

RuneMetrics is an in-game analytics tool that was released on 22 February 2016.{{CiteVideo|url = 39842198|site=Twitch|title = Developer Q&A - Invention, RuneMetrics & God Scoreboard|name = DevQA Invention, RuneMetrics, God Scoreboard|lost=yes}} It was introduced to replace the previous Adventurer's Log feature, which was removed on 11 May 2016 (for the English website version). It consists of an experience tracker and a drop log, along with an array of advanced features.{{CiteForum|author=Mod SayIn|url=http://services.runescape.com/m=forum/a=946/forums.ws?16,17,921,65740462|archivedate=15 June 2016|archiveurl=https://archive.ph/v7hNu|title=Introducing RuneMetrics|forum=Future Game Updates|postdate= 29 January 2016|name=Introducing RuneMetrics}} 

Full access to the tool's features previously required a RuneMetrics Pro subscription, which ceased to be purchaseable beginning on 19 January 2026, as part of the Road to Restoration initiative. Existing subscriptions automatically ended on 18 February 2026. Players could download their data from the web version until 20 March 2026, after which the web version was shut down.{{CiteGeneral|url=https://support.runescape.com/hc/en-gb/articles/207719205-RuneMetrics-Pro|title=RuneMetrics Pro - Support|accessdate=18 February 2026|archiveurl=https://reldo.runescape.wiki/i/14904178|archivedate=18 February 2026|quote=As of 19th January 2026, we are no longer offering the purchase of RuneMetrics Pro. Your RuneMetrics Pro subscription will automatically end on 18th February 2026, and you will not be charged again.
RuneMetric Pro players will have until 20th March 2026 to download any data they would like to keep from the RuneMetrics Pro website.|name=proremoval}} The in-game features included in RuneMetrics Pro became free for all members on 16 March 2026.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/the-roadmap-that-changes-runescape-forever|title=The Roadmap That Changes RuneScape Forever|newsdate=19 January 2026|name=free}}

RuneMetrics Pro was purchasable for £4.99 or 1 bond per month. Players who had bought premier membership were able to buy access for £2.49 per month or 1 bond per 2 months. Free-to-play players were able to purchase RuneMetrics Pro.{{CiteVideo|url = 1zZQ5mFTED0|title = RuneScape RuneMetrics Developer Q&A|author = RuneScape|date=3 February 2016|name = DevQA God Books and RuneMetrics}} If a player's RuneMetrics Pro subscription ran out then their data was recorded for a further 2 weeks, after which no new data was saved. If the player did not subscribe within 3 months their data was no longer kept.{{CiteVideo|url=Q6HRM6o9d4|title=RuneScape - God Wars 2 Developer Q&A #1}}

==Features==
* Autopopulate the Metrics interface's skill experience tracker which tracks total experience, combat experience, and skill experience in all {{Globals|total skills}} skills{{NamedRef|DevQA God Books and RuneMetrics}}, from all sources, including quest rewards and lamps.
* Drop logger which can be toggled to show all items dropped or items that are picked up by the player. It counts drops that are processed by drop cleaners (e.g. a charming imp).{{NamedRef|DevQA God Books and RuneMetrics}}
* Skill experience tracker displays XP/hour based on previous 5 minute window of experience gained.{{NamedRef|DevQA God Books and RuneMetrics}}
* Skill experience tracker displays ETA for time to level. This works for player-set targets, including virtual level targets, or default to the next level if a target is not set.{{NamedRef|DevQA God Books and RuneMetrics}}
* Combat experience tracker showing total damage, damage per minute, accuracy and XP/hour. This does not reset when changing monsters.{{NamedRef|DevQA God Books and RuneMetrics}}
* Wealth tracking and GP gain/loss per hour calculation based on previous 5 minute window. This includes wealth gained/lost from completing clue scrolls and from Grand Exchange transactions, but it is not possible to view information about these sources individually.{{NamedRef|DevQA God Books and RuneMetrics}} 
* "Send to graph" option on right-click in Metrics tracker. This displays a graph of experience gains over time; the time interval that the graph uses can be adjusted by scrolling in and out.{{NamedRef|DevQA God Books and RuneMetrics}} 

==RuneMetrics interface==

The RuneMetrics interface is accessible from the ribbon for player using the default interface mode.
{{Clear|left}}
===Metrics tab===

In this tab you can customise and pull out the Metrics window into your interface.
Right click column or row headings to access more customisations. The Metrics window layout can be reset to the default layout without causing a reset to your data.

The following toggles in this tab customise the Metrics window:
* Show precise values decides whether full or abbreviated (to the closest thousandth or millionth) values for experience gains, combat and wealth statistics are shown.
* Show XP change value toggles whether or not experience change values appear momentarily next to the skill rows upon gaining experience.
* Show health warning shows a red tint around the screen when your character has less than 20% health remaining.
* Only update XP/h on XP gain displays more stable values for XP/h by only updating XP/h on XP gaining events.
* Display toolbar displays the toolbar in the pulled out Metrics window.
* Lightweight mode turns the Metrics window transparent. Lightweight windows cannot be tabbed together.

There are also selectable settings for the following:
* Choosing data interval for experience tracking (since reset, current session (resetting if the player has been logged out for two hours or more) and stopwatch).
* Removing rows after period of inactivity (never, 1 minute, 2 minutes, 3 minutes, 4 minutes, 5 minutes, 6 minutes, 7 minutes, 8 minutes, 9 minutes or 10 minutes).
* Maximum skill rows displayed in the Metrics window (1-28 or maximum (29)).

===Graphs tab===

The following toggles affecting the customisable Graphs interface can be found in this tab:
* Show average field
* Show average line over the graph
* Show min/max values
* Show guide lines
* Vary graph colour by skill
* Display toolbar

===Drops tab===

In this tab you can toggle the showing of stack value and select the drop log mode for the customisable Drops interface (drop or loot). Drop quantities do not exceed 2,147,483,647; any drops valued over this amount are cleared. Currently not all items are logged, despite being dropped. A maximum of 100 drop entries can be recorded in the drops tab before they are overwritten by newer drops.

The stack value pop-up messages appear when loot is dropped on the ground and are colour-coded as follows:
{| class="wikitable"
|+
!Colour
!Loot value
|-
|{{Colour|#ffffff|White|#000000}}
|less than 1k
|-
|{{Colour|#1eff00|Green}}
|1k - 1M
|-
|{{Colour|#0070dd|Blue}}
|1M - 100M
|-
|{{Colour|#a335ee|Purple}}
|100M - 1B
|-
|{{Colour|#ff8000|Orange}}
|more than 1B, some boss pets
|}
{{Reflist|group=n}}

==Website functionalities (historical)==
===Welcome page===
Every player could land on the welcome page, to either search for a player, or login to their account to view the profile.

===Overview===
The page was accessed through "Summary" on the side bar.

While viewing their own profile without RuneMetrics Pro enabled or another player, it would show the total played time, recent activity, stats of skills, clan and clan avatar, and a donut chart of quests.

While viewing a RuneMetrics Pro enabled profile, it would show an additional section, including XP Split, XP Gain - Daily, Kills and Drops, and Wealth graphs.

===Levels===
The page was accessed through "Levels" under the "XP and Levels" section on the side bar.

It showed total experience, total level, including virtual level, combat level on the top. Another table below was a full breakdown of skills, showing total experience, level, progress to level (a bar chart and percentage), experience left, and the rank of a skill.

===XP Gain - Monthly===

The page was accessed through "XP Gain - Monthly" under the "XP and Levels" section on the side bar.

It displayed the experience gained over a period of time and summarises it monthly. In addition to overall stats, players could also add other skills to the bar chart below.

The upper part of the page was a table showing total gain, average gain, gain this month, and the rank of a record.

The lower half was a long bar chart displaying monthly statistics. Players could hover their mouse over the bar chart to see the exact values.

The maximum time range of this page was 12 months. Players could not adjust the time range.

===XP Gain - Daily===
The page was accessed through "XP Gain - Monthly" under the "XP and Levels" section on the side bar. It was hidden while viewing another player. It was locked while viewing a profile without RuneMetrics Pro enabled.

It displayed the experience gained over a period of time and summarised it daily. In addition to overall stats, players could also add other skills to the bar chart below.

The upper part of the page was a table showing total experience gain, bonus experience gain, reward experience gain, average gain, personal best of a day.

The lower half was a long bar chart displaying daily statistics. Players could hover their mouse over the bar chart to see the exact values. Players could also click on specific bars to view more detailed statistics.

Players could choose to show personal bests and averages on the bar chart.

In addition to the preset buttons "Today", "Yesterday", "Past 7 Days" and "Past 30 Days", players could also select the start and end dates of the time range displayed on the page. The earliest date players could choose was 1 January 2021, but this did not mean that players would be able to see the data. Normally, only data from subscriptions starting with the RuneMetrics Pro would be displayed.

===XP Split===
The page was accessed through "XP Split" under the "XP and Levels" section on the side bar. It was hidden while viewing another player. It was locked while viewing a profile without RuneMetrics Pro enabled.

It displayed the experience gained over a period of time and summarised it by skills. Players could choose to show personal bests and averages on the bar chart.

In addition to the preset buttons "Today", "Yesterday", "Past 7 Days" and "Past 30 Days", players could also select the start and end dates of the time range displayed on the page. The earliest date players could choose was 1 January 2021, but this did not mean that players would be able to see the data. Normally, only data from subscriptions starting with the RuneMetrics Pro would be displayed.

===Activities===
The page was accessed through "Event Log" under the "Activity" section on the side bar.

The Event Log was a members-only feature of the RuneMetrics website. It contained many functions that a player might find useful, including recent activity, quests recently completed, skills recently trained, and notable drops recently obtained. It displayed the 20 most recent records in the log.

It provided a {{Wp|RSS|RSS feed}} of the event log for players.

====Previous version====
{{See also|RuneMetrics/Adventurer's Log}}
The Event Log (then called Adventurer's Log) was a feature previously accessed through the Community tab of the RuneScape main page and the HiScores section. Any member player's log could be accessed by typing in the player's name if their privacy setting was set to 'Public'; if set to 'Friends Only', then the friend had to log in. If set to 'Private', the player had to be logged in to access their own log.

===Quests===
The page was accessed through "Quests" under the "Activity" section on the side bar.

It showed the difficulty, quest points, membership requirement, and completion status of all quests. It showed only four statuses, "Not started", "Started", "Completed", and "Not eligible". The difficulty of a quest was already hidden in game.

===Wealth Change===
The page was accessed through "Wealth" under the "Activity" section on the side bar. It was hidden while viewing another player. It was locked while viewing a profile without RuneMetrics Pro enabled.

It showed the coins gain or loss over a period of time and summarised it hourly. Players could choose to show personal bests and averages on the bar chart. Players could also click on specific bars to view more detailed statistics.

In addition to the preset buttons "Today", "Yesterday", "Past 7 Days" and "Past 30 Days", players could also select the start and end dates of the time range displayed on the page. However, since it was based on hourly statistics, it only displayed statistics for approximately 48 hours.

The earliest date players could choose was 1 January 2021, but this did not mean that players would be able to see the data. Normally, only data from subscriptions starting with the RuneMetrics Pro would be displayed.

===PvM Kills===
The page was accessed through "Kills and Drops" under the "Activity" section on the side bar. It was hidden while viewing another player. It was locked while viewing a profile without RuneMetrics Pro enabled.

It showed the monsters killed and the items dropped within a certain period of time and summarised it in 15 records per page. Players could choose to show personal bests and averages on the bar chart. Players could also click on specific bars to view more detailed statistics.

In addition to the preset buttons "Today", "Yesterday", "Past 7 Days" and "Past 30 Days", players could also select the start and end dates of the time range displayed on the page. The earliest date players could choose was 1 January 2021, but this did not mean that players would be able to see the data. Normally, only data from subscriptions starting with the RuneMetrics Pro would be displayed.

Because organising the records took time, if a player selected a very long date range that contained a large number of records, it did not always display correctly or could become unresponsive.

===Friends list===
The page was accessed through "Friends List" under the "Friends" section on the side bar. It was hidden while viewing another player.

The top displayed statistics on the number of friends online and the total number of friends. The lower half displayed the friends' online status and membership status.

The players could click on the row where a friend was located to enter their profile page.

===Friends Activity===
The page was accessed through "Friends' Event Log" under the "Friends" section on the side bar. It was hidden while viewing another player.

This was the friends' version of the "Activities" page. It displayed the recent activities of the player's friends, including recently completed quests, recently trained skills, and recently acquired notable drops. It displayed the 60 most recent records in the log.

==Gallery==

===Viewing a logged-in account===

===Viewing another player===

==Update history==
{{UH|
* {{UL|type=patch|update=The Week Ahead: Double XP Returns & New Marketplace Bundles|date=2 November 2026}}
** Removed references to the decommissioned website extension to RuneMetrics from in-game UIs.
*** The example graphs and references to 'historical data' on the RuneMetrics website were removed from the Graphs and Drops tabs.

* {{UL|type=patch|update=Havenhythe Out Now|date=23 March 2026}}
** Fixed an issue that caused the RuneMetrics tabs to be locked on default options.

* {{UL|type=coldfix|date=16 March 2026}}
** 17:30 UTC: Fix some odd behaviours in RuneMetrics.

* {{UL|type=update|update=DailyScape Overhaul & Free Runemetrics for Members|date=16 March 2026}}
** The in-game RuneMetrics functionality is now completely free for all paid members (including bond users).

* {{UL|type=patch|update=February's Month Ahead & New Quest|date=2 February 2026}}
** Fixed an issue with the RuneMetrics interface not loading correctly in some situations.

* {{UL|type=patch|update=Double XP & Amascut next steps - This Week In RuneScape|date=11 August 2025}}
** Sandy clues are now referred to as 'Holiday treasure trails' rather than 'Customer Support treasure trails' within RuneMetrics.

* {{UL|type=patch|update=This Week In RuneScape: SteelSeries & Prime Gaming|date=20 September 2021}}
** The glowing effect on gained XP value has been removed.

* {{UL|type=patch|update=This Week In RuneScape - Double XP LIVE|date=15 February 2021}}
** RuneMetrics now properly tracks Vorago kills.

* {{UL|type=patch|update=This Week In RuneScape - 20/07/20#Fixes|date=20 July 2020}}
**Runemetrics no longer displays the 'Underground Pass' quest as completed when it was neither started nor in-progress.

* {{UL|type=patch|update=Patch Notes (18 March 2020)|date=18 March 2020}}
** Updated the checkbox style for the RuneMetrics drop logs on mobile to be consistent with other interfaces.
** Fixed a RuneMetrics issue on mobile that was preventing users from being able to toggle stack value off.

* {{UL|type=patch|update=Patch Notes (10 February 2020)|date=10 February 2020}}
** The Purple Cat miniquest and Fremennik sagas no longer appear as "not started" in the Runemetrics quest log when you have completed them.

* {{UL|type=patch|update=Patch Notes (7 October 2019)|date=7 October 2019}}
** Fixed an issue where drop stack values were not showing up near the loot they are representing.

* {{UL|type=patch|update=Patch Notes (12 August 2019)|date=12 August 2019}}
** Rat Pits are no longer mentioned on RuneMetrics after completing Rat Catchers quest.

* {{UL|type=patch|update=Patch Notes (5 August 2019)|date=5 August 2019}}
** Jogre bones will now display correctly in the drop log whilst the bone crusher is active.

* {{UL|type=patch|update=Patch Notes (28 May 2019)|date=28 May 2019}}
** Fixed a RuneMetrics typo after a player completes the Desperate times quest.

* {{UL|type=patch|update=Patch Notes (4 March 2019)|date=4 March 2019}}
** Improved the interactions with loot drops from monsters
*** The stack value pop-up when a monster drops an item will now show a list (max. 8) of objects that dropped on mobile.
*** On PC the stack value remains and is now colour coded.
*** The stack value pop-up is uses a more easily legible font.
*** Improved the drop log font so it is more legible on a mobile device.
*** The RuneMetrics Drop Log has a button to open the AoE looting interface.

* {{UL|type=hidden|update=Weekly game update: 14th January|date=14 January 2019}}
** Login message advertising the free use of RuneMetrics Pro for members is added: {{RSFont|Have you heard? We're giving all members access to the full in-game features of RuneMetrics until 7th February, check it out via the RuneMetrics tab now!|colour=#00FF00|bg=#0A1720}}

* {{UL|type=patch|update=Weekly Update: 12th November 2018|date=12 November 2018}}
** RuneMetrics no longer takes you away from the App to a website when attempting to upgrade, the only way to upgrade is to purchase with Bonds.

* {{UL|type=patch|update=Patch Notes (17 September 2018)|date=17 September 2018}}
** The Ancient Artefact drop, unlocking the Bombi pet from Vorago has been added to the Runemetrics activity drop log.

* {{UL|type=ninja|update=Patch Notes (28 August 2018)|date=28 August 2018}}
** Beneath Cursed Tides, Gower Quest and Let Them Eat Pie are now listed as F2P in RuneMetrics on the RuneScape website.

* {{UL|type=patch|update=Patch Notes (9 April 2018)|date=9 April 2018}}
** Cinderbane glove drops now show up on the Runemetrics activity page.

* {{UL|type=patch|update=Patch Notes (12 February 2018)|date=12 February 2018}}
** Items dismantled by a Spring Cleaner are now added to the RuneMetrics drop log.

* {{UL|type=patch|update=Patch Notes (15 January 2018)|date=15 January 2018}}
** The players who were previously unable to take advantage of the 2-for-1 RuneMetrics Premier Club offer can now do so.
** An option to reset all metrics rows when the data interval is set to 'since reset' has now been added.

* {{UL|type=patch|update=Patch Notes (4 December 2017)|date=4 December 2017}}
** The Metrics graph now shows data again.

* {{UL|type=patch|update=Patch Notes (23 October 2017)|date=23 October 2017}}
** The RuneMetrics interface is now visible during Kegger, Racing, Table dancing and Zapper minigames at the NovtumberFest event.

* {{UL|type=patch|update=Patch Notes (11 September 2017)|date=11 September 2017}}
** The Runemetrics loot log now records items that are auto-collected or auto-converted.

* {{UL|type=ninja|update=Patch Notes (14 August 2017)|date=14 August 2017}}
** The Runemetrics telemetry display is no longer displayed by default when quick-loading a predefined interface layout.

* {{UL|type=patch|update=Patch Notes (12 December 2016)|date=12 December 2016}}
** Picking up noted and unnoted items will no longer add a duplicate entry for the same item in RuneMetrics loot window.

* {{UL|type=patch|update=Patch Notes (24 October 2016)|date=24 October 2016}}
** Runemetrics rows no longer get muddled, showing XP added to the wrong skill.

* {{UL|type=patch|update=Patch Notes (18 July 2016)|date=18 July 2016}}
** XP gained has been added beside the RuneMetrics tracker to replicate previous functionality. Please note, if the tracked skill is "Lots!", the tracking mode must be set to "this session" for these to appear. This setting can also be toggled.

* {{UL|type=patch|update=Patch Notes (4 July 2016)|date=4 July 2016}}
** Players without RuneMetrics Pro may now benefit from the "Low health warning" feature and the "Stack value" feature.
** Added a new ultra-light interface mode for RuneMetrics.

* {{UL|type=ninja|update=Patch Notes (16 May 2016)|date=16 May 2016}}
** RuneMetrics for Ironman characters now uses High Alchemy values when determining stack values for monster drops.

* {{UL|type=patch|update=Patch Notes (9 May 2016)|date=9 May 2016}}
** Players can now hover over their RuneMetrics skills to see more information about their skill, such as their current XP and remaining XP to goal.
** Players benefiting from RuneMetrics Pro will now correctly see Living Rock creatures on their kills and drops tracker on the website.

* {{UL|type=patch|update=Patch Notes (18 April 2016)|date=18 April 2016}}
** Kill and drop logs in RuneMetrics now work correctly for the Heart of Gielinor bosses and from looting the Barrows chest.

* {{UL|type=patch|update=Patch Notes (4 April 2016)|date=4 April 2016}}
** Players can now open the RuneMetrics settings interface while in combat.
** Fixed an issue with the RuneMetrics Stopwatch showing negative values incorrectly.
** RuneMetrics will now display Araxxor kills... even if you don't manage to defeat a more terrifying foe afterwards.
** RuneMetrics now correctly displays Nex kills.

* {{UL|type=patch|update=Patch Notes (7 March 2016)|date=7 March 2016}}
** Corrected an issue with the RuneMetrics health overlay that was stopping some players from using the fixed device.
** The RuneMetrics health warning overlay will now display under certain other effects, such as the Spirit Realm.

* {{UL|type=patch|update=Patch Notes (29 February 2016)|date=29 February 2016}}
** It is now possible to toggle the colour of the RuneMetrics in-game graphs to use either the default colour scheme, or the colour scheme used by the website.
** Hovering over a bar on a RuneMetrics graph now affects the transparency of the bar, rather than switching the colour of the bar.
** The "Quantity" column title is now abbreviated when required on the RuneMetrics drop log interface.
** Queen Black Dragon kills now appear in the RuneMetrics kill logs on the website.
** Corrected a typo on one of the RuneMetrics interface tooltips.
}}

==References==
{{Reflist}}

{{Interface}}
