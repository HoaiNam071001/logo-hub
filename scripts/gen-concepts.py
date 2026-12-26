"""Sinh logo đề xuất: giữ nguyên mark gốc (vòng tròn + 2 nửa tia sét), thêm yếu tố phụ theo app.
A = huy hiệu góc phải dưới (giữ <> ở giữa), B = thay <> ở giữa bằng biểu tượng app,
CM / CL = kết hợp: biểu tượng ở giữa + huy hiệu to (vừa / lớn), mark thu nhỏ về góc trên trái.
R  = BẢN ĐANG DÙNG: đĩa tròn màu của app, mark chung (tia sét) mờ phía sau, biểu tượng app to nằm trên.
Chạy: python3 scripts/gen-concepts.py  → public/review/svg/<app>-<A|B|CM|CL|R>-<light|dark>.svg
"""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'public', 'review', 'svg')
INK, SKY = '#3C36A8', '#5AAEFF'

BOLT_TOP = 'M70.352 13.3145C76.6275 5.87254 87.6816 7.00928 87.7474 15.1033L88.2348 75.0976C88.2859 81.3974 81.2857 87.5488 74.7119 87.086L74.3993 87.0586L27.3975 82.2254L27.0885 82.1889C20.6783 81.3166 18.9532 74.2679 23.8375 68.4756L70.352 13.3145ZM39.9704 68.9313L73.0267 72.3305L72.684 30.1365L39.9704 68.9313Z'
BOLT_BOT = 'M90.2631 146.685C83.9876 154.127 72.9335 152.991 72.8677 144.897L72.3803 84.9024C72.3291 78.6026 79.3294 72.4512 85.9032 72.914L86.2158 72.9414L133.218 77.7746L133.527 77.8111C139.937 78.6834 141.662 85.7321 136.778 91.5244L90.2631 146.685ZM120.645 91.0687L87.5884 87.6695L87.9311 129.863L120.645 91.0687Z'
CHEV_L = ['M66.033 81.7993C64.8563 83.3214 62.6685 83.6013 61.1465 82.4246L60.7559 82.1227C59.2339 80.946 58.9539 78.7582 60.1306 77.2362L69.0061 65.7559C70.1828 64.2339 72.3706 63.9539 73.8926 65.1306L74.2832 65.4325C75.8052 66.6092 76.0852 68.797 74.9085 70.3191L66.033 81.7993Z',
          'M66.033 77.4618C64.8563 75.9397 62.6685 75.6598 61.1465 76.8365L60.7559 77.1384C59.2339 78.3151 58.9539 80.5029 60.1306 82.0249L69.0061 93.5052C70.1828 95.0272 72.3706 95.3072 73.8926 94.1305L74.2832 93.8286C75.8052 92.6519 76.0852 90.4641 74.9085 88.942L66.033 77.4618Z']
CHEV_R = ['M93.0061 81.7993C94.1828 83.3214 96.3706 83.6013 97.8926 82.4246L98.2831 82.1227C99.8052 80.946 100.085 78.7582 98.9084 77.2362L90.033 65.7559C88.8563 64.2339 86.6685 63.9539 85.1465 65.1306L84.7559 65.4325C83.2339 66.6092 82.9539 68.797 84.1306 70.3191L93.0061 81.7993Z',
          'M93.0061 77.4618C94.1828 75.9397 96.3706 75.6598 97.8926 76.8365L98.2831 77.1384C99.8052 78.3151 100.085 80.5029 98.9084 82.0249L90.033 93.5052C88.8563 95.0272 86.6685 95.3072 85.1465 94.1305L84.7559 93.8286C83.2339 92.6519 82.9539 90.4641 84.1306 88.942L93.0061 77.4618Z']

# Bảng màu theo đúng 2 bản gốc logo.svg / logo-dark.svg
THEMES = {
    'light': dict(disc='white', ring=SKY, top=INK, bot=SKY, hole='white', chevL=SKY, chevR=INK, P=INK, S=SKY),
    'dark':  dict(disc=SKY, ring=INK, top=INK, bot='white', hole=SKY, chevL='white', chevR=INK, P='white', S=INK),
}

