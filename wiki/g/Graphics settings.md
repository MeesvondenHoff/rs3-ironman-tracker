# Graphics settings

Bron: https://runescape.wiki/w/Graphics_settings (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36971859 · 2026-03-18

{{otheruses|the settings interface|the general topic|Graphics}}

Graphics settings are a set of options that allow customisation of the display of RuneScape.

{{toc|right}}

==NXT and Mobile client==
===NXT Setup===
On the desktop NXT client, there are six graphics presets: "min", "low", "mid", "high", "ultra", and "ultra+", each increasing in graphical fidelity. Advanced settings can be individually customised; doing so turns on the "custom" option.

====Preset Table====
{| class="wikitable" style="text-align:center;"
! rowspan="2" | Setting
! colspan="6" | Preset
|-
! Min
! Low
! Mid
! High
! Ultra
! Ultra+
|-
! Brightness
| colspan="6" | Does not change
|-
! Remove Roofs
| colspan="6" | Does not change
|-
! Draw Distance
| colspan="2" | Low
| Medium
| High
| colspan="2" | Ultra
|-
! Shadow Quality
| N/A
| Low
| Medium
| High
| Ultra
| Ultra+
|-
! VSync
| colspan="6" | Does not change
|-
! Anti-Aliasing Mode
| colspan="2" | Off
| FXAA
| colspan="3" | MSAA
|-
! Anti-Aliasing Quality
| colspan="2" | N/A
| Low
| Medium
| colspan="2" | High
|-
! Water detail
| colspan="2" | Low
| Medium
| High
| Ultra
| Ultra+
|-
! Lighting Detail
| colspan="2" | Low
| Medium
| High
| colspan="2" | Ultra
|-
! Ambient Occlusion
| colspan="4" | Off
| HBAO
| HBAO Ultra+
|-
! Bloom
| colspan="2" | Off
| Low
| Medium
| colspan="2" | High
|-
! Textures
| Off
| colspan="5" | Compressed
|-
! Particle Quality
| Min
| Low
| Medium
| colspan="3" | High
|-
! Anisotropic Filtering
| colspan="2" | Off
| x2
| x4
| colspan="2" | x8
|-
! Volumetric Lighting
|N/A
| colspan="3" | Off
| High
| Ultra+
|-
! Foreground FPS
| colspan="6"  |Does not change
|-
! Background FPS
| colspan="6" | Does not change
|-
! Interface Scaling
| colspan="6" | Does not change
|-
! Game Render Scaling
| colspan="6" | Does not change
|-
! Default Player Models
| colspan="2" | Low
| Medium
| High
| colspan="2" | Ultra
|-
! Cursor Scale
| colspan="6" | Does not change
|-
! Shadows
| Off
| colspan="5" | On
|-
! Custom Cursors
| colspan="6" | Does not change
|-
! Loading Screens
| colspan="6" | Does not change
|-
! Ground Decoration
| Off
| colspan="5" | On
|-
! Terrain Blending
| colspan="6" | On
|-
! Depth of Field
| colspan="3" | N/A
| colspan="3" | On
|-
! Smooth Camera Fade
| colspan="2" | Off
| colspan="4" | On
|-
! Tree Canopy Fade
| colspan="2" | Off
| colspan="4" | On
|}

====Auto Setup====
Auto setup selects the best settings for a balance between visuals and performance based on the computer's hardware. Auto setup runs when starting the client for the first time and can be run again at any time by selecting the "re-run auto setup" button.

===Mobile Setup===

On the mobile client, there are two presets: "power save" and "balanced". The balanced preset functions the same as auto setup, selecting the optimal settings for the phone's hardware. Manually adjusting individual settings will tick "custom" box. Most settings excluding Game Brightness and Remove Roof are hidden unless "advanced options" is toggled on.

===Brightness===
Brightness controls the level of overall lighting and shade. On the NXT client it is adjusted with a slider. 

On the mobile client this setting is called Game Brightness which has the following settings:

* Darkest
* Dark
* Bright
* Brightest

===Remove Roofs===
Remove Roofs controls when roofs are hiden.

