# Linux

Bron: https://runescape.wiki/w/Linux (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37231803 · 2026-11-07
Categorieën: Mechanics

{{External|os=Guide:Linux_game_installation_guide}}
This is a general guide for installing the official RuneScape NXT client on a Linux operating system. It currently expects BASH and a desktop environment compliant with the XDG Desktop Entry specification (most mainstream Linux distributions).

This guide will not cater to every set-up possible, but will hopefully help as a base for adaptation to other set-ups. Most of these notes are currently taken and adapted from a personal wiki page,{{CiteGeneral|url=https://wiki.realmofespionage.xyz/games:runescape_native|date=24 August 2023|title=games:runescape_native [RoE<nowiki>|</nowiki>Wiki]|archivedate=3 February 2024|archiveurl=https://reldo.runescape.wiki/i/105583}} in hopes of it being useful to others and without warranty or guarantee, so use at your own risk.

== Downloading the Jagex Launcher on Linux ==
The Jagex Launcher is available as a downloadable .appimage file from Jagex under https://osrs.runescape.com/download.

For the moment only Oldschool RuneScape using RuneLite is supported, with RuneScape support being added in the future.

While RuneScape support is missing, please refer to the methods below for more ways on installing RuneScape under Linux.

==Bolt launcher==

Bolt is a third party launcher for RuneScape and OldSchool RuneScape.

Bolt launcher can be installed via flatpak, AUR, nix or Terra (Fedora and derivatives). The launcher will handle downloading the selected game clients. {{Clear}}
Due to the launcher being served via flatpak, it can run on virtually any major distro despite not being listed in this guide (e.g. gentoo).

For more information see https://codeberg.org/Adamcake/Bolt

Bolt can be installed quickly by using the following repositories:

{| class="wikitable"
|-
| Arch Linux (AUR (https://aur.archlinux.org/packages/bolt-launcher)) || <code>yay -S bolt-launcher</code>
|-
| Flatpak (Flathub (https://flathub.org/en/apps/com.adamcake.Bolt))|| <code>flatpak install flathub com.adamcake.Bolt</code>
|-
| Nix (https://search.nixos.org/packages?channel=26.05&query=bolt%20launcher#show=bolt-launcher) ||Nix Shell: <code>nix-shell -p bolt-launcher</code>
NixOS Configuration: <code>pkgs.bolt-launcher</code>
|-
| Terra (https://terrapkg.com/) (Fedora and derivatives){{efn|External package repository, follow the instructions on the linked website to add it to your package manager.}}|| <code>sudo dnf install bolt-launcher</code>
|}
{{notelist}}
====Bolt specific troubleshooting====
* On Wayland+Nvidia system RuneScape may fail to use GPU, causing the game to be rendered on CPU with very poor performance. GPU usage can be forced with launch argument <code>/usr/bin/env MESA_LOADER_DRIVER_OVERRIDE=zink ZINK_DEBUG=flushsync %command%</code>. The launch argument can be set in by clicking the settings button to the left of your Jagex Username, navigating to the RS3 tab and inputting it on the bottom at "Launch command:".

* When using the AUR version of Bolt, the <code>openssl-1.1</code> dependency is marked as optional and wont be automatically installed with it. This specific package is required for the RuneScape client to run. To install it, run <code>yay -S openssl-1.1</code>. (Link (https://aur.archlinux.org/packages/openssl-1.1) to the AUR repo)

== Steam ==

=== Information ===

* Supports Jagex accounts on Linux.
* RuneScape can be played and installed on Linux with the Steam client.
* Requires Steam account and installation of Steam client.
* Requires linking Steam account to Jagex account.
* Easiest way to play Runescape on Steam Deck.

=== Set-up ===

* Install steam client from flat-hub or from distro repository if available.
* Start Steam and log in.
* Go to the steam store and install Runescape.
* Go to https://secure.runescape.com/m=sn-integration/account/linked-accounts and link Steam account to Jagex account.

=== RuneScape ===

* The Runescape Client can now be found under library.
* Start Runescape and start playing.

==Other resources==
===World ping===
* Create and execute <code>'/tmp/rs3-ping.sh'</code>:

<pre>nano ~/rs3-ping.sh && chmod +x ~/rs3-ping.sh && ~/rs3-ping.sh'</pre>

* With the following contents:

<pre>
#!/bin/bash

#The amount of times to ping to get the average ms
pings=1

worlds=()
for world in {1..141}; do
  if pingval=$(ping world${world}.runescape.com -c $pings 2>&1); then
    res=$(echo $pingval | grep 'min/avg/max' | cut -d '/' -f 6)
    val="World $world: $res"
    echo -e -n "\rFinished world: $val"
    worlds+="World $world: $res\n"
  fi
done

echo -e "\n${worlds[*]}" | sed -e "s/|/\n/g" | sort -k 3 -n | head -n 6
</pre>

* World ping latencies will be presented in the active Terminal window.
* World numbers in the Terminal directly correlate with their number on the in-game world select menu.

===GPU-specific environment variables===
====Information====
* Some of these environment variables contain unstable options that may improve performance at the cost of stability in rare cases.

====Generic====
* If you use open-source graphics drivers with a modern GPU and either don't require additional environment variables or are at all unsure:

<pre>
# Generic
export MESA_NO_ERROR='1'
export PULSE_LATENCY_MSEC='100'
export MESA_GLSL_CACHE_DIR=~/'Jagex'</pre>

* The <code>4.5FC</code> version can be increased if your Mesa stack and driver supports a higher OpenGL level.

====NVIDIA====
* If you use an NVIDIA graphics card in a typical single-GPU set-up along with their proprietary drivers:

<pre>
# Generic
export PULSE_LATENCY_MSEC='100'

# NVIDIA Proprietary
export __GL_SHADER_DISK_CACHE_PATH=~/'Jagex'
export __GL_THREADED_OPTIMIZATIONS='1'</pre>

=====Optimus=====
* If you use an NVIDIA graphics card in a laptop with a Hybrid/Optimus set-up and are using the NVIDIA proprietary drivers with PRIME Render Offload (https://download.nvidia.com/XFree86/Linux-x86_64/440.44/README/primerenderoffload.html):

<pre>
# Generic
export PULSE_LATENCY_MSEC='100'

# NVIDIA Proprietary
export __GL_SHADER_DISK_CACHE_PATH=~/'Jagex'
export __GL_THREADED_OPTIMIZATIONS='1'

# NVIDIA Proprietary Optimus
export __NV_PRIME_RENDER_OFFLOAD='1'
export __GLX_VENDOR_LIBRARY_NAME='nvidia'</pre>

====Modern AMD====
* If you use an AMD graphics card:

<pre>
# Generic
export MESA_NO_ERROR='1'
export PULSE_LATENCY_MSEC='100'
export MESA_GLSL_CACHE_DIR=~/'Jagex'

# Modern AMD Graphics
export NIR_VALIDATE='0'
export MESA_GL_VERSION_OVERRIDE='4.5FC'
export AMD_DEBUG='unsafemath,sisched,gisel,nir'

# Experimental for performance
export mesa_glthread=true</pre>

* <code>nir</code> may reduce or prevent random black-screen issues.
* If using a recent Mesa stack, using <code>nir</code> also allows OpenGL 4.6 compliance, and you can thus increase the <code>MESA_GL_VERSION_OVERRIDE</code> version to <code>4.6</code>.

====Old/unsupported====
* If you use an Intel graphics chip where RuneScape crashes on-startup or doesn't support OpenGL 2.0:

<pre>
# Generic
export PULSE_LATENCY_MSEC='100'
export MESA_GLSL_CACHE_DIR=~/'Jagex'

# Old Intel Graphics
export MESA_GLSL_VERSION_OVERRIDE='130'
export MESA_GL_VERSION_OVERRIDE='2.0'</pre>

==Troubleshooting==
===Ping isn't shown for worlds===
* This is presumably a bug with the NXT client on Linux.
* See the World ping section if you want to verify worlds with the lowest ping via a script.

===Can't open developer console===
* If using GNOME, the key combination to open the developer console is also bound by GNOME for another function. To unbind it:

<pre>gsettings set 'org.gnome.desktop.wm.keybindings' 'switch-group' "['disabled']"</pre>

* And to rebind it back to GNOME/reset it:

<pre>gsettings reset 'org.gnome.desktop.wm.keybindings' 'switch-group'</pre>

* See the Developer Console support page (https://support.runescape.com/hc/en-gb/articles/206595619-Developer-Console) for usage examples, and the related wiki page for more information

* If using a QWERTZ or similar keyboard with the required key being "^", it might be required to press Shift + ^ instead.

===Volume is lower than expected===
* If using PulseAudio, you can increase the volume of RuneScape beyond 100%.
* First, have nothing else playing audio, start the RuneScape client, and have it playing audio (can be the log-in screen music).
* Second, find the sink for the RuneScape client with the following command:

<pre>pactl list sink-inputs | grep '#'</pre>

* Third, set that sink to have higher than 100% volume (change <code>x</code> to the <code>Sink Input #</code> reported from the above command  followed by the increased volume percentage wanted):

<pre>pactl set-sink-input-volume 'x' '135%'</pre>

===Random black-screens===
* Sometimes, the in-game world on-screen will turn to black, and only the UI will be shown.
* This has been seen to happen at random on AMD GPUs (notably GCN/SI+ GPUs and not R600) using the open-source Mesa stack.
* Using <code>nir</code> with AMD GPUs seems to reduce the chance of the black-screens from occurring
* See the Modern AMD desktop launcher snippet to add this to your desktop launcher.
* It is not known why this occurs, and it's possible this was fixed in newer versions of the RuneScape client and/or Mesa stack.

===Client crashes without error when loading===
* This is likely because an unsupported graphics stack being used.
* Notably an issue when using pre-Sandybridge Intel graphics and likely other GPUs that don't advertise OpenGL 2.0 or 3.0
* A potential fix is to spoof the required OpenGL level of at least 2.0 and the minimal required GLSL version of 1.30 using two environment variables.
* The NXT client runs on graphics stacks with as low as OpenGL 2.0, but the <code>renderer</code> developer console command doesn't report any OpenGL extensions unless the version is 3.0.
* It is possible that this will cause unexpected crashes and rendering issues if your graphics stack does not actually support the required OpenGL extensions.
* This requires the open-source Mesa graphics stack.
* See the Old/unsupported desktop launcher snippet to add this to your desktop launcher.
* This can also occur if you're missing a required dependency. See the Direct launch section in order to launch the client through the Terminal, and observe any errors related to <code>.so</code> files.

<pre>MESA_GLSL_VERSION_OVERRIDE='130' MESA_GL_VERSION_OVERRIDE='3.0'</pre>

===Audio is glitchy or sounds odd===
* This can be an issue with PulseAudio.
* This may only happen for a short period of time when starting the client up, or it may continue on beyond the lobby for a longer period.
** Commands such as the following, which I've long used to fix the startup jittery/laggy audio issue for myself, may work for you:
 pactl list sinks  # note owner module
 pactl list modules  # note owner module's argument
 pactl unload-module 7  # Replace ‘7’ with the owner module ID, so we can re-load it with new parameter arguments.
 pactl load-module module-alsa-card device_id="0" name="pci-0000_00_1f.3" card_name="alsa_card.pci-0000_00_1f.3" namereg_fail=false tsched=no fixed_latency_range=yes ignore_dB=no deferred_volume=yes use_ucm=yes avoid_resampling=no card_properties="module-udev-detect.discovered=1"  # This is the original except that we reset tsched=no and fixed_latency_range=yes to the values opposite of the originals.
* Try adjusting the latency with the <code>PULSE_LATENCY_MSEC</code> environment variable, or removing it altogether.
* Check the PulseAudio/Troubleshooting page on Arch Wiki (https://wiki.archlinux.org/index.php/PulseAudio/Troubleshooting) for additional things you can try.

==References==
{{Reflist}}

==Additional resources==
* {{PlainCiteForum|author=HikariKnight|url=https://secure.runescape.com/m=forum/forums?409,410,916,65990459|archivedate=10 March 2020|archiveurl=https://reldo.runescape.wiki/i/104195|title=Community: Linux Support 2.0|forum=Community Led Technical Support |postdate=21 February 2018|notes=QFC: <code>409-410-916-65990459</code>|date=18:08, 10 March 2020 (UTC)}}