# Biểu tượng app, toạ độ quanh (0,0) trong khoảng ±13. {P} nét chính, {S} nét phụ.
S = 'stroke-linecap="round" stroke-linejoin="round" fill="none"'
GLYPHS = {
    # Aa – chữ cái: học ngôn ngữ
    'english-app': f'<path d="M-13.4 11 L-6.6 -10 L0.2 11" stroke="{{P}}" stroke-width="3.6" {S}/>'
                   f'<path d="M-10.8 4 H-2.4" stroke="{{S}}" stroke-width="3.2" {S}/>'
                   f'<circle cx="9" cy="6.5" r="4.2" stroke="{{S}}" stroke-width="3.2" fill="none"/>'
                   f'<path d="M13.2 1.5 V11" stroke="{{S}}" stroke-width="3.2" {S}/>',
    # Ví + túi đựng thẻ: tài chính cá nhân
    'wallio': f'<rect x="-12" y="-9" width="24" height="19" rx="4.5" stroke="{{P}}" stroke-width="3.2" fill="none"/>'
              f'<path d="M12 -2.5 H5 a3.5 3.5 0 0 0 0 7 H12" stroke="{{S}}" stroke-width="3" {S}/>'
              f'<circle cx="5.5" cy="1" r="1.7" fill="{{S}}"/>',
    # Ghim bản đồ: lên kế hoạch đi chơi
    'travel-planner': f'<path d="M0 13 C-6 6.5 -10 1.5 -10 -3.5 A10 10 0 0 1 10 -3.5 C10 1.5 6 6.5 0 13Z" stroke="{{P}}" stroke-width="3.2" {S}/>'
                      f'<circle cx="0" cy="-3.5" r="3.6" fill="{{S}}"/>',
    # Con trỏ chuột + tia click: tự động thao tác
    'ghosthand': f'<g transform="translate(0 1.5)">'
                 f'<path d="M-3 -9 L-3 9 L1 5 L4.5 11.5 L7.5 10 L4 3.5 L9.5 3.5 Z" fill="{{P}}" stroke="{{P}}" stroke-width="1.6" stroke-linejoin="round"/>'
                 f'<path d="M-7 -8.5 H-10 M-6.5 -12.5 L-8.5 -14.5 M-2.5 -13 V-15.5" stroke="{{S}}" stroke-width="2.4" {S}/></g>',
    # Quả địa cầu: trình duyệt (giữ ý của icon Wisp hiện tại)
    'wisp': f'<circle cx="0" cy="0" r="11.5" stroke="{{P}}" stroke-width="3.2" fill="none"/>'
            f'<ellipse cx="0" cy="0" rx="5" ry="11.5" stroke="{{S}}" stroke-width="2.6" fill="none"/>'
            f'<path d="M-11.5 0 H11.5" stroke="{{S}}" stroke-width="2.6" {S}/>',
    # Tờ lịch + trăng khuyết: lịch Dương / Âm
    'viet-cal': f'<rect x="-11.5" y="-8" width="23" height="20" rx="3.5" stroke="{{P}}" stroke-width="3" fill="none"/>'
                f'<path d="M-5.5 -12 V-5 M5.5 -12 V-5" stroke="{{P}}" stroke-width="3" {S}/>'
                f'<path d="M1.5 -2.4 A5.2 5.2 0 1 0 5 4.4 A4.4 4.4 0 0 1 1.5 -2.4 Z" fill="{{S}}"/>',
    # Cột biểu đồ: dashboard số liệu cho dev
    'dev-deck': f'<rect x="-11.5" y="1" width="6" height="11" rx="2" fill="{{P}}"/>'
                f'<rect x="-3" y="-11" width="6" height="23" rx="2" fill="{{S}}"/>'
                f'<rect x="5.5" y="-4" width="6" height="16" rx="2" fill="{{P}}"/>',
}

# Màu huy hiệu: (nền, màu icon). 7 app phải khác màu rõ để nhìn nhỏ vẫn phân biệt.
BADGE = {
    'english-app': ('#D97706', 'white'),      # cam hổ phách: từ gradient icon app hiện tại
    'wallio': ('#EAB308', '#422006'),         # vàng: đồng tiền
    'travel-planner': ('url(#tp)', 'white'),  # gradient indigo→fuchsia của brand
    'ghosthand': ('#0D9488', 'white'),        # xanh mòng két
    'wisp': ('#E11D48', 'white'),             # đỏ hồng (đổi từ cam để khỏi trùng English App)
    'viet-cal': ('url(#vc)', 'white'),        # gradient xanh lá của icon Lịch Việt
    'dev-deck': ('#1C1E21', '#30CF43'),       # nền tối + accent xanh lá của DevDeck
}
DEFS = {'travel-planner': '<defs><linearGradient id="tp" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#6366F1"/><stop offset=".5" stop-color="#8B5CF6"/>'
        '<stop offset="1" stop-color="#D946EF"/></linearGradient></defs>',
        'viet-cal': '<defs><linearGradient id="vc" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#48E596"/><stop offset=".52" stop-color="#19BE70"/>'
        '<stop offset="1" stop-color="#087A46"/></linearGradient></defs>'}


def glyph(app, P, Sc, tx, ty, k=1.0):
    return f'<g transform="translate({tx} {ty}) scale({k})">' + GLYPHS[app].replace('{P}', P).replace('{S}', Sc) + '</g>'


# Biến thể kết hợp: (tỉ lệ mark, bán kính huy hiệu, tâm huy hiệu)
COMBO = {'CM': (0.88, 31, 125), 'CL': (0.82, 37, 119)}


def badge(app, r, c):
    bg, ink = BADGE[app]
    return (f'<circle cx="{c}" cy="{c}" r="{r}" fill="{bg}" stroke="white" stroke-width="4"/>'
            + glyph(app, ink, ink, c, c, 0.95 * r / 23))