*None - Never hides roofs.
*Always - Always hides roofs regardless of location or camera.
*Selectively - Only hides roofs that lie between the camera and the player.
*All - Hides all roofs when any roof lies between the camera and the player.

===Draw Distance===
Draw Distance determines the distance objects and fog will render from the player. 

*Low - Desktop only
*Medium
*High
*Ultra - Desktop only

===Shadow Quality===
Shadow Quality controls the detail and render distance of object and scenery shadows. This option requires shadows to be turned on.

*Low
*Medium
*High
*Ultra

===VSync===
VSync (vertical synchronisation) eliminates {{wp|screen tearing}} by synchronising the frame rate with the monitor's refresh rate. This setting bypasses Foreground and Background FPS.

This setting is not present on mobile.

*Adaptive - VSync is only enabled when the frame rate is greater than or equal to the monitor's refresh rate. This is the recommended option.
*Off
*On  - VSync is always enabled.
*Half - Synchronises frame rate to half the monitor's refresh rate. Recommended for older laptops.
*Quarter - Synchronises frame rate to quarter the monitor's refresh rate. Recommended for non-gaming laptops.

===Anti-Aliasing Mode===
{{wp|Spatial_anti-aliasing|Anti-aliasing}} is used to remove aliasing (pixelated edges) when rendering objects. This option must not be off to adjust Anti-Aliasing Quality.

*Off
*FXAA - {{wp|Fast approximate anti-aliasing}}, lower quality but better performance.
*MSAA - {{wp|Multisample anti-aliasing}}, better quality but lower performance. There are some limitations to what this technique can anti-alias, such as objects with bloom or transparent textures.
*FXAA+MSAA - Combines both techniques, slightly blurrier but allows for anti-aliasing of objects with bloom.

===Anti-Aliasing Quality===
Anti-Aliasing Quality controls the level of detail of anti-aliasing. This option requires that Anti-Aliasing Mode is not set to off.

This setting is not present on mobile.

*Low
*Medium
*High
*Ultra

===Water detail===
The Water detail setting controls how detailed water is rendered.

*Low
*Medium - Adds a refraction effect.
*High - Adds reflections.
*Ultra - Adds a caustic effect. Desktop only.

===Lighting Detail===
Lighting Detail controls ambient lighting. There is no option to turn lighting "off".

*Low
*Medium - Desktop only.
*High
*Ultra - Desktop only.

===Ambient Occlusion===
{{wp|Ambient Occlusion}} controls shading of smaller and more intricate models with a greater specificity in detail. It can only be enabled on supported hardware.

*Off
*SSAO - {{wp|Screen space ambient occlusion}}, less accurate but better performance.
*HBAO - Horizon based ambient occlusion, more accurate but lower performance.

===Bloom===
Bloom is a lighting effect that controls additional brightness and impact of glowing effects. 

On mobile, this option is a toggle.

*Low
*Medium
*High

===Textures===
Controls the quality of textures. Enabling textures forces terrain blending on.

On mobile, this option is a toggle.

* Off
* Compressed
* Uncompressed

===Particle Quality===
Particle Quality controls the appearance of various particle effects.

* Min
* Low
* Medium
* High

===Anisotropic Filtering===
Anisotropic Filtering improves the appearance of textures, particularly terrain, when viewed from extreme angles and distances. 

*Off
*x2
*x4
*x8 - Desktop only.
*x16 - Desktop only.

===Volumetric Lighting===
Volumetric Lighting adds additional lighting effects such as {{wp|crepuscular rays}} and fog in the foreground. This option requires shadows to be turned on.

*Off - Not on mobile.
*Low -Not on mobile.
*Medium - Not on mobile.
*High - Not on mobile.
*Ultra - Not on mobile.

===Foreground and Background FPS===
Foreground FPS and Background FPS control the maximum frames per second that can be rendered when the game is the focused or unfocused window, respectively. These options can be set at intervals of five between 5 and 300 inclusive. Vsync bypasses this setting if it is set to a lower synchronisation rate.

On mobile, both of these are consolidated into a single setting called Frames Per Second and can be set to the following:

* 15
* 35
* 60

