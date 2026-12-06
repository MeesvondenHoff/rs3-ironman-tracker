# RuneTek

Bron: https://runescape.wiki/w/RuneTek (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292962 · 2026-11-24

{{External|os}}
{{Incomplete|More info about RuneTek 7}}

RuneTek is the game engine used for RuneScape. The latest version, RuneTek 7, was first released as a beta preview on 24 May 2013.

==Development==
===RuneTek 3 and RuneScape 2===
Development of the technology that became RuneTek 3 formed part of the development of RuneScape 2, Jagex's successor to RuneScape Classic. Rather than being a purely graphical update, RuneScape 2 was built around a substantially rewritten game engine.{{CiteGeneral |url=http://www.runescape.com/newengine2.html |title=New RuneScape Engine |archivedate=25 July 2003 |archiveurl=https://web.archive.org/web/20030725001033/http://www.runescape.com/newengine2.html|name=RS2engine}}

By June 2003, development had progressed across most of the engine's major systems. Andrew Gower reported that the new 3D engine and content-delivery system were approximately 95% complete, while player, location and NPC management systems were complete or nearing completion. The project also included new tools such as an animation tool and map editor.{{CiteNews |title=New RS Engine Progress |url=https://secure.runescape.com/m=news/new-rs-engine-progress |newsdate=16 June 2003|name=RS2progress}}

The new technology included systems for scripting, interfaces, combat, NPCs and inventory, while existing game content had to be converted to work with it. This included rebuilding the game's maps and quests for the new engine.{{NamedRef|RS2progress}}

RuneScape 2 entered beta testing in late 2003. During the beta, Jagex continued converting content and fixing issues, using player feedback to improve the game's responsiveness and performance.{{CiteNews |title=RS2 progress report |url=https://secure.runescape.com/m=news/rs2-progress-report |newsdate=31 January 2004}} RuneScape 2 was released on 29 March 2004, becoming the main version of the game while RuneScape Classic continued separately.{{CiteNews |title=RuneScape-2 launch plan B |url=https://secure.runescape.com/m=news/runescape-2-launch-plan-b |newsdate=2 February 2004}} RuneScape Classic's engine continued to receive updates independently until the game was permanently closed in 2018, which is why some of its version numbers overlap with those of RuneScape 2.