# Bản R: (3 màu gradient của đĩa, màu biểu tượng, 3 màu biểu tượng khi đảo nền trắng)
CORE = {
    'english-app': (('#FBBF24', '#F97316', '#C2410C'), 'white', None),
    'wallio': (('#FDE047', '#EAB308', '#CA8A04'), '#422006', ('#EAB308', '#CA8A04', '#A16207')),
    'travel-planner': (('#6366F1', '#8B5CF6', '#D946EF'), 'white', None),
    'ghosthand': (('#2DD4BF', '#0D9488', '#0F766E'), 'white', None),
    'wisp': (('#FB7185', '#E11D48', '#BE123C'), 'white', None),
    'viet-cal': (('#48E596', '#19BE70', '#087A46'), 'white', None),
    'dev-deck': (('#3A3F47', '#1C1E21', '#0B0C0E'), '#30CF43', None),
}
MARK_OPACITY = 0.22   # độ mờ của mark chung phía sau
GLYPH_K = 2.8         # cỡ biểu tượng app


def grad(gid, stops, a, b):
    """Gradient chéo theo toạ độ thật, để mọi nét của biểu tượng ăn chung một dải màu."""
    st = ''.join(f'<stop offset="{i / (len(stops) - 1)}" stop-color="{c}"/>' for i, c in enumerate(stops))
    return (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{a}" y1="{a}" x2="{b}" y2="{b}">'
            f'{st}</linearGradient></defs>')


def faded_mark(top, bot):
    """Mark chung mờ. Chỉ lấy viền ngoài của tia sét (bỏ lỗ tam giác) cho nền phẳng, đỡ rối biểu tượng."""
    (t, b) = (p.split('Z')[0] + 'Z' for p in (BOLT_TOP, BOLT_BOT))
    return (f'<g opacity="{MARK_OPACITY}" transform="translate(2.4 2.4) scale(0.97)">'
            f'<path d="{t}" fill="{top}"/><path d="{b}" fill="{bot}"/></g>')


def art(app):
    """Phần nằm trên nền màu: mark mờ + biểu tượng (dùng cho logo và icon tràn viền)."""
    ink = CORE[app][1]
    return faded_mark('white', 'white') + '\n' + glyph(app, ink, ink, 80, 80, GLYPH_K)


def round_logo(app, theme):
    stops, _, inv = CORE[app]
    if theme == 'light':
        body = (grad(f'disc-{app}', stops, 15, 145) + f'\n<circle cx="80" cy="80" r="80" fill="url(#disc-{app})"/>\n' + art(app))
    else:   # đảo màu cho nền tối
        body = (grad(f'ring-{app}', stops, 15, 145) + grad(f'ink-{app}', inv or stops, -14, 14)
                + f'\n<circle cx="80" cy="80" r="77.5" fill="white" stroke="url(#ring-{app})" stroke-width="5"/>\n'
                + faded_mark(INK, SKY) + '\n' + glyph(app, f'url(#ink-{app})', f'url(#ink-{app})', 80, 80, GLYPH_K))
    return ('<svg width="160" height="160" viewBox="0 0 160 160" fill="none" xmlns="http://www.w3.org/2000/svg">\n'
            + body + '\n</svg>\n')


def logo(app, variant, theme):
    if variant == 'R':
        return round_logo(app, theme)
    if variant in COMBO:
        k, r, c = COMBO[variant]
        mark = logo(app, 'B', theme).split('\n')[1:-2]   # bỏ thẻ <svg> mở / đóng
        return ('<svg width="160" height="160" viewBox="0 0 160 160" fill="none" xmlns="http://www.w3.org/2000/svg">\n'
                + DEFS.get(app, '') + f'\n<g transform="scale({k})">\n' + '\n'.join(m for m in mark if not m.startswith('<defs'))
                + '\n</g>\n' + badge(app, r, c) + '\n</svg>\n')
    t = THEMES[theme]
    cy = 80.5 if theme == 'light' else 79.5   # tâm lỗ giữa lệch 1px giữa 2 bản gốc
    out = [DEFS.get(app, ''),
           f'<circle cx="80" cy="80" r="78" fill="{t["disc"]}" stroke="{t["ring"]}" stroke-width="4"/>',
           f'<path d="{BOLT_TOP}" fill="{t["top"]}"/>',
           f'<path d="{BOLT_BOT}" fill="{t["bot"]}"/>',
           f'<circle cx="79.5" cy="{cy}" r="27.5" fill="{t["hole"]}"/>']
    if variant == 'A':
        out += [f'<path d="{d}" fill="{t["chevL"]}"/>' for d in CHEV_L]
        out += [f'<path d="{d}" fill="{t["chevR"]}"/>' for d in CHEV_R]
        out.append(badge(app, 23, 133))
    else:
        out.append(glyph(app, t['P'], t['S'], 79.5, cy, 1.3))
    return ('<svg width="160" height="160" viewBox="0 0 160 160" fill="none" xmlns="http://www.w3.org/2000/svg">\n'
            + '\n'.join(x for x in out if x) + '\n</svg>\n')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for app in GLYPHS:
        for v in ['A', 'B', 'CM', 'CL', 'R']:
            for th in THEMES:
                with open(os.path.join(OUT, f'{app}-{v}-{th}.svg'), 'w') as f:
                    f.write(logo(app, v, th))
    print('ok', len(os.listdir(OUT)), 'files')