===Interface Scaling===
Interface Scaling affects the sizes of interfaces within the game window. This is useful for higher resolution monitors where the default interface size may appear very small. The values range from 100% to 300%, in varying increments of 10%, 15%, and 35%.

===Game Render Scaling===
Game Render Scaling affects the resolution that the 3D graphics are rendered at. The default is 100%, and a game render scaling value lower than 100% may improve performance at the cost of visual quality. Conversely, a value higher than 100% will provide smoother visuals at the cost of performance. The values range from 50% to 200%, in 10% increments.

===Default Player Models===
The Default Player Models setting controls how far the player characters appear in high detail in crowded areas.

* Low
* Medium
* High
* Ultra

Player models are replaced by a "ghostly" version of the waveworn garb for improved performance.

===Cursor Scale===
The Cursor Scale setting can be used to adjust the size of the cursor when the Custom Cursors setting is toggled on.
* 1x
* 2x
* 3x

By default, this is set to 2x, but has no effect as Custom Cursors is off by default.

===Shadows===
The shadows setting controls whether or not shadows appear. This setting controls NPC, player and scenery shadows. This option can be toggled off or on. This setting must be turned on to adjust Shadow Quality and Volumetric Lighting.

===Custom Cursors===
{{Main|Cursor}}
Turning this option on replaces the cursor with Custom Cursors when in game. This option can be toggled off or on.

This setting is not present on mobile.

===Loading Screens===
This setting controls whether or not loading screens appear when the game world hasn't fully loaded in. This option can be toggled off or on.

This setting is not present on mobile and as such loading screens cannot be turned off.

===Ground Decoration===
This setting controls whether or not ground decoration such as grass and rocks are shown. This option can be toggled off or on.

===Terrain Blending===
Terrain Blending determines whether or not textures on tiles can blend with other adjacent tiles for a more fluid appearance. Turning this option off forcibly disables textures.

===Depth of Field===
Depth of Field causes distant objects to be blurred. This option can be toggled off or on. Turning on this option requires draw distance to be set to high or ultra.

===Smooth Camera Fade===
Smooth Camera Fade causes objects that clip with the camera to be smoothed out. This option can be toggled off or on.

===Tree Canopy Fade===
Tree Canopy Fade determines how the tree canopies behave when the player character is hidden behind them. Turning the option on causes the canopies to fade out around the character. The more canopy there is between the canopy and the character, the greater the fading effect.

===FPS Display===
FPS Display is a mobile-only setting that toggles a window that displays FPS (frame per second) and other information in game. It is identical to the <kbd>displayfps</kbd> command being entered into the Developer console on the desktop client.

===Screen Sizing===
Screen Sizing affects the size of the game window.

This setting is not present on mobile.

*Windowed - Allows the game to take up the entirety of a resizable window.
*Fullscreen - Allows the game to take up the entirety of the monitor in a borderless, non-resizable window. Includes a dropdown to select the render resolution, the options of which are dependent on the monitor's resolution setting (examples for a 1920 {{x}} 1080 monitor are shown).
** The monitor's resolution (e.g. 1920 {{x}} 1080)
** 133.3% of the monitor's resolution width (e.g. 2560 {{x}} 1440)
** 50% of the monitor's resolution width (e.g. 960 {{x}} 540)

==Java client==
{{Deleted content|Java client|update=Game Update: Christmas 2019 & Daily Challenge Rework}}
===Manual Setup===
There are preset options called min, low, mid and high with increasing graphical fidelity for each of the changeable graphics settings. There is also the option for auto setup that tries to select optimal settings for your hardware. The following advanced settings can be manually customised and doing so changes the preset to "custom".

