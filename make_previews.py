#!/usr/bin/env python3
"""Mock-ups of MiXplorer drawn from the finished .mit files: python3 make_previews.py && node shot.js previews"""
import os, re, zipfile
os.makedirs('previews', exist_ok=True)
def css(c):
    c = c.lstrip('#')
    return '#' + (c[2:] + c[:2] if len(c) == 8 else c)
ROWS = [('folder','Android','12 Dec, 18:04','4'),('folder','DCIM','Today, 09:41','3'),('folder','Download','Today, 11:20','28'),
 ('folder','Documents','8 Dec, 14:15','16'),('file_icon_pdf','Invoice-March.pdf','19 Dec, 10:02','248 KB'),('file_icon_audio','Morning run.mp3','18 Dec, 07:30','6.1 MB'),
 ('file_icon_apk','MiXplorer_v6.72.apk','17 Dec, 22:48','7.9 MB'),('file_icon_excel','Budget 2027.xlsx','16 Dec, 16:33','42 KB'),
 ('file_icon_archive','Backup.zip','15 Dec, 21:10','1.2 GB'),('file_icon_theme','LiquidGlass.mit','Today, 12:00','1 MB'),('file_icon_video','Holiday.mp4','2 Dec, 19:25','318 MB')]
DR = [('internal','Internal storage','71 GB free of 128 GB'),('sd','SD card','22 GB free of 64 GB'),('root','Root','/'),('image','Images','1,204 items'),
 ('audio','Audio','386 items'),('video','Videos','57 items'),('doc','Documents','142 items'),('apk','APK files','9 items'),('trash','Recycle bin','Empty')]
I = lambda d, c, s=20: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"><path d="{d}"/></svg>'
for v, n in (('light','Light'),('dark','Dark'),('amoled','AMOLED')):
    d = f'build/{v}'; os.makedirs(d, exist_ok=True)
    z = zipfile.ZipFile(f'LiquidGlass{n}.mit')
    for e in z.namelist():
        if e.endswith('.png'): open(f'{d}/{os.path.basename(e)}', 'wb').write(z.read(e))
    p = {k: css(c) if c.startswith('#') else c for k, c in re.findall(r'key="(\w+)">([^<]*)', z.read('properties.xml').decode())}
    ic = p['tint_bar_main_icons']
    rows = ''.join(f'<div class="r{" sel" if i==4 else ""}"><img src="{v}/{a}.png"><div><b>{b}</b><i>{c}</i></div><i>{s}</i></div>' for i,(a,b,c,s) in enumerate(ROWS))
    dr = ''.join(f'<div class="r"><img src="{v}/file_icon_drawer_{a}.png"><div><b>{b}</b>{"<u><s></s></u>" if a in ("internal","sd") else ""}<i>{c}</i></div></div>' for a,b,c in DR)
    def top(t, s): return f'<div class="st">9:41</div><div class="top">{I("M4 6h16M4 12h16M4 18h16", ic)}<div><b>{t}</b><i>{s}</i></div>{I("M12 5v.01M12 12v.01M12 19v.01", ic)}</div>'
    bot = '<div class="bot">' + ''.join(I(x, ic) for x in ('M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM20 20l-4-4','M4 6h16M4 12h16M4 18h16','M12 5v14M5 12h14','M20 12a8 8 0 1 1-2.500-5.800M20 4v4h-4','M8 5v14M5 16l3 3 3-3M14 7h6M14 12h4M14 17h2')) + '</div><div class="nav"></div>'
    tabs = '<div class="tabs"><em>Internal storage</em><span>SD card</span></div>'
    menu = ''.join(f'<div class="m{" h" if i==1 else ""}">{x}</div>' for i,x in enumerate(('New folder','Sort by name','Show hidden files','Settings')))
    page = lambda extra='': f'<div class="ph">{top("Internal storage","11 folders, 28 files")}<div class="pg">{tabs}{rows}{bot}</div>{extra}</div>'
    open(f'build/{v}.html','w').write(f'''<style>*{{box-sizing:border-box;margin:0}}body{{background:{"#d5dae3" if v=="light" else "#26282e"};display:flex;gap:24px;padding:28px 36px;font:14px Roboto,"Liberation Sans",Arial}}
b{{font-weight:400;display:block;font-size:15px}}i{{font-style:normal;font-size:11.5px;color:{p["text_grid_secondary"]}}}
.ph{{width:360px;height:780px;border-radius:32px;overflow:hidden;position:relative;color:{p["text_grid_primary"]};display:flex;flex-direction:column;flex:none}}
.st{{height:30px;padding:8px 20px;font-size:12px;background:{p["tint_status_bar"]};flex:none}}
.top{{height:56px;flex:none;background:url({v}/bar_main.png) 0 0/100% 100%;display:flex;align-items:center;gap:18px;padding:0 16px}}.top div{{flex:1}}.top b{{font-size:17px}}
.pg{{flex:1;position:relative;background:url({v}/bg_page.png) 0 0/100% 100%;overflow:hidden}}
.tabs{{height:36px;background:{p["bg_bar_tab"]};display:flex;gap:24px;padding:0 18px;line-height:34px;color:{p["text_bar_tab_default"]}}}.tabs em{{font-style:normal;color:{p["text_bar_tab_selected"]};border-bottom:3px solid {p["tint_tab_indicator_selected"]}}}
.r{{display:flex;align-items:center;gap:14px;padding:8px 14px;height:56px}}.r img{{width:40px;height:40px;border-radius:10px}}.r div{{flex:1}}.sel{{background:{p["highlight_grid_item"]};border-radius:10px;margin:0 3px;padding:8px 11px}}
.bot{{position:absolute;bottom:24px;left:0;right:0;height:50px;background:{p["bg_bar_tools"]};display:flex;justify-content:space-around;align-items:center}}.nav{{position:absolute;bottom:0;left:0;right:0;height:24px;background:{p["tint_navigation_bar"]}}}
.dim{{position:absolute;inset:0;background:#0006}}.dr{{position:absolute;inset:30px 70px 0 0;background:url({v}/bar_main.png) 0 0/100% 100%;padding-top:14px}}.dr h4{{font-weight:400;font-size:17px;padding:0 16px 14px}}u{{display:block;height:3px;background:{p["tint_progress_track"]};margin:4px 0}}s{{display:block;width:45%;height:3px;background:{p["tint_progress_bar"]}}}
.menu{{position:absolute;right:10px;top:76px;width:200px;padding:5px 0;border-radius:14px;background:{p["tint_popup_bg"]};box-shadow:0 3px 14px #0005}}.m{{padding:13px 18px;color:{p["text_popup_primary"]}}}.h{{background:{p["highlight_popup_list_item"]}}}</style>
{page()}{page(f'<div class="dim"></div><div class="dr"><h4>Bookmarks</h4>{dr}</div>')}{page(f'<div class="menu">{menu}</div>')}''')
