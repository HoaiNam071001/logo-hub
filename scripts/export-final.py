"""Xuất bộ logo cuối (bản kết hợp cỡ Vừa) cho từng app rồi ghi đè vào repo của app.

  python3 scripts/export-final.py          # chỉ xuất vào public/logos/<app>/
  python3 scripts/export-final.py --apply  # xuất + ghi đè file trong các repo app (thư mục ../)

Các kiểu: logo / logo-dark (160), square (nền trắng, 200), full (nền màu tràn viền, 512 – maskable),
rounded (nền màu bo góc, 512), macos (squircle trắng có bóng, 1024).
"""
import importlib.util, os, subprocess, sys, tempfile, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
HUB = os.path.dirname(HERE)
TET = os.path.dirname(HUB)
OUT = os.path.join(HUB, 'public', 'logos')
spec = importlib.util.spec_from_file_location('concepts', os.path.join(HERE, 'gen-concepts.py'))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
VARIANT = 'CM'   # cỡ huy hiệu đã chốt: Vừa

BG = {  # nền icon app, lấy từ icon hiện có của từng app
    'english-app': ['#D97706', '#EA580C', '#C2410C'],
    'wallio': ['#3C36A8', '#5AAEFF'],
    'travel-planner': ['#6366F1', '#8B5CF6', '#D946EF'],
    'viet-cal': ['#48E596', '#19BE70', '#087A46'],
}


def inner(app, theme='light'):
    lines = C.logo(app, VARIANT, theme).strip().split('\n')
    return '\n'.join(lines[1:-1])


def svg(size, body):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" fill="none" '
            f'xmlns="http://www.w3.org/2000/svg">\n{body}\n</svg>\n')


def place(app, box, x):
    return f'<g transform="translate({x} {x}) scale({box / 160:.4f})">\n{inner(app)}\n</g>'