===Preset Table===
{| class="wikitable" style="text-align:center;"
! rowspan="2" |Setting
! colspan="4" |Preset
|-
! Min
!Low
!Mid
!High
|-
!Display Mode
| colspan="4" |Does not change
|-
!CPU usage
| colspan="4" |Maximum
|-
!Remove roofs
| colspan="2" |Always
| colspan="2" |Selectively
|-
!Idle animations
| colspan="2" |Few
| colspan="2" |Many
|-
!Scenery shadows
| colspan="2" |N/A
|Static
|Dynamic
|-
!Lighting detail
| colspan="2" |Low
| colspan="2" |High
|-
!Water detail
| colspan="2" |N/A
|Low
|High
|-
!Anti-aliasing
| colspan="4" |None
|-
!Particles
| colspan="2" |Low
|Medium
|High
|-
!Max screen size
| colspan="4" |Does not change
|-
!Brightness
| colspan="4" |Does not change
|-
!Ground decoration
| colspan="2" |Off
| colspan="2" |On
|-
!Flickering effects
| colspan="2" |Off
| colspan="2" |On
|-
!Character shadows
| colspan="2" |Off
| colspan="2" |On
|-
!Fog
| colspan="2" |Off
| colspan="2" |On
|-
!Custom cursors
| colspan="4" |Does not change
|-
!Ground blending
|Off
| colspan="3" |On
|-
!Textures
| colspan="2" |Off
| colspan="2" |On
|-
!Skyboxes
| colspan="2" |Off
| colspan="2" |On
|-
!Bloom
| colspan="4" |Off
|}

===Display mode===
Display mode chooses which API the client will use to render graphics:

*Direct-X
*OpenGL

===CPU usage===
CPU usage controls how much of your computer's resources the game can use. Despite the name, it appears that CPU usage refers to resources from the CPU and the graphics card.

*Very low
*Low
*Normal
*High
*Maximum

===Remove roofs===
This setting controls when roofs are removed.
*None - Never removes roofs regardless of location or camera.
*Always - Always removes roofs regardless of location or camera.
*Selectively - Only removes roofs that lie between the camera and the player.
*All - Removes all roofs when any roof lies between the camera and the player.

===Idle animations===
Idle animations are animations that play when characters are not performing an action. This setting controls how many players can have idle animations playing.

*Few
*Many
*All

===Scenery shadows===
Scenery shadows are shadows from non-character models. Scenery shadows require textures to be on.
*None - No piece of scenery will produce a shadow
*Static - Scenery will have shadows, but these shadows will be stationary
*Dynamic - Scenery will have shadows, and these shadows will change with the object

===Lighting detail===
Lighting detail controls ambient lighting. There is no option to turn lighting "off".

*Low
*High

===Water detail===
Water detail controls how realistic water appears. High water detail requires fog to be on. Proper display of high water detail also requires lighting detail to be high.

*Low
*High

===Anti-aliasing===
{{wp|Spatial_anti-aliasing|Anti-aliasing}} is used to remove aliasing (pixelated edges) when rendering objects. The Java client uses {{WP|Multisample anti-aliasing}}.

*None
*2x
*4x

===Particles===
Particles are extra fuzzy or small effects that are created without polygons or textures. This setting determines how many objects are allowed to generate particles.

===Max screen size===
Max screen size determines what resolution the game will be rendered for when using fixed mode. It has no effect on the other modes.

*Any - Changes the screen sizing mode to resizable
*800x600 - Changes the screen sizing mode to fixed
*1024x768 - Changes the screen sizing mode to fixed

===Brightness===
Brightness controls the level of overall lighting and shade. It is changed with a slider.

===Ground decoration===
This setting controls whether or not ground decoration such as grass and rocks are shown. This option can be switched either off or on.

===Flickering effects===
Flickering effects are fullscreen flashes that provide dramatic ambience to an area. An example of such an area is the Killerwatt plane. This option can be switched either off or on.

It is recommended that players who are prone to epileptic seizures play with flickering effects turned off.

===Character shadows===
Character shadows are shadows that appear under NPC and player models. This option can be switched either off or on.

===Fog===
A fog appears at the edge of the render distance to obscure unloaded objects.

===Custom cursors===
{{Main|Cursor}}
Custom cursors are mouseover cursors that are specific to certain actions. This option can be switched either off or on.

===Ground blending===
Ground blending determines whether or not textures on tiles can blend with other adjacent tiles for a more fluid appearance. This option can be switched either off or on. Turning this option off forcibly disables textures. 

===Textures===
Textures are extra skins that are placed over models to give an appearance that polygons or other graphics cannot. Textures requires ground blending to be on.