===RuneTek 4 and RuneScape High Detail===
The next major graphical development was RuneScape High Detail, which introduced a hardware-accelerated rendering mode to RuneScape. Jagex had considered hardware-rendered versions previously, but according to Andrew Gower, it was around 2006 that the team considered Java mature enough to support the approach. The project had been in development for approximately eighteen months when Jagex publicly documented it in 2008.{{CiteDevDiary|author=Jagex|url=http://www.runescape.com/kbase/view.ws?guid=dev_diary08a|title=A New Look RuneScape: Part 1|diarydate=16 June 2008|archiveurl=https://reldo.runescape.wiki/i/18013275|archivedate=29 May 2008|name=NewLook1}}

The project involved substantial changes to both the engine and the game's graphical assets. Jagex expanded the graphics team and overhauled textures, maps and characters for the new renderer, which used hardware acceleration through OpenGL. High Detail introduced features including detailed textures, improved ground and path blending, distance fog, sky colouring, dynamic shadows and improved lighting.{{NamedRef|NewLook1}}

The new renderer also required changes to the game's world representation. Water was made transparent, with visible underwater scenery requiring additional geometry beneath the existing world. Jagex also reworked character models and animations to take advantage of the new technology.{{CiteDevDiary|author=Jagex|url=https://secure.runescape.com/m=rswiki/en/DevBlog:Diary---A-New-Look-RuneScape---Part-2|title=A New Look RuneScape: Part 2|diarydate=16 June 2008|archiveurl=https://reldo.runescape.wiki/i/18050827|archivedate=20 June 2008|name=NewLook2}}

High Detail was previewed publicly in May 2008 before entering members-only beta on 1 July 2008. It was released to all players on 14 July 2008, with resizable-window support following on 5 August 2008.

The High Detail renderer is retrospectively identified as RuneTek 4. Standard Detail continued to use the older RuneTek 3 renderer, so the game had two separate rendering systems until both were unified in RuneTek 5.{{CiteDevBlog |author=Mod Chris E |url=http://services.runescape.com/m=devblog/view_post.ws?post_id=27 |title=RuneTek 5 |blogdate=26 August 2009|archivedate=15 July 2011|archiveurl=https://reldo.runescape.wiki/i/10577375|name=RT5Blog}}

===RuneTek 5===
Development of RuneTek 5 began in early 2009 as a major rebuild of Jagex's graphics engine. By August 2009, the Engine Development Team consisted of six developers, including Andrew Gower, with two developers having spent approximately eight months rebuilding the graphics engine from the ground up under Gower's direction. The new engine was designed around a cross-platform architecture, allowing Jagex to target different graphics APIs and platforms without maintaining a separate rendering engine for each one.{{NamedRef|RT5Blog}}

RuneTek 5 replaced the previous arrangement of two rendering systems with a single engine capable of supporting both Standard Detail and High Detail and, eventually, additional platforms such as {{WP|DirectX}}, {{WP|OpenGL}} and consoles. As part of the transition, Jagex substantially rewrote both existing rendering implementations to work with the new architecture. Mod Chris E reported approximately 40,000 lines of new or improved code, excluding changes required in the RuneScape game engine and changes made by the Content Development Team to support the new graphics features. The content teams also had to update existing content where necessary, such as maps, although the new architecture reduced the amount of engine-level work that had to be duplicated between rendering systems.{{NamedRef|RT5Blog}}

One of the most visible changes was the overhaul of Standard Detail. RuneTek 5 introduced fullscreen and resizable-window support for Standard Detail, along with optional features such as distance fogging, sky colour, ground and path blending, smoothing and underwater visibility. These features could be enabled or disabled individually because of their performance cost. The High Detail renderer also received improvements, including enhanced minimap rendering and additional shadows across world levels where supported by the user's hardware.{{NamedRef|RT5Blog}}

The new engine also contained support for graphical features that were not initially used by existing game content. These included skyboxes, particle effects, bloom lighting and water reflections. Mod Chris E explained that these capabilities would become useful as the content teams began incorporating them into new and updated areas, rather than all appearing immediately with the RuneTek 5 release.{{NamedRef|RT5Blog}}

The architecture also changed the way the engine team implemented rendering features. Previously, the abstraction between RuneTek and the game's content sat above the individual rendering cores. With RuneTek 5, that abstraction was moved lower, allowing the engine team to implement a feature once rather than separately for each rendering core. This was one of the principal architectural benefits of the rewrite and made future rendering backends easier to support.{{NamedRef|RT5Blog}}

The development of RuneTek 5 was also influenced by technology being developed for MechScape. Mod Chris E stated that some of the improvements made during that project had subsequently benefited RuneScape. Development of RuneTek 5 continued after the initial release, including work on a DirectX implementation and further graphical features.{{NamedRef|RT5Blog}}

RuneTek 5 was released in early September 2009. The update also resolved a number of longstanding client issues, including the mis-click problem affecting the Grand Exchange. In a September 2009 Q&A, Andrew Gower explained that the new engine had been heavily rewritten to make RuneScape more platform-independent and easier to port to other platforms.{{CiteDevBlog |author=Andrew Gower |url=http://services.runescape.com/m=devblog/view_post.ws?post_id=29&project_id=14 |title=Andrew Gower's Answers |blogdate=3 September 2009|archivedate=26 October 2009|archiveurl=https://reldo.runescape.wiki/i/10577389}}

===Later RuneTek development===
RuneTek development continued beyond RuneTek 5 and was not limited to RuneScape. A subsequent version, RuneTek 6, was used in Jagex's development of Transformers Universe; it is not known to have been used by RuneScape.{{CiteGeneral|url=http://www.zybez.net/news/1841/what_we_know_about_transformers_universe/|title=What we know about Transformers Universe - Zybez News - Zybez Runescape|author=w13|publisher=Zybez Runescape|archiveurl=https://reldo.runescape.wiki/i/8500733|archivedate=9 December 2012}} At the same time, Jagex continued work on new client and rendering technology for RuneScape.

In December 2010, Jagex released a RuneScape trailer showing substantially improved graphics. Shortly afterwards, Mod Valkyrie confirmed that the trailer had been produced using a new game engine that Jagex was developing. She also stated that the new engine was still some way from completion.{{CiteGeneral |author=RuneScape Svenska |url=http://www.facebook.com/#!/RuneScape.Svenska/posts/178954565465251 |title=Ny trailer för RuneScape. |blogdate=22 December 2010 |lost=yes}}

This development eventually led to RuneTek 7, which was associated with the HTML5 client. The new technology was publicly demonstrated during 2013, including through the RuneScape Bestiary and the HTML5 client beta. The beta opened to a select group of players on 17 April 2013, initially under a non-disclosure agreement that was lifted shortly afterwards, and already showed improvements such as a longer render distance. It was later opened more widely as a beta preview on 24 May 2013. Unlike earlier versions, RuneTek 7 did not immediately replace its predecessor: the Java client continued to use RuneTek 5 alongside the HTML5 client.

The HTML5 technology formed part of the technical changes introduced alongside RuneScape 3. However, the HTML5 client was later discontinued because of performance and compatibility limitations, and Jagex moved its desktop client development towards NXT, which became the main RuneScape client in 2016. In NXT, RuneTek 7 handles the graphics, while the game logic is still based on RuneTek 5.

==Architecture and development model==
RuneTek's version numbers represent major generations of Jagex's game engine technology rather than simple yearly releases. Different versions can overlap in development or be used by different Jagex projects. RuneTek 5, for example, was designed to unify RuneScape's Standard Detail and High Detail rendering systems, while RuneTek 6 was used by Transformers Universe during the period in which Jagex was developing the technology that would become RuneTek 7.

The distinction between the engine and the game's content is also important when describing RuneTek's development. Changes to the engine can provide new capabilities without immediately changing the appearance or behaviour of existing content. As Mod Chris E explained during the development of RuneTek 5, features such as particle effects, bloom lighting and water reflections could be implemented by the engine before the Content Development Team began using them in game content. Consequently, a new RuneTek version does not necessarily mean that all of its capabilities become immediately visible throughout RuneScape.{{NamedRef|RT5Blog}}

Jagex's modern development practices make a similar distinction between the engine, client and server. RuneTek has its own code repository and separate release cycle, meaning that engine updates can be released independently of client and server updates.{{CiteNews|url=https://secure.runescape.com/m=news/tektalk---understanding-engine-updates |title=TekTalk - Understanding Engine Updates |newsdate=10 September 2026|name=TekTalk}}

Because RuneTek operates at a lower level than the game client, engine updates generally undergo more extensive testing and are released less frequently. They can affect the game's fundamental systems and can behave differently depending on the player's hardware. Jagex also has to test RuneTek changes against both RuneScape and Old School RuneScape, which share the engine.{{NamedRef|TekTalk}}

The role of RuneTek has also expanded beyond rendering. While graphics remain an important part of the engine, modern engine updates can affect fundamental systems such as pathfinding, animation, object rendering, performance and other aspects of how the game operates. For example, RuneTek version 950 introduced changes to Vulkan rendering, Player-Owned House rendering and object batching, as well as changes to player pathfinding and combat behaviour.{{NamedRef|TekTalk}}

As a result, RuneTek should not be understood simply as RuneScape's graphics renderer. It is the underlying game engine that provides the systems and capabilities on which the game's client and content depend. Its development has evolved from the platform-independent rendering architecture introduced with RuneTek 5 into a broader engine technology that continues to receive independent updates.

==History==
{| class="wikitable"
! RuneTek version
! Date
! Revision no.
! Major milestone
|-
| RuneTek 1
| 1998–2000
| {{NA}}
| DeviousMUD
|-
| RuneTek 2
| 2000–2003{{Refn|group=notes|The RuneTek 2 engine was used by RuneScape Classic until it was shut down in 2018.}}
| 1-235{{Refn|group=notes|RuneScape Classic's version numbers continued separately after RuneScape 2 was released, reaching 235 when the game was shut down in 2018. As a result, some RuneScape 2 builds share a version number with a RuneScape Classic client.}}
| RuneScape Classic
|-
| RuneTek 3
| 2003–2008{{Refn|group=notes|While the RuneTek 3 engine is no longer used by RuneScape, it is still used by Old School RuneScape.}}
| 186-500{{Refn|group=notes|The RuneScape 2 beta began on 1 December 2003, before build 186 (5 December 2003), the earliest known build. RuneScape 2 was officially released on 29 March 2004, on a build between 205 and 215.}}
| RuneScape 2
|-
| RuneTek 4
| 2008–2009
| 501-554{{Refn|group=notes|Build 501 was released on 1 July 2008, the same day as RuneScape HD, and is the first build with a High Detail client.}}
|RuneScape High Detail
|-
| RuneTek 5
| 2009–present
| 555+{{Refn|group=notes|RuneTek 5 is still used for the game logic of the current RuneScape client, while RuneTek 7 handles its graphics.}}
| {{UD|RuneTek 5 Game Engine}}{{Refn|group=notes|This update brought RuneScape SD and HD into a single engine.}}
|-
| RuneTek 6
| 2011-2013
| {{NA}}
| Transformers Universe
|-
| RuneTek 7
| 2013–present
| 754–759+{{Refn|group=notes|RuneTek 7 was first released with the closed beta of the HTML5 client on 17 April 2013, when the game was on a build between 754 and 759. The Java client continued to use RuneTek 5.}}
| RuneScape HTML5 client
|-
|}
{{Reflist|group=notes}}

==Gallery==
<div align="center"></div>

==Update history==
{{UH|
* {{UL|type=patch|update=A fresh face in Gielinor|date=8 June 2026}}
** Fixed an issue that could result in the game freezing momentarily when loading into a new area.
** Fixed texture rendering issues reported on Macs using Intel integrated chips.

* {{UL|type=warmfix|update=|date=5 June 2026}}
** Deployed an engine update to resolve the freezing stuttering issues.

* {{UL|type=patch|update=Graphical Rendering, Boss Rates & More!|date=26 May 2026}}
** Engine support for the Player Avatar Refresh.
** Improved rendering and environment map handling to improve material appearance when using roughness and metalness maps, reducing excessive reflectivity and plastic-like surface artefacts.
** Added Tri-planar mapping support for terrain materials to reduce texture stretching at extreme elevations.
** Added support for 16KB page files on Android.
** General improvements to LOD, including memory usage and shadow quality.
** Fixed a graphical bug where point light shadows were not displayed correctly.
** Fixed a sporadic issue with textures not loading for some models.
** Fixed an issue causing audio effects to be delayed in some situations.
** Fixed an issue where water can appear in patches at a distance.

* {{UL|type=patch|update=Havenhythe Out Now|date=23 March 2026}}
** Engine support for Havenhythe.
** Fixed water rendering issues across large bodies of water.
** Improved rendering of far away objects.
** Improved mouse pointer accuracy for thinner game objects.

* {{UL|type=patch|update=UI Tweaks & World Repairs|date=27 January 2026}}
** To improve performance, we have disabled smoke appearing from chimneys on houses in the newly updated areas, as well as reduced some other particles effects.
** Reduced the texture resolution of some assets in newly updated areas to help improve performance.
** Fixed a crash that could occur on some AMD Card / Drivers when launching RuneScape on Steam.

* {{UL|type=patch|update=April Comes Early - This Week in RuneScape|date=31 March 2025}}
** Fixed an issue affecting players with AMD Ryzen 7 6800HS CPUs.
** Fixed an issue that could cause a crash when walking between areas.
** Fixed an issue where entity highlighting outlines appeared blurry.
** Fixed an issue with items missing outlines/drop shadows in the inventory and other equipment interfaces.
** Fixed an issue where some effect animations interrupted other animations.
** Fixed an issue that caused some message boxes to have a corrupted border.

* {{UL|type=patch|update=Gate of Elidinis Drop Rates - This Week In RuneScape|date=21 October 2024}}
** Engine support for upcoming Group Ironman game mode.
** Added memory optimisations focused around animation heavy areas.
** Improved animation system to reduce memory usage in newer areas.

* {{UL|type=patch|update=Gate of Elidinis Launch Week - This Week In RuneScape|date=23 September 2024}}
** Fixed a very rare issue that could cause a particular world to crash.
** Fixed an issue where particle effects could flicker or appear in incorrect positions in some situations.
** Fixed an issue where the Poison Wastes Divination rift could become unresponsive.
** Fixed artefacts occurring within refractions.
** Fixed an issue where some models rendered as solid light-blue.
** Fixed an issue where the application console appears when opening the in-game console on Windows.
** Removed some unused chat functionality in the lobby.
** Engine support for future cursor size changes.

* {{UL|type=patch|update=August Patch Week - This Week In RuneScape|date=27 August 2024}}
** Fixed a Android crash when closing the client.
** Fixed an issue resulting in particle effects turning off after death.
** Fixed an issue where some models would flicker and disappear in UI elements.
** Fixed an issue where a small number of achievements (like 'The Researcher VII') would report the incorrect status.
** Fixed an issue resulting in incorrect and missing visuals for some particle effects depending on player rotation or position.
** Improved the visual stability of water.
** Improved VFX performance.

* {{UL|type=patch|update=Birthday Bonanza & Vorkath Updates- This Week In RuneScape|date=8 January 2024}}
** Fixed a crash that could occur on launch when using multi-monitor setups.
** Fixed an issue where radial entity highlights were more transparent the closer they were to the player.
** Fixed flickering player highlights that occurred when using "ALWAYS" as their visibility mode.
** Fixed a rare geometry flicker when rotating the camera.
** Fixed an issue with billboards and animated models.
** Fixed an issue where some objects were not receiving outlines when entity highlighting is enabled.
** Fixed visual flickering when using Intel integrated graphic cards.
** Fixed 4k native rendering not working and blurry interface at scales below 100% on Windows 8.1 or older, and in some rare cases on Windows 10/11.
** Improved loading performance on certain iOS devices such as A10X-based devices.
** Improved UI readability when either using 70 to 100% interface scaling or when resizing the window manually.
** Improved graphic stability.
** Increased the distance at which radial entity highlights are visible.
** Optimised the volumetric scattering effect.

* {{UL|type=patch|update=SteelSeries & Patch Week - This Week in RuneScape|date=24 April 2023}}
** Fixed an issue making some animations unlit.
** Improved the visual quality of water effects.
** Improved legacy particle system expiration behaviour.
** Adjusted NPC pathfinding.
** Removed support for ChromeOS.

* {{UL|type=patch|update=New Foundations & DXP! - This Week In RuneScape|date=13 February 2023}}
** Fixed a crash that could occur when rendering animations.
** Fixed a crash that could occur when minimising the client on various AMD GPUs.
** Fixed an issue preventing locations like farming patches from appearing correctly on login.
** Fixed an issue causing particles not to render in some interfaces.

* {{UL|type=patch|update=This Week In RuneScape: RuneScape on Mobile & Ninja Strike 22!|date=14 June 2021}}
** Fixed an issue causing some areas to render overly dark or pitch black.
** Action bar icons will now update properly when removing abilities or switching between pages.
** The empty spaces in sliding block puzzles will now appear correctly.
** Fixed a rare crash when placing walk markers.
** Fixed a crash occurring on Snapdragon 865 devices.
** Fixed a number of issues with on-screen keyboard input on iOS devices.
** Item stack counts will now appear on Samsung Galaxy S20, S21 and Note 20.
** Players on Intel GPUs will no longer see black or invisible textures in compatibility mode.
** RuneScape is now only available on iOS versions 14.0 and above.
** Improved point light brightness on mobile devices.
** Improved the speed of cache validation.
** Added contextual keyboards and auto-correction on keyboards for iOS.

* {{UL|type=patch|update=Patch Notes (24 February 2020)|date=24 February 2020}}
** Fixed a client crash that was caused by equipping specific uncharged augmented gear.

* {{UL|type=patch|update=Patch Notes (3 February 2020)|date=3 February 2020}}
** Resolved an issue preventing the client from launching on some Intel HD Integrated Graphics.
** Fixed an issue preventing the launcher installer from working on older versions of OSX.

* {{UL|type=patch|update=Patch Notes (4 March 2019)|date=4 March 2019}}
** Fixed a potential cause of crashes or incorrect rendering on Linux
** Resizing the game window should no longer cause the game to crash
** Added multi-threaded shader compilation system for modern GPUs/drivers, which should reduce stutter when playing
** Fixed UV animation bug on mobile causing them not to function correctly.
** Fixed bug with HBAO causing visual artefacts to appear in the game world
** Minimap should now show things like rugs, the floor at the GE, etc., and should not show ground decor (sometimes visible as speckles on the current minimap)
** Fixed a bug with SSAO causing it to not work on the Samsung S6.
** Fixed a bug with the minimenu closing when opping NPCs in instances
** Display names in clan channels are ordered alphabetically, regardless of case.

* {{UL|type=patch|update=Patch Notes (16 May 2016)|date=16 May 2016}}
** A potential cause of heap corruption crashes has been fixed.
** An issue where the client would open many tabs in your browser when an error forced it to close has been fixed.
** Water distortion formerly seen at the edges of foreground objects at certain camera angles has been fixed.

* {{UL|type=patch|update=Patch Notes (16 March 2015)|date=16 March 2015}}
** DirectX mode now works correctly when using Java 1.8u40.
** An issue causing skyboxes to not render correctly in DirectX mode has been fixed.

* {{UL|type=patch|update=Patch Notes (2 February 2015)|date=2 February 2015}}
** Entering a bank PIN into the Companion App should no longer take you to the bank instead of the page you were trying to access.

* {{UL|type=ninja|update=Patch Notes (26 January 2015)|date=26 January 2015}}
** World map links to other maps no longer get blocked in HTML5.

* {{UL|type=patch|update=Patch Notes (8 December 2014)|date=8 December 2014}}
** The snow effect in the console has been re-enabled.
** An issue with bloom in OpenGL being offset when using a resized game view has been fixed.
** An animation movement issue in HTML5 has been fixed.

* {{UL|type=patch|update=Patch_Notes_(29 September 2014)|date=29 September 2014}}
** Support has been added for the new ironman feature.
** Several server performance optimisations have been made so that some code now runs up to 8.5 times faster.

* {{UL|type=patch|update=Patch Notes (8 September 2014)|date=8 September 2014}}
** The trigger order when players in groups log out has been changed.
** A number of smaller optimisations have been made.
** Fix to the camera during certain cutscenes in HTML5.
** Attempting to hop to a HTML5 world you shouldn’t be able to log into should no longer cause the game area to not show when returned to the original.
** Opening and closing the HTML5 world map no longer causes the game area to revert to older states (doors being open but looking like they are closed etc).

* {{UL|type=patch|update=Patch Notes (26 August 2014)|date=26 August 2014}}
** A fix has been applied to stop players from being able to cause client disconnects via their pets.
** A couple of small performance improvements have been made.
** A fix to the interface scripts that were causing a client crash has been implemented.
** A change to the text cursor has been made to prevent it not being able to go to the start or end of a line in certain circumstances.
** An error with the HTML5 camera that was spamming errors has been fixed.
** Recolouring items from Solomon’s General Store now works correctly in HTML5.

* {{UL|type=patch|update=Patch Notes (18 August 2014)|date=18 August 2014}}
** A fix has been applied to correct the overly large vegetables that have been growing for some players.

* {{UL|type=patch|update=Patch_Notes_(28_July_2014)|date=28 July 2014}}
** When logging in with Facebook or Google+ the Authenticator no longer requests that you re-enter the code when the remember for 30 days option is selected.
** Some changes have been made to enable Twitch TV integration.
** The lobby will now calculate load correctly.

* {{UL|type=patch|update=Patch_Notes_(14_July_2014)|date=14 July 2014}}
** A lighting effect in DirectX has been brightened. Please send a bug report for any areas that appear too bright.
** Some tweaks have been made to the engine for Legacy mode.

* {{UL|type=patch|update=Patch Notes (9 June 2014)|date=9 June 2014}}
** The game can now run on a wider range of devices thanks to a change to feature recognition.
** Resizing the 3D game window should no longer cause other interface parts to disappear or cause camera issues (most noticeably zooming in to the character).
** NPC’s hunting for objects closer to them should no longer ignore objects that have been on the ground longer than other objects.

* {{UL|type=patch|update=Patch_Notes_(27 May 2014)|date=27 May 2014}}
** A fix has been applied for the black areas on the minimap that usually appear after a new map loads.

* {{UL|type=patch|update=Patch Notes (14 April 2014)|date=14 April 2014}}
** The maximum actions that can be performed by the client in one cycle has been changed from 6 to 9.

* {{UL|type=patch|update=Patch Notes (31 March 2014)|date=31 March 2014}}
** An improved hitmark system has been implemented in advance of future combat updates.
** A number of issues with avatars in the RuneScape Companion web app have been fixed.

* {{UL|type=patch|update=Patch Notes (10 March 2014)|date=10 March 2014}}
** A fix has been applied to correct a rare crash when entering DirectX mode.
** Several new features and fixes have been applied to enable the world map changes.
** A potential fix for the screen freezing issues has been implemented.

* {{UL|type=patch|update=Patch Notes (7 October 2009)|date=7 October 2009}}
** Rewritten several pieces of code to conform to newer methods and standards.

* {{UL|type=patch|update=Patch Notes (9 September 2009)|date=9 September 2009}}
** Users experiencing high CPU usage since the RuneTek 5 update will hopefully see this has dropped to previous levels.
}}

==Trivia==
*On the RuneTek 5 images, one can see a blurred out spot which is the Objective system arrow. This image was released before the Objective system update. The text in the chatbox reads: "A starting arrow has been added to your world map", indicative of the existence of the Objective system during the release of this blog.
*The updated log out button was also visible in these screenshots before Runetek 5's release.

==References==
{{Reflist}}
{{Mechanics}}
