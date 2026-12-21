## Genesis Plus GX ULTIMATE for Wii U — v1.4.0

Brings in versions 1.2.3 and 1.3.0 of Genesis Plus GX ULTIMATE for the Wii, and adds a fast-forward button. (#18, #19)

### New
- Sega CD 32X games (Mega CD 32X): discs that need the Sega CD and the 32X together, as `.cue`/`.bin`, `.iso` or `.chd`, emulated by PicoDrive. They need the Sega CD BIOS of the region, set in the System ROM Paths as for the other Sega CD games.
- 32X games over 4 MB.
- The Sega CD disc is read ahead in the background (also `.chd`), so a read from the SD card or USB drive no longer stops the game for a moment.
- Fast-forward: while playing, press the **right stick (R3)** on the GamePad or a Wii U Pro Controller, or **− and +** together on a Wii Remote or Classic Controller. Press it again to go back to normal speed. It works with VSYNC on or off. (The Wii version uses − + HOME, which on the Wii U opens the HOME Menu.)

### Fixes
- Games in `.zip` files load again, and zipped 32X games go to PicoDrive.

### Install
Copy `genplus_wiiu.wuhb` to `sd:/wiiu/apps/` (Aroma required).