===Skyboxes===
{{Main|Skyboxes and filters}}
Skyboxes are backgrounds added to the main backdrop, behind the overworld. Skyboxes paste an image over the blank canvas background that creates a fuller ambience for the setting. While not all areas have specific images to add as a skybox, this setting also controls blending and sky colour, to an extent. This option can be switched either off or on.

===Bloom===
Bloom is a lighting graphics setting that controls additional brightness and impact of glowing effects. The effect was mentioned in the developer blog for RuneTek 5 as one of the additional graphical effects that will be possible in HD mode with the new engine. Bloom requires lighting detail to be high. This option can be switched either off or on.

==Graphical updates==
{{GU|subject=interface
|{{GUL|date=|update=|img=OptionsMain.png|name=Graphics settings interface}}
|{{GUL|date=|update=|img=Settings (Graphics) interface.png|name=Graphics settings interface}}
}}

==Update history==

{{UH|
* {{UL|type=update|update=Accessibility QoL & Premier Refresh - This Week In RuneScape|date=3 November 2025}}
** Cursor Scale setting added (and duplicated in the new Accessibility section).

* {{UL|type=|update=|date=Unknown}}
** "Mouse-over Entity Highlights" ("Entity highlights" on mobile) option moved to "Entity Highlight Mode" in the Accessibility Options.

* {{UL|type=patch|update=Housing of Parliament & Double XP- This Week In RuneScape|date=12 February 2024}}
** The scaling option now scales only interfaces for new players if the scaling options were changed before starting a new character.

* {{UL|type=patch|update=Ongoing Um-provements - This Week In RuneScape|date=29 August 2023}}
** Missing graphical options tooltips have been added.

* {{UL|type=patch|update=Mobile Lobby Updates & Raptor's Rampage Continues - This Week In RuneScape|date=16 January 2023}}
** All graphics settings now have a tooltip explaining what the options do.

* {{UL|type=patch|update=Halloween Is Here! - This Week In RuneScape|date=24 October 2022}}
** On mobile, the graphics settings interface has been re-organised.

* {{UL|type=patch|update='Accidental' Fletching & Firemaking Training - This Week In RuneScape|date=3 May 2022}}
** A graphics option has been added to show a default player model in crowded areas. This will improve performance in highly populated areas. The ultra setting always shows all player models as normal.

* {{UL|type=hidden|update=This Week In RuneScape: Skilling Week Begins|date=12 April 2021}}
** The uncompressed textures setting has been re-enabled.

* {{UL|type=patch|update=This Week In RuneScape: Yak To Basics and Ninja Strike 20!#Patch Notes|date=1 March 2021}}
** Fixed an issue that was causing the Draw Distance option in the Graphics Settings to appear twice.
** Note: This update includes a UI bug where by changing the advanced graphical settings of any feature can inadvertently change the settings of the feature before it in the list (ie. changing the settings for Lighting Detail will actually change the settings of the Water Detail). We're working to resolve this with a fix as soon as we can.
** Fixed an issue with the Graphics Options when running the auto-setup from the Character Creation screen.

* {{UL|type=patch|update=This Week In RuneScape - 12/10/20#Patch Notes|date=12 October 2020}}
** Interface scaling added.
*** Added functionality to allow UI scaling
*** Added functionality to support boosting or reducing the games' render scale.
*** Note: There is a known issue at high scale percentages where the 3D game world is also scaling, and when scaling down, there is a brief but noticeable graphical error. We'll be working to iron out these problems and add more features over the next few months.

* {{UL|type=patch|update=Patch Notes (6 July 2020)|date=6 July 2020}}
** Fixed an issue which resulted in Entity Highlights being enabled on log-in, despite being disabled in the previous log-in.

* {{UL|type=patch|update=Patch Notes (6 April 2020)|date=6 April 2020}}
** Four new options have been added to the Graphics Settings:
*** Depth of Field - Smooths the world view for scenery in the distance.
*** Smooth Camera Fade - This is an existing feature where the camera clips into scenery it smooths the edges. This is a new option will disable it - especially useful for content creators!
*** Tree Canopy Fade - Makes tree canopies and certain other surfaces transparent if they would otherwise obscure your character.
*** Entity Highlighting - Adds colour coded highlights and a pulse upon interaction with NPCs, objects and locations within the game world.
**** To support the new Object Highlighting feature the mobile Activity Tracker has a new "Highlight" button. This button serves as a toggle to highlight objects in close proximity to your character.

* {{UL|type=patch|update=Patch Notes (17 February 2020)|date=17 February 2020}}
** The uncompressed textures setting has been re-enabled.

* {{UL|type=patch|update=Patch Notes (25 November 2019)|date=25 November 2019}}
** The uncompressed texture setting has been temporarily disabled.

* {{UL|type=patch|update=Patch Notes (29 April 2019)|date=29 April 2019}}
** Re-enabled MSAA on mobile after it was previously temporarily disabled.

* {{UL|type=patch|update=Weekly update 26th of November|date=26 November 2018}} 
** Graphics options with dropdown boxes will now displaying correctly if the resolution dropdown is opened first.

* {{UL|type=patch|update=Patch Notes (4 June 2018)|date=4 June 2018}}
** The remove roofs graphics option will now include hiding the chandeliers within a slayer player-owned dungeon spawn area.

* {{UL|type=patch|update=Patch Notes (3 April 2018)|date=3 April 2018}}
** The Visualise option will now allow you to change your Skybox/Filter anywhere you like (except for Araxxor's cave).

* {{UL|type=patch|update=Patch Notes (16 October 2017)|date=16 October 2017}}
** Players can now define their maximum foreground and background FPS in the NXT client via the graphics settings interface.

* {{UL|type=nxt|update=Patch Notes (10 July 2017)|date=10 July 2017}}
** Fixed medium+ water and SSAO on compatibility mode.
** Certain particle physics should now work correctly.

* {{UL|type=nxt|update=Patch Notes (5 June 2017)|date=5 June 2017}}
** A new graphical feature: Volumetric lighting have been added to the game. Make your way to Menaphos to check them out!
** A new graphical feature: Caustic water effects have been added to the game. Turn water details to “Ultra” to enable.

* {{UL|type=nxt|update=Patch Notes (16 January 2017)|date=16 January 2017}}
** A spelling error on the NXT Graphics Setting tab has been fixed.

* {{UL|type=patch|update=Patch Notes (21 January 2014)|date=21 January 2014}}
** Some buildings in Varrock have been tweaked to make 'Remove Roof' work correctly.
** Fixed an issue with bloom on the water in an area in Nomad's Requiem.

* {{UL|type=patch|update=Patch Notes (13 August 2013)|date=13 August 2013}}
** The "Low", "Med", and "High" buttons now highlight correctly in the graphical options for the HTML5 client.

* {{UL|type=patch|update=Patch Notes (10 September 2013)|date=10 September 2013}}
** The 'Remove Roof' setting will now consistently be remembered correctly.

* {{UL|type=patch|update=Patch Notes (12 March 2013)|date=12 March 2013}}
** The game will now remember your preferred resolution for full screen mode across sessions.

* {{UL|type=patch|update=Patch Notes (4 March 2013)|date=4 March 2013}}
** Two tiles in the Slayer Tower now work correctly with “remove roof” on.

* {{UL|type=patch|update=Patch Notes (24 October 2012)|date=24 October 2012}}
** Entering the station from the Another Slice of HAM quest with bloom on no longer causes the screen to go bright white.
** Entering the final cutscene of the Path of Glouphrie quest no longer causes the screen to go white with bloom enabled. 
** The Kharidian Genie Cave should no longer cause a white screen if entered with bloom enabled.
** A picture in Falador Salon now shows the image with bloom turned on.

* {{UL|type=patch|update= Patch Notes (30 April 2012)|date=30 April 2012}}
** The graphics options screen now fully displays in the lobby.

* {{UL|type=patch|update=Patch Notes (24 November 2010)|date=24 November 2010}}
** The custom graphics option screen has been simplified by removing three options that didn’t contribute anything meaningful: Visible levels, Texture Detail and Ground Textures.

* {{UL|type=patch|update=Patch Notes (16 February 2010)|date=16 February 2010}}
** The detail options menu no longer offers textures if ground blending is disabled in Standard Detail.
}}

{{Mechanics}}
