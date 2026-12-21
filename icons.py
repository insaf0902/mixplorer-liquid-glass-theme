"""Draws the icon sheet: glass tiles for file types and drawer entries, plus the folder."""
S = 114
W = 'fill="#fff"'
L = 'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
def txt(t, size=9.5): return f'<text x="12" y="{12+size*.36:.2f}" text-anchor="middle" font-family="Liberation Sans,Arial" font-weight="700" font-size="{size}" {W}>{t}</text>'
DOC = f'<path d="M6 3h8l4 4v14H6z" {L}/>'
G = {  # 24x24 glyphs
 'archive': f'<rect x="4" y="4" width="16" height="5" rx="1.2" {L}/><path d="M5.5 9v11h13V9M10 13h4" {L}/>',
 'apk': f'<path d="M4 17a8 8 0 0 1 16 0zM7.5 6l2 3.2M16.5 6l-2 3.2" {L}/><circle cx="9" cy="13.6" r="1.1" {W}/><circle cx="15" cy="13.6" r="1.1" {W}/>',
 'audio': f'<path d="M9 17V5.5l10-2V15" {L}/><circle cx="6.7" cy="17.3" r="2.6" {W}/><circle cx="16.7" cy="15.3" r="2.6" {W}/>',
 'auto': f'<path d="M13 3 5 13.5h6L10 21l9-11h-6.3z" {W}/>',
 'db': f'<ellipse cx="12" cy="6" rx="7" ry="2.8" {L}/><path d="M5 6v12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8V6M5 12c0 1.6 3.1 2.8 7 2.8s7-1.2 7-2.8" {L}/>',
 'default': DOC + f'<path d="M14 3v4h4" {L}/>',
 'doc': DOC + f'<path d="M9 11h6M9 14h6M9 17h4" {L}/>',
 'lock': f'<rect x="5" y="10.5" width="14" height="10" rx="2.4" {W}/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" {L}/>',
 'book': f'<path d="M12 6.500C10 4.7 7 4.3 3.5 4.500v13.500c3.5-.2 6.5.2 8.5 2 2-1.8 5-2.2 8.5-2V4.500C17 4.3 14 4.7 12 6.500zM12 6.500V20" {L}/>',
 'table': f'<rect x="4" y="4" width="16" height="16" rx="2" {L}/><path d="M4 9.500h16M4 14.800h16M10 4v16" {L}/>',
 'font': txt('Aa', 12),
 'image': f'<rect x="3.5" y="4.5" width="17" height="15" rx="2.5" {L}/><circle cx="8.5" cy="9.5" r="1.7" {W}/><path d="m4.5 18 5-5 3.2 3 3.3-3.8 4 4.3" {L}/>',
 'key': f'<circle cx="8" cy="15.5" r="4" {L}/><path d="m11 12.5 8-8M16 7.500l2.8 2.8" {L}/>',
 'markup': f'<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 5l-3 14" {L}/>',
 'pdf': txt('PDF'), '7z': txt('7Z', 11), 'rar': txt('RAR', 9), 'raw': txt('RAW', 8.6), 'swf': txt('SWF', 8.8),
 'playlist': f'<path d="M4 6h12M4 11h12M4 16h6" {L}/><path d="m14 13.5 6.5 3.7-6.5 3.700z" {W}/>',
 'ppoint': f'<path d="M3.5 4.500h17M5 4.500v11h14v-11M12 15.500v3M8.5 20.5 12 18l3.5 2.5" {L}/><path d="M9 12.500v-2M12 12.500V8M15 12.500V9.5" {L}/>',
 'read': f'<path d="M5 5h14M5 9.700h14M5 14.300h14M5 19h8" {L}/>',
 'script': f'<rect x="3" y="4.5" width="18" height="15" rx="2.5" {L}/><path d="m7 9.5 3 2.7-3 2.700M12.5 15.500H17" {L}/>',
 'link': f'<path d="M10 14a4 4 0 0 0 5.7 0l3-3A4 4 0 0 0 13 5.300l-1.3 1.300M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.700l1.3-1.3" {L}/>',
 'gear': f'<circle cx="12" cy="12" r="5.2" {L}/><circle cx="12" cy="12" r="1.5" {W}/><path d="M12 3v3.500M12 17.500V21M3 12h3.500M17.5 12H21M5.6 5.600l2.5 2.500M15.9 15.900l2.5 2.500M18.4 5.600l-2.5 2.500M8.1 15.900l-2.5 2.5" {L}/>',
 'theme': f'<path d="M12 3s6.5 7 6.5 11.500a6.5 6.5 0 0 1-13 0C5.5 10 12 3 12 3z" {L}/><path d="M9 14.500a3 3 0 0 0 3 3" {L}/>',
 'down': f'<path d="M12 4v11M7 10.500l5 5 5-5M5 20h14" {L}/>',
 'video': f'<path d="M7.5 4.500v15l12-7.500z" {W}/>',
 'files': f'<path d="M8 3h7l4 4v10H8z" {L}/><path d="M5 7v14h10" {L}/>',
 'apps': ''.join(f'<rect x="{x}" y="{y}" width="6.5" height="6.5" rx="1.8" {W}/>' for x in (4, 13.5) for y in (4, 13.5)),
 'bt': f'<path d="m7 7.5 10 9-5 4.500V3l5 4.5-10 9" {L}/>',
 'folder': f'<path d="M3.5 6.500a1.5 1.5 0 0 1 1.5-1.500h4.500l2 2.500H19A1.5 1.5 0 0 1 20.5 9v8.500A1.5 1.5 0 0 1 19 19H5a1.5 1.5 0 0 1-1.5-1.500z" {W}/>',
 'phone': f'<rect x="6.5" y="2.8" width="11" height="18.4" rx="2.6" {L}/><path d="M10.8 18h2.4" {L}/>',
 'clock': f'<circle cx="12" cy="12" r="8.5" {L}/><path d="M12 7v5.200l3.5 2" {L}/>',
 'hash': f'<path d="M9.5 4 7.5 20M16.5 4l-2 16M4.5 9h15.500M4 15h15.5" {L}/>',
 'sd': f'<path d="M10 3h7a1.5 1.5 0 0 1 1.5 1.500v15A1.5 1.5 0 0 1 17 21H7a1.5 1.5 0 0 1-1.5-1.500v-12zM10.5 6.500v2.500M13 6.500v2.500M15.5 6.500v2.5" {L}/>',
 'net': f'<circle cx="12" cy="12" r="8.5" {L}/><path d="M3.5 12h17M12 3.500c5 5 5 12 0 17M12 3.500c-5 5-5 12 0 17" {L}/>',
 'server': f'<rect x="4" y="4" width="16" height="7" rx="2" {L}/><rect x="4" y="13" width="16" height="7" rx="2" {L}/><circle cx="8" cy="7.5" r="1" {W}/><circle cx="8" cy="16.5" r="1" {W}/>',
 'updown': f'<path d="M8 20V5M4.5 8.5 8 5l3.5 3.500M16 4v15M12.5 15.5 16 19l3.5-3.5" {L}/>',
 'pc': f'<rect x="3" y="4" width="18" height="12" rx="2" {L}/><path d="M8.5 20h7M12 16v4" {L}/>',
 'trash': f'<path d="M4 6.500h16M9 6.500V4h6v2.500M6 6.500l1 14h10l1-14M10 10.500v6M14 10.500v6" {L}/>',
 'usb': f'<path d="M12 20V4M9.5 6.5 12 3.500l2.5 3M12 16l-5-3v-2.500M12 13.500l5-3V8" {L}/><circle cx="12" cy="20" r="1.8" {W}/><circle cx="7" cy="9.7" r="1.5" {W}/><rect x="15.5" y="6" width="3" height="3" {W}/>',
}
# iOS-style system colours, the same family as the Telegram avatars
BLUE, CYAN, GREEN, ORANGE = '#0A84FF', '#32ADE6', '#30C158', '#FF9500'
PINK, RED, VIOLET, INDIGO, GREY, TEAL = '#FF5C7C', '#FF453A', '#AF52DE', '#5E5CE6', '#8E95A3', '#22B5B0'
FILES = dict(archive=('archive', ORANGE), zz7z=('7z', ORANGE), rar=('rar', ORANGE), apk=('apk', GREEN),
  audio=('audio', PINK), auto=('auto', INDIGO), db=('db', TEAL), default=('default', GREY), doc=('doc', BLUE),
  encrypted=('lock', INDIGO), epub=('book', TEAL), excel=('table', GREEN), font=('font', GREY), image=('image', CYAN),
  key=('key', ORANGE), markup=('markup', INDIGO), pdf=('pdf', RED), playlist=('playlist', PINK),
  ppoint=('ppoint', ORANGE), raw=('raw', CYAN), read=('read', BLUE), script=('script', '#4A5568'), swf=('swf', RED),
  sym=('link', GREY), system=('gear', GREY), theme=('theme', VIOLET), torrent=('down', GREEN), video=('video', VIOLET))
