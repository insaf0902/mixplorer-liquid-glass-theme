# Liquid Glass: themes for MiXplorer

Light, dark and AMOLED themes that match the Liquid Glass Telegram themes: the same colours,
the same glass-drop wallpaper (built into the theme), see-through tab and bottom bars,
rounded pop-ups, and 49 glass icons for folders, file types and the side drawer.

| Theme | File |
|---|---|
| Light | `LiquidGlassLight.mit` |
| Dark | `LiquidGlassDark.mit` |
| AMOLED (true black) | `LiquidGlassAMOLED.mit` |

The pictures in `previews/` are mock-ups drawn from the theme files, not captures of the app.

![Light](previews/light.png)
![Dark](previews/dark.png)
![AMOLED](previews/amoled.png)

## Install
1. Copy a `.mit` file to your phone. If it arrives as `.mit.zip`, rename it to `.mit`.
2. Tap it in MiXplorer and choose **Import**, then restart MiXplorer if anything looks half-changed.

**No glass drops?** A MiXplorer *skin* (Settings > Skins) overrides the theme's colours, and any
page colour hides the wallpaper. Switch back to the theme's own skin.

## Good to know
- MiXplorer has no live blur, so the bars are see-through rather than frosted.
- The wallpaper is made for portrait and stretches in landscape.
- The Markdown viewer keeps a light page in Dark and AMOLED.
- Written against MiXplorer 6.72.3.

## Rebuild
`pip install pillow numpy`, plus Node with Playwright. Edit `THEMES` in `build_theme.py`, then:

    python3 build_theme.py
    python3 make_previews.py && node shot.js previews

Do not add `bg_page`, `bg_bar_main` or `bg_bar_action` colours: MiXplorer then ignores the images.
