#!/usr/bin/env python3
"""Builds the "Liquid Glass" Light, Dark and AMOLED themes for MiXplorer (.mit).

How the glass works (MiXplorer 6.72):
  * drawable/bg_page.png is the page background, but MiXplorer only uses it when
    properties.xml has NO "bg_page" colour: a colour there replaces the image.
    So "bg_page" must stay out of the properties below.
  * The tab bar and bottom bar float over that image, so they get translucent colours.
  * The top bar and the drawer share bar_main.png and have nothing behind them, so
    their frosted look is painted into the image. "bg_bar_main" stays out as well.

Usage: python3 build_theme.py          (needs pillow, numpy, and Node with Playwright)
"""
import io, json, os, struct, subprocess, sys, zipfile, zlib
from xml.sax.saxutils import escape
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import glass

HERE = os.path.dirname(os.path.abspath(__file__))
ACCENT = '#0A84FF'

# text: primary, secondary | bar: frosted top bar / drawer | float_*: see-through bars
THEMES = {
  'Light': dict(wall=glass.LIGHT_WALLPAPER, veil=((246, 248, 253), .30), text='#1C1C1E', text2='#5A5A62',
    frost=((247, 249, 252), .62), float_bar='#A8F7F9FC', popup='#F2FBFCFE', popup_hi='#1F0A84FF', select='#400A84FF',
    track='#33767680', control='#8E8E93', accent_text='#0068D6', divider='#1F3C3C43', edit='#1C1C1E', player='#F3F4FC',
    syntax='#6B7280', shadow=60),
  'Dark': dict(wall=glass.DARK_WALLPAPER, veil=((13, 16, 27), .34), text='#F2F2F7', text2='#B4B4BE',
    frost=((20, 22, 32), .62), float_bar='#A0141620', popup='#F21C1E28', popup_hi='#330A84FF', select='#660A84FF',
    track='#40FFFFFF', control='#8D8D96', accent_text='#64B5FF', divider='#1FFFFFFF', edit='#F2F2F7', player='#141827',
    syntax='#808793', shadow=130),
  'AMOLED': dict(wall=glass.AMOLED_WALLPAPER, veil=((0, 0, 0), .22), text='#F2F2F7', text2='#B4B4BE',
    frost=None, float_bar='#A6000000', popup='#F70E0E12', popup_hi='#330A84FF', select='#660A84FF',
    track='#40FFFFFF', control='#8D8D96', accent_text='#64B5FF', divider='#26FFFFFF', edit='#F2F2F7', player='#000000',
    syntax='#808793', shadow=160),
}


def hexc(rgb): return '#%02X%02X%02X' % tuple(int(round(float(c))) for c in rgb[:3])