DRAWER = dict(all_files=('files', BLUE), apk=('apk', GREEN), apps_all=('apps', GREEN), archive=('archive', ORANGE),
  audio=('audio', PINK), bt=('bt', BLUE), doc=('doc', BLUE), folder=('folder', BLUE), ftp=('updown', ORANGE),
  image=('image', CYAN), internal=('phone', BLUE), recent=('clock', INDIGO), root=('hash', RED), sd=('sd', TEAL),
  sftp=('lock', INDIGO), smb=('pc', CYAN), trash=('trash', GREY), usb=('usb', INDIGO), video=('video', VIOLET),
  webdav=('net', TEAL))


def tile(glyph, col, i):
    """Full-bleed glass tile: MiXplorer clips icons to thumb_rounded_corner, so the radii match."""
    r = S * .25
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}"><defs>
<linearGradient id="b{i}" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient>
<linearGradient id="r{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".4" stop-color="#fff" stop-opacity=".18"/><stop offset=".7" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity=".6"/></linearGradient></defs>
<rect width="{S}" height="{S}" rx="{r}" fill="{col}" fill-opacity=".86"/><rect width="{S}" height="{S}" rx="{r}" fill="url(#b{i})"/>
<rect x="1.5" y="1.5" width="{S-3}" height="{S-3}" rx="{r-1.5}" fill="none" stroke="url(#r{i})" stroke-width="3"/>
<g transform="translate({S*.22} {S*.22}) scale({S*.56/24})">{G[glyph]}</g></svg>'''


FOLDER = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 114 114"><defs>
<linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3D9DFF"/><stop offset="1" stop-color="#0A6FE0"/></linearGradient>
<linearGradient id="ff" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#9FD2FF" stop-opacity=".93"/><stop offset="1" stop-color="#3E97FF" stop-opacity=".93"/></linearGradient>
<linearGradient id="fr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity=".65"/></linearGradient></defs>
<path d="M8 28a10 10 0 0 1 10-10h22a10 10 0 0 1 7.5 3.400L53 28h43a10 10 0 0 1 10 10v46a10 10 0 0 1-10 10H18A10 10 0 0 1 8 84z" fill="url(#fb)"/>
<rect x="8" y="39" width="98" height="58" rx="13" fill="url(#ff)"/>
<rect x="9.5" y="40.5" width="95" height="55" rx="11.5" fill="none" stroke="url(#fr)" stroke-width="3"/></svg>'''


def all_icons():
    out = {'folder': FOLDER}
    for n, (k, c) in FILES.items():
        n = '7z' if n == 'zz7z' else n
        out['file_icon_' + n] = tile(G and k, c, 'f' + n)
    for n, (k, c) in DRAWER.items():
        out['file_icon_drawer_' + n] = tile(k, c, 'd' + n)
    return out


if __name__ == '__main__':
    import json, os
    ic = all_icons(); os.makedirs('build', exist_ok=True)
    cols = 8
    html = '<body style="margin:0;background:transparent">' + ''.join(
        f'<div style="position:absolute;left:{(i%cols)*S}px;top:{(i//cols)*S}px;width:{S}px;height:{S}px">{s}</div>'
        for i, s in enumerate(ic.values()))
    open('build/icons.html', 'w').write(html)
    json.dump(dict(names=list(ic), cols=cols, size=S, w=cols*S, h=-(-len(ic)//cols)*S), open('build/icons.json', 'w'))