def bg_defs(app):
    stops = BG[app]
    st = ''.join(f'<stop offset="{i / (len(stops) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(stops))
    return (f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">{st}</linearGradient>'
            '<radialGradient id="sheen" cx="0.25" cy="0.15" r="0.8"><stop offset="0" stop-color="#fff" stop-opacity="0.28"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>')


def kind_svg(app, kind):
    if kind == 'logo':
        return C.logo(app, VARIANT, 'light')
    if kind == 'logo-dark':
        return C.logo(app, VARIANT, 'dark')
    if kind == 'square':
        return svg(200, '<rect width="200" height="200" fill="white"/>\n' + place(app, 160, 20))
    if kind == 'full':   # maskable: logo nằm trong vùng an toàn 80%
        return svg(512, bg_defs(app) + '<rect width="512" height="512" fill="url(#bg)"/>'
                   '<rect width="512" height="512" fill="url(#sheen)"/>\n' + place(app, 300, 106))
    if kind == 'rounded':
        return svg(512, bg_defs(app) + '<rect width="512" height="512" rx="112" fill="url(#bg)"/>'
                   '<rect width="512" height="512" rx="112" fill="url(#sheen)"/>\n' + place(app, 368, 72))
    if kind == 'macos':  # lưới icon macOS: squircle 824 trong khung 1024
        return svg(1024, '<defs><filter id="sh" x="60" y="80" width="904" height="904" filterUnits="userSpaceOnUse">'
                   '<feDropShadow dx="0" dy="12" stdDeviation="18" flood-color="#000" flood-opacity="0.18"/></filter></defs>'
                   '<rect x="100" y="100" width="824" height="824" rx="185" fill="white" filter="url(#sh)"/>\n'
                   + place(app, 600, 212))
    raise ValueError(kind)


# đích trong repo app: (đường dẫn trong tet/, kiểu, cỡ PNG | 'svg' | 'ico' | 'icns')
TARGETS = {
    'english-app': [('english-app/public/logo.svg', 'logo', 'svg'), ('english-app/public/logo-dark.svg', 'logo-dark', 'svg'),
                    ('english-app/public/logo-app.svg', 'square', 'svg'), ('english-app/public/logo-x-app.svg', 'full', 'svg'),
                    ('english-app/public/logo.png', 'logo', 160), ('english-app/public/logo-app.png', 'square', 800),
                    ('english-app/public/logo-x-app.png', 'full', 512)],
    'wallio': [('wallio/public/logo.svg', 'logo', 'svg'), ('wallio/app/icon.svg', 'logo', 'svg'),
               ('wallio/app/apple-icon.png', 'square', 800), ('wallio/public/icons/icon-192.png', 'square', 192),
               ('wallio/public/icons/icon-512.png', 'square', 512), ('wallio/public/icons/maskable-512.png', 'full', 512)],
    'travel-planner': [('travel-planner/public/logo.svg', 'logo', 'svg'), ('travel-planner/public/icons/icon.svg', 'rounded', 'svg'),
                       ('travel-planner/public/icons/icon-192.png', 'rounded', 192), ('travel-planner/public/icons/icon-512.png', 'rounded', 512),
                       ('travel-planner/public/icons/apple-touch-icon.png', 'full', 180),
                       ('travel-planner/public/icons/maskable-192.png', 'full', 192), ('travel-planner/public/icons/maskable-512.png', 'full', 512)],
    'ghosthand': [('autoclicker/frontend/src/assets/logo-app.svg', 'square', 'svg'), ('autoclicker/build/appicon.png', 'macos', 1024),
                  ('autoclicker/build/windows/icon.ico', 'macos', 'ico')],
    'wisp': [('flash-app/build/icon.png', 'macos', 1024), ('flash-app/build/icon.ico', 'macos', 'ico'),
             ('flash-app/build/icon.icns', 'macos', 'icns')],
    'viet-cal': [('viet-cal/public/logo.svg', 'logo', 'svg'), ('viet-cal/public/icon.svg', 'full', 'svg'),
                 ('viet-cal/public/apple-touch-icon.png', 'full', 180), ('viet-cal/public/pwa-192x192.png', 'full', 192),
                 ('viet-cal/public/pwa-512x512.png', 'full', 512)],
    'dev-deck': [('dev-deck/public/logo.svg', 'logo', 'svg'), ('dev-deck/build/icon.png', 'macos', 1024),
                 ('dev-deck/build/icon.ico', 'macos', 'ico')],
}
HUB_KINDS = {  # bộ lưu trong Logo Hub
    'english-app': ['logo', 'logo-dark', 'square', 'full'], 'wallio': ['logo', 'logo-dark', 'square', 'full'],
    'travel-planner': ['logo', 'logo-dark', 'rounded', 'full'], 'ghosthand': ['logo', 'logo-dark', 'square', 'macos'],
    'wisp': ['logo', 'logo-dark', 'macos'], 'viet-cal': ['logo', 'logo-dark', 'full'], 'dev-deck': ['logo', 'logo-dark', 'macos'],
}


def png(src_svg, out, size):
    subprocess.run(['node', os.path.join(HERE, 'rasterize.mjs'), src_svg, out, str(size)], check=True)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(text)


def main(apply):
    for app, kinds in HUB_KINDS.items():
        for k in kinds:
            write(os.path.join(OUT, app, f'{k}.svg'), kind_svg(app, k))
    if not apply:
        return
    tmp = tempfile.mkdtemp()
    for app, targets in TARGETS.items():
        for rel, kind, fmt in targets:
            dst = os.path.join(TET, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            src = os.path.join(OUT, app, f'{kind}.svg')
            if not os.path.exists(src):
                src = os.path.join(tmp, f'{app}-{kind}.svg'); write(src, kind_svg(app, kind))
            if fmt == 'svg':
                shutil.copyfile(src, dst)
            elif fmt == 'ico':
                p = os.path.join(tmp, f'{app}-{kind}-256.png'); png(src, p, 256)
                Image.open(p).save(dst, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
            elif fmt == 'icns':
                iset = os.path.join(tmp, f'{app}.iconset'); os.makedirs(iset, exist_ok=True)
                for s in (16, 32, 128, 256, 512):
                    png(src, os.path.join(iset, f'icon_{s}x{s}.png'), s)
                    png(src, os.path.join(iset, f'icon_{s}x{s}@2x.png'), s * 2)
                subprocess.run(['iconutil', '-c', 'icns', iset, '-o', dst], check=True)
            else:
                png(src, dst, fmt)
            print('✓', rel)
    shutil.rmtree(tmp)


if __name__ == '__main__':
    main('--apply' in sys.argv)
