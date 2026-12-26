"""Xuất bộ logo cuối (bản tròn, mark chung mờ phía sau, biểu tượng app ở trên) cho từng app rồi ghi đè vào repo của app.

  python3 scripts/export-final.py          # chỉ xuất vào public/logos/<app>/
  python3 scripts/export-final.py --apply  # xuất + ghi đè file trong các repo app (thư mục ../)

Các kiểu: logo / logo-dark (160, hình tròn, nền trong suốt), macos (hình tròn theo lưới icon macOS, 1024, nền trong suốt),
full (màu app phủ kín, 512: chỉ cho maskable / apple-touch, vì hệ điều hành tự cắt và không nhận nền trong suốt).
"""
import importlib.util, os, subprocess, sys, tempfile, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
HUB = os.path.dirname(HERE)
TET = os.path.dirname(HUB)
OUT = os.path.join(HUB, 'public', 'logos')
spec = importlib.util.spec_from_file_location('concepts', os.path.join(HERE, 'gen-concepts.py'))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
VARIANT = 'R'   # tròn, mark chung mờ phía sau, biểu tượng app ở trên

def inner(app, theme='light'):
    lines = C.logo(app, VARIANT, theme).strip().split('\n')
    return '\n'.join(lines[1:-1])


def svg(size, body):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" fill="none" '
            f'xmlns="http://www.w3.org/2000/svg">\n{body}\n</svg>\n')


def place(app, box, x):
    return f'<g transform="translate({x} {x}) scale({box / 160:.4f})">\n{inner(app)}\n</g>'


def bleed(app, box):
    """Icon tràn viền: nền màu của app phủ kín, mark mờ + biểu tượng nằm trên."""
    x = (512 - box) / 2
    return svg(512, C.grad('bg', C.CORE[app][0], 48, 464) + f'<rect width="512" height="512" fill="url(#bg)"/>\n'
               f'<g transform="translate({x} {x}) scale({box / 160:.4f})">\n{C.art(app)}\n</g>')


def kind_svg(app, kind):
    if kind == 'logo':
        return C.logo(app, VARIANT, 'light')
    if kind == 'logo-dark':
        return C.logo(app, VARIANT, 'dark')
    if kind == 'full':   # maskable: biểu tượng nằm trong vùng an toàn 80%
        return bleed(app, 460)
    if kind == 'macos':  # lưới icon macOS: hình 824 trong khung 1024
        return svg(1024, place(app, 824, 100))
    raise ValueError(kind)


# đích trong repo app: (đường dẫn trong tet/, kiểu, cỡ PNG | 'svg' | 'ico' | 'icns')
TARGETS = {
    'english-app': [('english-app/public/logo.svg', 'logo', 'svg'), ('english-app/public/logo-dark.svg', 'logo-dark', 'svg'),
                    ('english-app/public/logo-app.svg', 'logo', 'svg'), ('english-app/public/logo-x-app.svg', 'logo', 'svg'),
                    ('english-app/public/logo.png', 'logo', 160), ('english-app/public/logo-app.png', 'logo', 800),
                    ('english-app/public/logo-x-app.png', 'full', 512)],
    'wallio': [('wallio/public/logo.svg', 'logo', 'svg'), ('wallio/app/icon.svg', 'logo', 'svg'),
               ('wallio/app/apple-icon.png', 'full', 800), ('wallio/public/icons/icon-192.png', 'logo', 192),
               ('wallio/public/icons/icon-512.png', 'logo', 512), ('wallio/public/icons/maskable-512.png', 'full', 512)],
    'travel-planner': [('travel-planner/public/logo.svg', 'logo', 'svg'), ('travel-planner/public/icons/icon.svg', 'logo', 'svg'),
                       ('travel-planner/public/icons/icon-192.png', 'logo', 192), ('travel-planner/public/icons/icon-512.png', 'logo', 512),
                       ('travel-planner/public/icons/apple-touch-icon.png', 'full', 180),
                       ('travel-planner/public/icons/maskable-192.png', 'full', 192), ('travel-planner/public/icons/maskable-512.png', 'full', 512)],
    'ghosthand': [('autoclicker/frontend/src/assets/logo-app.svg', 'logo', 'svg'), ('autoclicker/build/appicon.png', 'macos', 1024),
                  ('autoclicker/build/windows/icon.ico', 'logo', 'ico')],
    'wisp': [('flash-app/build/icon.png', 'macos', 1024), ('flash-app/build/icon.ico', 'logo', 'ico'),
             ('flash-app/build/icon.icns', 'macos', 'icns')],
    'viet-cal': [('viet-cal/public/logo.svg', 'logo', 'svg'), ('viet-cal/public/icon.svg', 'logo', 'svg'),
                 ('viet-cal/public/apple-touch-icon.png', 'full', 180), ('viet-cal/public/pwa-192x192.png', 'logo', 192),
                 ('viet-cal/public/pwa-512x512.png', 'logo', 512), ('viet-cal/public/pwa-maskable-512x512.png', 'full', 512)],
    'dev-deck': [('dev-deck/public/logo.svg', 'logo', 'svg'), ('dev-deck/build/icon.png', 'macos', 1024),
                 ('dev-deck/build/icon.ico', 'logo', 'ico')],
}
HUB_KINDS = {  # bộ lưu trong Logo Hub
    'english-app': ['logo', 'logo-dark', 'full'], 'wallio': ['logo', 'logo-dark', 'full'],
    'travel-planner': ['logo', 'logo-dark', 'full'], 'ghosthand': ['logo', 'logo-dark', 'macos'],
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
