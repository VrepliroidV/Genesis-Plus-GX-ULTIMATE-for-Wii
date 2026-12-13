## Genesis Plus GX ULTIMATE for Wii U — v1.3.0

### New
- Menu in HD. The pictures of the menu (buttons, banners, backgrounds, discs) are now drawn from art made at twice the size and smoothed when scaled to 720p, so they are no longer jagged. The layout is the same.
- Live windows in Video Settings. As the Bilinear Filter and Scanlines windows, these options now open a window over the game picture, and the picture shows each value as it is changed:
  - NTSC Filter (OFF, COMPOSITE, S-VIDEO, RGB, MANUAL), and the five adjustments of MANUAL (Sharpness, Resolution, Artifacts, Color Bleed, Color Fringing).
  - Borders.
  - Auto Crop. It only cuts the borders around the game, so it needs Borders on to show something.
  Without a game loaded (and with a 32X game, for the NTSC Filter and Borders, which do not apply to it) the options change on each press, as before. While the NTSC Filter or Borders window is open, one frame of the game is run with the new value and the game goes back to where it was, so it does not advance.

### Fixes
- Per-Game settings: the settings of a game with Per-Game ON no longer pass to the next game you open. The next game starts with the global settings, unless it has its own. If a game that never had Per-Game kept a `.cfg` made by this bug, delete it. (#15)
- Recent games: the games of the USB drive are not in the list while ROM Load Device is SD only (they gave an error when started). They are back when USB, or SD + USB, is on.
- NTSC Filter: going from MANUAL to RGB, S-VIDEO or COMPOSITE now brings back the options after it (Borders, Aspect, Screen Position and the others) as it did when going to OFF.

### Install
Copy `genplus_wiiu.wuhb` to `sd:/wiiu/apps/` (Aroma required).
