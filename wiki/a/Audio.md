# Audio

Bron: https://runescape.wiki/w/Audio (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37237900 · 2026-11-12
Categorieën: Game info

{{Under Construction}}
Audio in RuneScape comprises in-game music, jingles and sound effects.

==Music==

Music tracks and jingles are {{wp|MIDI}} files stored in the games cache played by the client using the soundbank. 

The Music Player allows the player to hear and play music tracks, some music tracks are unlisted, typically used for cutscenes or remain unused. Jingles are normally shorter pieces that do not loop.

Below is a list of updates relating to music.

===May 2006 cache update===
On 26 May 2006, the cache was updated to store jingles separately from music tracks, this change caused every jingle's version number to be reset back to 1, leaving spaces in IDs where the music tracks are stored.

===March 2007 audio rework===
The music player was reworked on 6 March 2007. As part of this rework, all of the game's existing songs at the time were updated with the new soundbank.

With the initial release of the music player on 15 March 2004, music sounded significantly different to Old School RuneScape. The music player utilised the MIDI output device on a player's computer, which was dependent on the sound card. As such, music could sound different, or not at all depending on the computer hardware used. To address the inconsistency, the music player was rewritten in early 2007 to utilise a bank of instruments built into the game, which ensures music would sound the same regardless of the computer hardware.{{CiteNews|url=https://secure.runescape.com/m=news/the-feldip-hills-are-alive-with-the-sound-of-muuuusic|title=The Feldip Hills are alive with the sound of muuuusic!|newsdate=6 March 2007}} All music (456 listed, 732 in total) were updated to better reflect the new music player's sound. Old School RuneScape uses the music system derived from the audio rework.

The last music tracks released prior to the rework were Creature Cruelty, Magic Magic Magic, Mutant Medley, and Work Work Work, all as part of the Tower of Life quest on 19 February 2007. The first music track released after the rework was Zombiism, alongside The Great Brain Robbery on the same day of the music update.

Historical versions of songs hosted on the Old School RuneScape Wiki use the Microsoft GS Wavetable Synth for the MIDI device. This was bundled with the Microsoft Windows operating system and was a common way to experience music prior to the rework.

===February 2008 audio rework===
Like in march 2007. The soundbank would continually get updates, with Audio Week and Improved Edgeville Dungeon giving it another large overhaul.

The other soundbank updates are
====May 2008====
Trumpet and Trombone

====August 2008====

====15th of September 2008====
Tremolo Strings , Pizzicato Strings, String Ensemble 1, String Ensemble 2 (Slow Strings).

====29th of September 2008====

====October 2008====
Muted Trumpet, Bag pipe, Acoustic Grand Piano 2

====September 2009====

====November 2009====
Clarinet

====December 2009====

====October 2010====

Overdriven Guitar and Warped Pad
===32-bit audio update===
Like Old School RuneScape's 16-bit update in 2025, this raised the output bit depth for all audio, allowing more songs to use vocals and long ambient instruments.

===RuneScape 3===
With the release of RuneScape 3, all music in the game was converted from midi to audio files like sound effects. These conversions continued to be at 22kHz and introduced many errors.

Most original versions of tracks when reworked are not removed from the game files.

==Sound effects==
Sound effects are short pieces of audio used throughout the game. Effects were either generated with a custom synth, or stored as audio files.

===Technical===
In RuneScape 2, sound effects were in 8-{{wp|Audio bit depth|bit depth}} with a 22,050 Hz {{wp|sample rate}}, the bit depth caused a noticeable level of noise in all sound effects. As of Runetek 5 {{Fact|text=need to check}}, sounds were able to be normal audio files while the synthised ones were kept around until RuneScape 3. They were also updated with the 32-bit audio update.

Most sound effects are made with in-house Jagex software synth tool. Every synth is made up of up to 10 tones, each with their own synth/filter parameters. Each tone consists of up to 5 harmonic oscillators generating a waveform. Each oscillator's volume and pitch can be set relative to the base amplitude and frequency, and the phase can be controlled with a delay setting. The base frequency is determined using an envelope with a configurable minimum and maximum. The base amplitude is determined similarly. Both frequency and amplitude can be modulated by another wave, these waves are configured the same way as the base frequency/amplitude are. The final 2 envelopes on the main panel, labelled "gap on" and "gap off" are a bit different. These don't configure a wave that modulates the output, but instead turn the output on and off intermittently. This can be used for frequency synthesis, by choosing a square wave with a frequency of 0Hz a constant positive "voltage" can be generated for this purpose. Reverb can also be enabled, with a configurable delay and volume. Finally, each tone has an optional configurable filter.

===Area sound===
{{Redirect|Ambience|the music tracks|Ambience 2{{l/c}}, {{l/o}}Ambience 3{{l/c}}, and {{l/o}}Ambience 4}}
Area sounds are a subset of sound effects. They are akin to ambient noises and are not solely tied to character (player or non-player alike) actions. They may be additionally played from the environment and scenery objects. A notable example is the shimmering of magic tree. Area sounds were added on 27 September 2006.

==See also==

* Music
* Unlisted music tracks
* Jingles

==References==
{{reflist}}
