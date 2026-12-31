# Minecraft Text Generator · TabGlyph

Make a pixel title for a Minecraft Java server header. Type a name, pick a gradient and export a transparent PNG or a bitmap font asset.

**[Download ZIP](https://github.com/vbqu/minecraft-text-generator/archive/refs/heads/main.zip)** · [Example PNG](DiamondFFA.png) · by [vbqu](https://github.com/vbqu)

![DiamondFFA in a custom blue pixel alphabet](DiamondFFA.png)

## Start here

Extract the entire ZIP and open **index.html** in a recent Chromium browser. Keep **fflate.js** beside it. Try Diamond, Amethyst, Molten gold, Emerald or Frost, or pick your own colors. Adjust depth, spacing, bold strokes, outline and highlights. The preview background never appears in the PNG.

![TabGlyph with the Diamond palette](preview.png)

## Put a title in the player list

A PNG alone cannot be pasted into a text field. For a Java server with a resource pack and a configurable player list header, the **Export assets ZIP** button prepares a font overlay.

1. Back up your pack. Unzip the overlay separately. It contains assets only. Keep the existing pack metadata for your game version.
2. Copy the texture under `assets/tabglyph/textures/font/title.png` into your pack.
3. Add the provider from `assets/minecraft/font/default.json` to the front of your existing providers array, or copy that JSON if the file is absent. Check that the private-use character U+E001 and texture path are free. **Do not overwrite an existing font file.**
4. Distribute the updated pack to your players. Use **Copy glyph** or the character inside **glyph.txt** in a UTF-8 header that uses the default font. Use white text and turn off extra formatting.
5. Check positioning with your client and server plugin. To change the vertical position, adjust the provider's ascent within the limits of your client.

The asset uses the original pixel grid. The scale slider only changes standalone PNG resolution. One export defines one title. For multiple titles, assign distinct texture paths and characters in your pack.

The hand-drawn alphabet covers Latin letters, digits, common punctuation and Czech accents. Titles are limited to 32 UTF-16 code units. The overlay supports up to 256 pixels of unscaled width. The export structure is tested offline. In-game rendering and plugin compatibility have not been verified.

Independent community tool. No Minecraft fonts or textures are bundled. Not affiliated with Mojang or Microsoft.

## Optional Windows setup

Run **Install.cmd** after extracting. This copies the app into `%LOCALAPPDATA%\Programs\TabGlyph` and adds **TabGlyph.cmd** to the Start menu. Remove that folder and the launcher under `%APPDATA%\Microsoft\Windows\Start Menu\Programs` to uninstall. The installer has not been tested on Windows.

## Development

Edit **index.html** directly. No build step, network requests or accounts. ZIP export uses [fflate 0.8.2](https://github.com/101arrowz/fflate) ([license](LICENSE-fflate)). Project code is [MIT](LICENSE).

Run the offline Chromium checks with Python 3.10+.

```sh
python -m pip install playwright pillow
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the README preview or `CHROMIUM` to select an installed executable.
