## Genesis Plus GX ULTIMATE for Wii U — v1.2.0

### New
- Bilinear Filter: SHARP. A third value, besides OFF and ON. It scales the picture up by a whole number and then smooths it down, so the pixels keep the same size without blurring (issue [#8](https://github.com/cassiojsl/Genesis-Plus-GX-ULTIMATE-for-Wii-U/issues/8)). Like Gamma Correction and Scanlines, the option now shows a live window over the game, with the name of the filter.
- GamePad touch screen:
  - The pointer cursor is no longer drawn when the touch screen is used.
  - Holding a finger on the up/down arrows of a list scrolls it. The arrows are also easier to hit.
  - The keys of the bottom row can be touched: Back, the key on the right (acts on the selected option), Recent games, and, in the game browser, Device, Custom Cover and Use this folder.
- Sega 32X: a `.zip` whose first file is a `.32x` now opens in the 32X core.

### Changes
- Auto Crop now cuts only the borders around the game (Borders overscan, the blank column of the Master System, the Game Gear border). It no longer looks for black bars inside the picture, so it does not jump while playing, as it did in some stages of Ultimate Mortal Kombat 3 (issue [#9](https://github.com/cassiojsl/Genesis-Plus-GX-ULTIMATE-for-Wii-U/issues/9)). Black bars that a game draws itself are shown again. With Borders OFF it does nothing.
- A touch no longer selects the first option of a list by itself when the finger is lifted.
- A touch counts as a tap only when the finger is gone for two scans in a row. A touch that drops for one scan does not click what was under it.

### Install
Copy `genplus_wiiu.wuhb` to `sd:/wiiu/apps/` (Aroma required).