def properties(name, t, status, nav):
    a, at, x, x2 = ACCENT, t['accent_text'], t['text'], t['text2']
    p = dict(
        title=f'Liquid Glass {name}', author='Liquid Glass', density=320, solid_color_icons='false',
        background_dim=100, thumb_rounded_corner=50, uppercase_buttons='false', menu_overlap_anchor='false',
        burger_check_animation='true', bold_grid_primary_text='false',
        # see-through bars over the wallpaper (no bg_page / bg_bar_main / bg_bar_action: they are images)
        bg_bar_tab=t['float_bar'], bg_bar_tools=t['float_bar'], bg_color_player=t['player'],
        tint_status_bar=status, tint_navigation_bar=nav,
        text_bar_main_primary=x, text_bar_main_secondary=x2, tint_bar_main_icons=at,
        tint_bar_action_icons=at, tint_bar_tools_icons=at, tint_bar_tab_icons=at,
        text_bar_tab_default=x2, text_bar_tab_selected=at,
        tint_tab_indicator='#00000000', tint_tab_indicator_selected=a, tint_page_separator='#00000000',
        text_breadcrumb=x2, text_breadcrumb_selected=x,
        text_grid_primary=x, text_grid_primary_inverse=x, text_grid_secondary=x2, text_grid_secondary_inverse=x,
        text_grid_tertiary=x2, text_grid_tertiary_inverse=x,
        highlight_grid_item=t['select'], tint_grid_item='#FFFFFF' if name == 'Light' else '#141827',
        highlight_bar_main_buttons='#330A84FF', highlight_bar_action_buttons='#330A84FF',
        highlight_bar_tab_buttons='#330A84FF', highlight_bar_tool_buttons='#330A84FF',
        tint_popup_bg=t['popup'], highlight_popup_list_item=t['popup_hi'], highlight_popup_controls=a,
        text_popup_header=at, text_popup_primary=x, text_popup_primary_inverse=x,
        text_popup_secondary=x2, text_popup_secondary_inverse=x2, tint_popup_icons=at,
        tint_popup_controls=t['control'], tint_popup_controls_pressed=a,
        text_button=at, text_button_inverse='#FFFFFF',
        tint_divider_popup_list=t['divider'], tint_divider_settings=t['divider'], tint_divider_files='#00000000',
        text_edit_box=x, text_edit_box_hint=x2, text_filter_box=x, text_filter_box_hint=x2,
        text_editor_foreground=t['edit'], text_edit_selection_background='#590A84FF', text_edit_selection_foreground=x,
        text_link=at, text_link_pressed=a,
        tint_progress_track=t['track'], tint_progress_bar=a, tint_scroll_thumbs='#C80A84FF', text_scroll_overlay='#FFFFFF',
        tint_edge_effect=a, tint_notification_buttons='#8E8E93', tint_widget_on=a, tint_widget_off='#8E8E93',
        # The Markdown viewer and web share cannot see the page image and fall back to
        # near-white / near-black pages, so these are mid-tones that read on both.
        syntax_string=t['syntax'], syntax_symbol='#D9534F', syntax_keyword='#3B82F6', syntax_comment='#8A8F98',
        syntax_attr='#A855F7', syntax_attr_value='#0E9F8E')
    rows = ''.join(f'    <entry key="{k}">{escape(str(v))}</entry>\n' for k, v in p.items())
    return p, f'<?xml version="1.0" encoding="utf-8"?>\n<properties>\n{rows}</properties>\n'


# ---- images ------------------------------------------------------------------
def png(im):
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True); return b.getvalue()


def nine(im, xdiv, ydiv, pad):
    """PNG with a compiled nine-patch chunk (npTc), as Android's aapt would write it."""
    def segs(d, n): return len([1 for a, b in zip((0,) + d, d + (n,)) if b > a])
    n = segs(xdiv, im.width) * segs(ydiv, im.height)
    c = struct.pack('>4B2I4iI', 1, len(xdiv), len(ydiv), n, 0, 0, *pad, 0)
    c += struct.pack(f'>{len(xdiv)+len(ydiv)}i', *xdiv, *ydiv) + struct.pack(f'>{n}I', *[1] * n)
    b = io.BytesIO(); im.save(b, 'PNG'); d = b.getvalue()
    chunk = struct.pack('>I', len(c)) + b'npTc' + c + struct.pack('>I', zlib.crc32(b'npTc' + c))
    return d[:33] + chunk + d[33:]           # right after IHDR


def shape(size, box, r, fill, outline=None, width=0):
    """Anti-aliased white rounded box; the app tints it, keeping this alpha."""
    k = 4
    m = Image.new('L', (size[0] * k, size[1] * k), 0)
    ImageDraw.Draw(m).rounded_rectangle([box[0]*k, box[1]*k, box[2]*k-1, box[3]*k-1], r*k, fill, outline, width*k)
    im = Image.new('RGBA', size, (255, 255, 255, 0)); im.putalpha(m.resize(size, Image.LANCZOS)); return im


