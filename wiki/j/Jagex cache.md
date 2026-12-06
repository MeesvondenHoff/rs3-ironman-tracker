# Jagex cache

Bron: https://runescape.wiki/w/Jagex_cache (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37225423 · 2026-11-01
Categorieën: Mechanics, Rules and regulations, Jagex

{{External|os=RuneScape:Cache}}
The Jagex cache, also known as the RuneScape cache, is a bundle of files downloaded in the background of the game allowing players to quickly load and play RuneScape. Critical cache files are generally streamed to the player's computer the first time they load RuneScape, with the full cache becoming completely installed over time as the player experiences more of the game.

Every time RuneScape is updated, the cache on a player's computer must be updated to reflect any changes. Before the Java client shut down on 18 December 2019, a fully downloaded cache file would result in 9.58 GB. As of 20 October 2025, the NXT client's cache file size depended on how textures were toggled and displayed the total amount when preparing the cache while logged into the RuneScape Lobby: The cache file size displayed roughly 4,000 MB with textures turned off, roughly 5,700 MB with compressed textures, and roughly 8,500 MB with uncompressed textures.

The contents of the Java cache consisted of models, textures, and maps used in the current client version, as well as models and textures for unreleased content, items, and areas in a compressed form; native libraries for graphics rendering (OpenGL, DirectX and software modes) and other functions that were not available in pure Java could also be found within the cache.

==Installation paths==
The default installation paths for the RuneScape Client's cache are:

* Windows: <code>%ProgramData%\Jagex\RuneScape</code>
* Linux: <code>~/Jagex/RuneScape/</code>
* macOS: <code>/Users/<user>/Jagex/RuneScape</code>

For any operating system, including the ones listed above, the cache folder can be found by clicking on the cog icon on "loading client" screen that appears briefly after starting the client. It will open the client options menu, which includes the location of the cache folder.

=== Security concerns ===
Players should be cautious if they are to ever share their cache with other players, and are warned to never share their <code>Preference.dat</code>, <code>Preference3.dat</code>, or <code>Preference.cfg</code> from the legacy client and/or <code>Settings.jcache</code>, <code>Settings-###.jcache</code> (Where <code>###</code> is any number), or <code>GlobalSettings.jcache</code> files as they contain the players saved login email and TOTP Authenticator Tokens, potentially allowing others to bypass the RuneScape Authenticator and other account safeguards.

==Viewing the cache==
Unreleased models and textures commonly show up in the cache. Using third party software, players can view the cache in its entirety. There is no way to tell whether a model or texture is planned for a future update, is a work in progress, or is discontinued and will never be released. In spite of this, many players use third-party software to view the models in the cache and speculate on future updates.

===Game rules and legality===
Jagex states in their terms and conditions that "you must not reverse-engineer, decompile or modify any Jagex Product client software in any way (except to the extent allowed by applicable law)."{{CiteGeneral|url = https://www.jagex.com/g=runescape/terms/terms.ws#intellectual|title = Terms & Conditions - Jagex Games Studio|accessdate = 26 January 2017|archiveurl=https://reldo.runescape.wiki/i/17025720|archivedate=2 June 2021}} With reference to Section 1201 (a) of US Copyright law,{{CiteGeneral|url = http://www.copyright.gov/title17/92chap12.html#1201|title = Chapter 12 - Circular 92 {{!}} U.S. Copyright Office|accessdate = 26 January 2017|archiveurl=https://reldo.runescape.wiki/i/98839|archivedate=11 December 2012}} the legality of using such third-party software in the United States is disputed.

Jagex has also publicly stated that tampering with the game code can see "accounts banned from the game," however Jagex has not stated how they are able to discern if a player has viewed their cache, or if viewing the cache counts as tampering with game code. Posts made on the RuneScape Forums regarding the cache were hidden and locked because of outstanding rules on account security and third party software.

===Plugins in the cache===
Plugins that are installed to the client will have their files located in the cache, within a <code>plugins</code> folder. Each plugin has its own folder within the <code>plugins</code> folder that is named by its unique ID number, for example PrettyUI will be in the folder <code>plugins/6398181</code>. In the event of a plugin not working correctly, it can be manually uninstalled by deleting its folder from the cache, although this should not be performed while the client is running as that will cause the client to crash. The plugin can then be re-installed from the plugin hub. Plugin settings and saved data are not contained in the plugin folders, so using this method to re-install a plugin will not lose any plugin settings.{{CiteReddit|author=Mod Light|url=https://www.reddit.com/r/runescape/comments/1xbq61n/psa_plugin_crashes_21st_october/|title=PSA - Plugin Crashes (21st October)|quote=Navigate to the C:\ProgramData\Jagex\RuneScape\plugins folder of your computer and delete all folders (e.g. 6398181), which will uninstall all plugins, then re-install them. This should not remove any plugin saved settings.|date=21 October 2026|archiveurl=https://megalodon.jp/2026-1025-0310-17/https://www.reddit.com/r/runescape/comments/1xbq61n/psa_plugin_crashes_21st_october/|archivedate=24 October 2026}}

==Trivia==

* A different version of the dragon pickaxe was found in the cache years before its release. When the dragon pickaxe was released, the Game Guide entry about its special attack showed this same pickaxe model instead of the real model.
* The client is able to play without a local cache by streaming all the assets when needed. This will rely solely on your internet's speed for how reliable it may be.

==References==
{{Reflist}}
