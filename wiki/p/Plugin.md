# Plugin

Bron: https://runescape.wiki/w/Plugin (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37320836 · 2026-12-03
Categorieën: Betas, Interface, Plugins

{{External|os=RuneLite}}

Plugins are snippets of {{Wp|Lua}} code that augment or modify the RuneScape client. They are written by third-party developers and distributed on mod.io (https://mod.io/g/runescape/). Plugin support was released on 19 October 2026.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/runescape-plugins-officially-available-now|title=RuneScape Plugins Officially Available Now!|newsdate=19 October 2026}}{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/the-week-ahead-api-plugin-hub-launches-today
|title=The Week Ahead: API Plugin Hub Launches today!|newsdate=19 October 2026}}

Plugins use the official RuneScape application programming interface (API), which allow users to write code that interfaces with the client directly. They can access a range of functionality, such as the the variables stored on a player's account (like quest states, achievements, and unlocks), reading, modification, and drawing of interfaces, making external {{Wp|HTTP}} calls, and listening to specific in-game {{Wp|Event (computing)|events}}. They can be standalone, or have dependencies on other plugins.

Untrusted and in development plugins can run on dedicated worlds which have no impact on a player's progress. Only plugins published on mod.io can run on live worlds.

==Installing and managing plugins==

To install and manage plugins, players can open the Plugins interface, part of the Settings ribbon. The interface has two buttons at the bottom by default which open the Plugin Hub.

The Plugin Hub has two tabs, one for browsing for new plugins, and another for managing existing plugins. Browsing for new plugins shows a list of plugins sourced from the mod.io page, with an image, name, description, number of downloads, and author. The "i" button can be clicked to open the mod.io page for a plugin, and the "Install" button will install the plugin. When installing plugins, all of its dependencies will also be installed. A search box is provided to search for specific plugins, and the list can be sorted by number of installs or alphabetically.

The manage tab displays a list of all plugins that are installed. They can be enabled or disabled freely without uninstalling. Like the browse tab, the "i" button will open the plugin's mod.io page. The plugin can be reloaded by pressing the reload button. Clicking the flag button will open the plugin's page on mod.io, where players can report an issue with the plugin. If the plugin has settings available, they can be configured by clicking the cog button. Lastly, the trash button can be clicked to uninstall the plugin.

Once installed, plugin files are located inside the Jagex cache.