def popups(shadow):
    out = {'bg_popup': nine(shape((64, 64), (0, 0, 64, 64), 28, 255), (30, 34), (30, 34), (0, 0, 10, 10))}
    s = shape((128, 128), (16, 18, 112, 114), 28, shadow).getchannel('A').filter(ImageFilter.GaussianBlur(5))
    hole = shape((128, 128), (16, 16, 112, 112), 28, 255).getchannel('A')
    s = Image.fromarray((np.asarray(s, float) * (1 - np.asarray(hole, float) / 255)).astype(np.uint8))
    im = Image.new('RGBA', (128, 128), (0, 0, 0, 0)); im.putalpha(s)
    out['bg_popup_shadow'] = nine(im, (60, 68), (60, 68), (16, 16, 16, 16))
    # same insets and paddings as MiXplorer's own dialog images, with rounder corners
    out['bg_dialog_header'] = nine(shape((110, 60), (25, 25, 85, 130), 28, 255), (53, 57), (56, 60), (25, 25, 39, 0))
    out['bg_dialog_body'] = nine(shape((110, 10), (25, -90, 85, 90), 28, 255), (53, 57), (7, 10), (25, 25, 5, 0))
    out['bg_dialog_footer'] = nine(shape((110, 60), (25, -90, 85, 35), 28, 255), (53, 57), (0, 4), (25, 25, 0, 36))
    # selected file: a glass pill with a brighter rim
    out['grid_item_bg_pressed'] = nine(shape((64, 64), (6, 3, 58, 61), 20, 200, 255, 2), (30, 34), (30, 34), (21, 21, 15, 15))
    return out


def backgrounds(t):
    W, H = 720, 1340                          # the area below the top bar on a tall phone
    wall = np.asarray(glass.make_wallpaper(**t['wall'], w=W, h=H), np.float32)
    col, k = t['veil']                        # calms the picture so file names stay readable
    page = wall * (1 - k) + np.array(col, np.float32) * k
    if t['wall'].get('black_floor'): page[page.max(axis=2) < 4] = 0
    page = Image.fromarray(page.round().astype(np.uint8))
    if t['frost'] is None:
        bar = Image.new('RGB', (8, 8))
    else:                                     # top bar and drawer: the wallpaper's own colours, frosted
        fc, fk = t['frost']
        # scaled up as floats and dithered, so the stretched gradient shows no banding
        small = np.array(page.crop((0, 0, W, 360)).resize((6, 4), Image.BOX), np.float32)
        plain = np.stack([np.asarray(Image.fromarray(small[..., c].copy()).resize((540, 360), Image.BICUBIC))
                          for c in range(3)], axis=2)
        flat = plain.mean(axis=(0, 1))
        px = (plain * .6 + flat * .4) * (1 - fk) + np.array(fc, np.float32) * fk
        px += np.random.default_rng(26).uniform(-.9, .9, px.shape[:2] + (1,))
        bar = Image.fromarray(px.round().clip(0, 255).astype(np.uint8))
    status = hexc(np.asarray(bar, float).mean(axis=(0, 1)))
    f = t['float_bar']; a = int(f[1:3], 16) / 255; frgb = np.array([int(f[i:i+2], 16) for i in (3, 5, 7)])
    foot = np.asarray(page.crop((0, H - 40, W, H)), float).mean(axis=(0, 1))
    return page, bar, status, hexc(foot * (1 - a) + frgb * a)


def build(name, t, icons):
    page, bar, status, nav = backgrounds(t)
    props, xml = properties(name, t, status, nav)
    f = t['float_bar']; strip = Image.new('RGBA', (2, 2), tuple(int(f[i:i+2], 16) for i in (3, 5, 7, 1)))
    files = {'bg_page': png(page), 'bar_main': png(bar), 'bar_action': png(bar), 'bar_bottom_actions': png(strip),
             **popups(t['shadow']), **icons}
    out = os.path.join(HERE, f'LiquidGlass{name}.mit')
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('properties.xml', xml)
        for n, d in files.items(): z.writestr(f'drawable/{n}.png', d)
    print(f'wrote {os.path.basename(out)}: {os.path.getsize(out)//1024} KiB, {len(props)} settings, {len(files)} images')


def main():
    os.chdir(HERE)
    subprocess.run([sys.executable, 'icons.py'], check=True)
    subprocess.run(['node', 'shot.js', 'icons'], check=True)
    m, sheet, icons = json.load(open('build/icons.json')), Image.open('build/icons.png'), {}
    for i, n in enumerate(m['names']):
        x, y, s = i % m['cols'] * m['size'], i // m['cols'] * m['size'], m['size']
        icons[n] = png(sheet.crop((x, y, x + s, y + s)))
    for name, t in THEMES.items(): build(name, t, icons)


if __name__ == '__main__':
    main()
