# RuneScape Authenticator

Bron: https://runescape.wiki/w/RuneScape_Authenticator (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37283003 · 2026-11-17
Categorieën: Jagex, Security

{{External|os}}
{{Historical article}}

The RuneScape Authenticator is an additional layer of protection that players can add to their RuneScape and Old School RuneScape accounts. It replaces the Jagex Account Guardian by using {{Wp|Time-based One-Time Password}} (TOTP), supported by two-factor authentication apps on both mobile devices and desktop computers.

==Setting up the authenticator==
To set up the RuneScape Authenticator, players must visit the Authenticator landing page (https://secure.runescape.com/m=totp-authenticator/landing). Jagex generates a secret key unique to each user and presents it as a QR code and as a 16-character string; these are used to add your RuneScape account to a two-factor authentication app (Jagex recommends Authy (https://authy.com) or Google Authenticator (https://support.google.com/accounts/answer/1066447) on its support pages). Once set up, players are prompted to enter a 6-digit time-based code whenever they log in to the game using an untrusted computer. Players can choose to trust the computers on which they play RuneScape for up to 30 days or choose to enter a code every time they wish to play. Jagex implements a 10-minute window (five minutes on either side of the actual time) to enter the correct code to allow for a possible lack of synchronisation between Jagex's server time and player devices.

Players can also choose to use the authenticator for their bank PIN instead of the fixed 4-digit PIN. Players who choose to stop using the authenticator as the bank PIN revert back to the last 4-digit PIN used.

==Disabling the authenticator==
To turn off the authenticator, click the "disable authenticator" link on the Authenticator landing page. Jagex will send an email containing a link to disable the authenticator to the email address registered to your account. It is highly encouraged that the email associated with the account also be secured with two-step authentication so that the RuneScape Authenticator cannot be easily removed.

==Update history==
{{UH|
* {{UL|type=patch|update=This Week In RuneScape: Scattershot Ninja Strike|date=17 January 2022}}
** Changed the 'Can't Log In?' messaging on the Authenticator pop up to 'Lost your Authenticator?' to avoid confusion. Selecting it will take you to the 'Disabling The Authenticator' support page.

* {{UL|type=coldfix|update=Patch Notes (19 March 2018)|date=19 March 2018}}
** Fixed an issue preventing an authenticator pin from being read when using Facebook or Google to log in. 

* {{UL|type=patch|update=Patch Notes (24 November 2014)|date=24 November 2014}}
** Players who have set up an authenticator as a bank PIN and subsequently disabled the authenticator can once again access their banks.

* {{UL|type=patch|update=Patch Notes (28 July 2014)|date=28 July 2014}}
** When logging in with Facebook or Google+ the Authenticator no longer requests that you re-enter the code when the remember for 30 days option is selected.

* {{UL|type=update|update=RuneScape Authenticator}}
** Added to game.
}}

==Trivia==
* On release, although the authenticator was stated to trust the computer for 30 days if selected, it only did so for 14 days. It now trusts the computer for the stated 30 days.
* The authenticator cannot be enabled without having a character name set.

==External links==
* Authenticator landing page on RuneScape.com (https://secure.runescape.com/m=totp-authenticator/landing)
* Help articles for RuneScape Authenticator in RuneScape Support (https://support.runescape.com/hc/en-gb/sections/201665785-Authenticator)

{{Account}}