==Creating a plugin==
Plugins can be developed on any operating system that can run RuneScape. Developers will need to provide a <code>main.lua</code> entrypoint file and a <code>plugin.json</code> file describing their plugin, such as the name, version, dependencies, and permissions. They can develop and test their plugin on a developer world, which provides access to several commands in the developer console. The developer's current save file from the live game can be imported on the lobby screen. Any changes or progress made in these worlds are not carried over to the live game. Plugins must follow Jagex's guidelines and EULA (https://legal.jagex.com/docs/terms/eula). They cannot modify the game in unpredictable ways, provide an unfair gameplay advantage, or automate gameplay entirely.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/api-project-check-in|title=API Project Check-In|newsdate=18 June 2026|name=api-check-in}}

When a plugin is ready to be released, the developer must submit it to mod.io. Plugin submissions are sent to a queue to be approved by a Plugin Moderator from Jagex. There's no concrete timeline for how long a plugin submission will take to be reviewed; the time it takes for a review is dependent on the type of plugin, its complexity, the dependencies it has, and the overall volume of submissions. All plugins are playtested by the Quality Assurance Team first.{{CiteReddit|author=JagexLight|title=Can the plugins that get approved release on random days or only during updates?|date=20 October 2026|url=https://www.reddit.com/r/runescape/comments/1xamfj7/comment/phwmzh2/?context=3|archiveurl=https://web.archive.org/web/20261022145101/https://www.reddit.com/r/runescape/comments/1xamfj7/comment/phwmzh2/?solution=c46503eb1d90c198c46503eb1d90c198&js_challenge=1&jsc_token=2824be10929bdc604753c70a67a1c33112a100f8e874cef91fff57ba29a3c13a&jsc_orig_r=&context=3|archivedate=22 October 2026}}

Approved plugins are released in batches.{{CiteDiscord|author=Mod Light|url=https://discord.com/channels/1523582684109082645/1558070048483180545/1561693658141560924|quote=New plugins will be launching in batches over the coming weeks. We're not able to confirm the exact cadence yet but once we know more, we'll share this info with you.|date=19 October 2026}}

===Resources===
Details on how to develop a plugin, and a reference of API methods, can be found in the official RuneScape Client API documentation (https://developer.runescape.com/rs/index.html). Plugins can access the values of both VarPlayers and VarBits.

The plugin development worlds can be accessed by clicking one of these buttons:

<span class="plainlinks" style="display: flex; gap: 0.5em;"><span class="cdx-button cdx-button--action-progressive cdx-button--weight-primary">Jagex Launcher beta</span> (https://rs.wiki/rsbeta)[rs-launch://www.runescape.com/jav_config_beta.ws <span class="cdx-button cdx-button--action-progressive cdx-button--weight-primary">Standalone client beta</span>]</span>

==Development history==

The project was first announced in January 2026 as part of the Road to Restoration series of updates.{{CiteGeneral|url=https://www.jagex.com/news/an-ambitious-new-era-dawns-for-runescape-as-it-marks-its-25th-anniversary|title=An Ambitious New Era Dawns For RuneScape, As It Marks Its 25th Anniversary|author=Jagex|date=19 January 2026|accessdate=|archiveurl=https://reldo.runescape.wiki/i/27964574|archivedate=21 October 2026}}{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/the-roadmap-that-changes-runescape-forever|title=The Roadmap That Changes RuneScape Forever|newsdate=19 January 2026}} Prior to this, some players used third-party software such as Alt1 Toolkit which relied on {{wp|optical character recognition}} to read the current game state and provide some tools and functionality (rather than interfacing directly with the client). Players of Old School RuneScape had already been able to use plugins through {{osl|RuneLite|RuneLite}}, an approved third-party client.

During the first half of 2026, development focused on establishing the project's code architecture. Jagex stated that Lua had been selected as the language used to create plugins.{{NamedRef|api-check-in}}

By August 2026, Jagex had hired Mod Fable as the Technical Community Manager and Mod Jewel as a Plugin Moderator to help oversee the project. In the August 2026 Month Ahead, Jagex showcased previews of some in-development plugins by third-party developers, such as Quest Helper, Entity Hider, and Menu Entry Swapper.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/augusts-month-ahead|title=August's Month Ahead|newsdate=5 August 2026}}{{CiteVideo|url=Kyjz6s5A-c8|title=RuneScape Plugin Updates and MORE!|author=RuneScape|date=5 August 2026}}

On 6 October 2026, a beta became available to test a small selection of plugins on worlds separate from the live game.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/api-plugin-hub-beta-out-now|title=API Plugin Hub (Beta) Out Now!|newsdate=6 October 2026}}{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/the-week-ahead-plugin-beta-starts-today|title=The Week Ahead: Plugin Beta Starts Today!|newsdate=6 October 2026}}

The plugins available to test were:
* PrettyUI, a library for constructing interfaces which other plugins depend on.
* Quest Helper, a plugin for guiding players through quests by highlighting NPCs, objects, and steps.
* Menu Entry Swapper, a plugin which allows players to customise and rearrange the interaction options of items and other menus.
* Tilemarkers, which allows players to mark specific tiles in the game, export them, and save them to presets.
* Job Gauges, which adds additional interface overlays for combat-related cooldowns and buffs.
* Entity Hider, a plugin providing the ability for players to hide specific entities in the game, such as familiars, other players, and NPCs.

On 15 October 2026, Mod Ryan announced that plugins would be available in RuneScape starting from 19 October 2026.{{CiteNews|author=Mod Ryan|url=https://secure.runescape.com/m=news/reignited-an-update-from-mod-ryan|title=Reignited: An Update From Mod Ryan|newsdate=15 October 2026}}{{CiteVideo|url=l5bWocJHxd0|title=An Update on RuneScape Reignited|author=RuneScape|date=15 October 2026}}

All of the plugins available during the open beta went live in-game on 19 October 2026.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/runescape-plugins-officially-available-now|title=RuneScape Plugins Officially Available Now!|newsdate=19 October 2026}}

On 5 November 2026, a second batch of plugins were released. This included 13 brand-new plugins, alongside 4 dependency plugins. Other existing plugins were also updated.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/runescape-official-plugins---batch-2-out-now|title=RuneScape Official Plugins - Batch 2 Out Now!|newsdate=5 November 2026|name=batch2}}

A third batch of plugins were released on 19 November 2026.{{CiteNews|author=The RuneScape Team|url=https://secure.runescape.com/m=news/runescape-official-plugins---batch-3-out-now|title=RuneScape Official Plugins - Batch 3 Out Now!|newsdate=19 November 2026}}

==Gallery==
===Promotional===

===Open Beta===

==Transcript==
{{Hastranscript}}

==Update history==
{{UH|
* {{UL|type=update|update=RuneScape Official Plugins - Batch 3 Out Now!|date=19 November 2026}}
** Third batch of plugins released.

* {{UL|type=update|update=The Week Ahead: Well of Restoration & Flesh Hatcher Combat Achievements|date=16 November 2026}}
** Added temporary confirmation prompt about possible crashes when updating plugins.

* {{UL|type=hidden|update=The Week Ahead: Ghrazi Blood Knights Solo Mode & Community Updates!|date=9 November 2026}}
** The 'Install' pop-up interface has been updated to indicate the file size of the plugin and each dependency in place of the number of downloads, including a warning about longer download and install times if the plugin size is 500 MB or more.
** Added a new 'Installing...' interim text for the Install buttons on the Browse tab.

* {{UL|type=update|update=RuneScape Official Plugins - Batch 2 Out Now!|date=5 November 2026}}
** Second batch of plugins released.

* {{UL|type=update|update=RuneScape Plugins Officially Available Now!|date=19 October 2026}}
** First batch of plugins released.

* {{UL|type=beta|update=API Plugin Hub (Beta) Out Now!|date=6 October 2026}}
** Added to beta.
}}

==External links==
* RuneScape Client API documentation on developer.runescape.com (https://developer.runescape.com/rs/getting-started.html)
* RuneScape Plugin Portal discord (https://rs.game/RS-Plugin-Discord)
* RuneScape Plugins library on mod.io (https://mod.io/g/runescape/)

==References==
{{Reflist}}

{{Interface}}
