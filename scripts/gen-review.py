"""Sinh trang review public/review/index.html từ logo trong public/review/svg (chạy gen-concepts.py trước)."""
import os

ROOT = os.path.join(os.path.dirname(__file__), '..', 'public', 'review')

APPS = [
    # key, tên, logo gốc (trong public/), yếu tố phụ, lý do, màu huy hiệu
    ('english-app', 'English App', 'logos/english-app-light.svg', 'Chữ <b>Aa</b>', 'học ngôn ngữ, đọc ra ngay là app chữ / từ vựng.', 'Cam hổ phách <code>#D97706</code>, từ gradient icon app hiện tại.'),
    ('wallio', 'Wallio', 'logos/wallio.svg', '<b>Ví</b> có túi thẻ', 'quản lý thu chi, ví là hình quen nhất cho tiền cá nhân.', 'Vàng <code>#EAB308</code>, icon nâu đậm: màu đồng tiền. <i>Đổi từ xanh lục</i> để khỏi trùng Lịch Việt.'),
    ('travel-planner', 'Travel Planner', 'logos/travel-planner.svg', '<b>Ghim bản đồ</b>', 'app xoay quanh địa điểm và bản đồ.', 'Gradient indigo → violet → fuchsia, đúng brand của app.'),
    ('ghosthand', 'Ghosthand', 'logos/ghosthand.svg', '<b>Con trỏ chuột</b> + tia click', 'tự động click theo kịch bản.', 'Xanh mòng két <code>#0D9488</code>. <i>Đổi từ xám đá</i> để khỏi trùng nền tối của DevDeck.'),
    ('wisp', 'Wisp (flash-app)', 'logos/wisp-icon.png', '<b>Quả địa cầu</b>', 'trình duyệt; giữ ý huy hiệu địa cầu đang có.', 'Đỏ hồng <code>#E11D48</code>. <i>Đổi từ cam</i> để khỏi trùng English App.'),
    ('viet-cal', 'Lịch Việt (viet-cal)', 'logos/viet-cal.svg', '<b>Tờ lịch</b> + trăng khuyết', 'lịch Dương và lịch Âm; trăng khuyết nói phần "Âm".', 'Gradient xanh lá <code>#48E596 → #087A46</code>, đúng icon app hiện tại.'),
    ('dev-deck', 'DevDeck', '', '<b>Cột biểu đồ</b>', 'dashboard token AI và trạng thái git.', 'Nền tối <code>#1C1E21</code> + cột xanh <code>#30CF43</code>, đúng giao diện tối và accent của DevDeck.'),
]
SMALL = [48, 32, 16]


def fig(src, cap, dark=False):
    return f'<figure class="{"dk" if dark else "lt"}"><img src="{src}" alt="{cap}"><figcaption>{cap}</figcaption></figure>'


def app_section(key, name, orig, el, why, color):
    o = fig('../logos/old/' + orig.split('/')[-1], 'Bản gốc') if orig else '<figure class="lt none"><div>Chưa có logo</div><figcaption>Bản gốc</figcaption></figure>'
    row = o + ''.join(fig(f'svg/{key}-{v}-{th}.svg', f'{lbl} · {th}', th == 'dark')
                      for v, lbl in (('CM', 'Vừa'), ('CL', 'Lớn')) for th in ('light', 'dark'))
    small = ''.join(f'<span class="sz"><b>{lbl}</b>' + ''.join(f'<img src="svg/{key}-{v}-light.svg" width="{s}" height="{s}">' for s in SMALL) + '</span>'
                    for v, lbl in (('A', 'A cũ'), ('CM', 'Vừa'), ('CL', 'Lớn')))
    return f'''<section id="{key}"><h2>{name}</h2><div class="row">{row}</div><div class="meta">
<p><span>Yếu tố phụ</span>{el}: {why}</p><p><span>Màu huy hiệu</span>{color}</p>
<p class="sm"><span>Cỡ nhỏ (48 · 32 · 16)</span>{small}</p></div></section>'''


def strip(variant, theme, sizes):
    rows = ''
    for s in sizes:
        rows += f'<div class="strip-row"><em>{s}px</em>' + ''.join(
            f'<img src="svg/{k}-{variant}-{theme}.svg" width="{s}" height="{s}" title="{n}">' for k, n, *_ in APPS) + '</div>'
    return rows


def page():
    sections = ''.join(app_section(*a) for a in APPS)
    lineup = ''.join(f'<div class="lineup"><h3>{lbl}</h3><div class="dock lt">{strip(v, "light", [64, 32, 16])}</div>'
                     f'<div class="dock dk">{strip(v, "dark", [64, 32, 16])}</div></div>'
                     for v, lbl in (('CM', 'Vừa'), ('CL', 'Lớn')))
    names = ''.join(f'<span>{n}</span>' for _, n, *_ in APPS)
    return f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Review: thiết kế lại logo (v2)</title>
<style>
:root{{--fg:#111827;--mu:#6b7280;--bd:#e5e7eb;--ink:#3C36A8}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.55 system-ui,sans-serif;color:var(--fg);background:#f6f7f9}}
.wrap{{max-width:1100px;margin:0 auto;padding:32px 20px 64px}}
h1{{margin:0 0 4px;font-size:1.7rem}}h2{{margin:0 0 14px;font-size:1.2rem}}h3{{margin:0 0 8px;font-size:1rem}}
.lead{{color:var(--mu);margin:0 0 24px}}
.box,section{{background:#fff;border:1px solid var(--bd);border-radius:16px;padding:20px 22px;margin-bottom:20px}}
.box ul{{margin:0;padding-left:20px}}
.row{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}}
figure{{margin:0;border-radius:12px;border:1px solid var(--bd);padding:14px 10px 8px;text-align:center}}
.lt{{background:#fff}}.dk{{background:#0f1115;border-color:#0f1115;color:#d1d5db}}
figure img{{width:100%;max-width:150px;aspect-ratio:1;object-fit:contain}}
figure.none div{{aspect-ratio:1;display:grid;place-items:center;color:var(--mu);border:2px dashed var(--bd);border-radius:50%;max-width:150px;margin:0 auto;font-size:.85rem}}
figcaption{{font-size:.8rem;margin-top:6px;opacity:.8}}
.meta{{margin-top:14px;display:grid;gap:6px}}.meta p{{margin:0}}
.meta>p>span{{display:inline-block;min-width:170px;color:var(--mu);font-size:.85rem}}
.sm{{display:flex;align-items:center;gap:18px;flex-wrap:wrap}}
.sz{{display:inline-flex;align-items:center;gap:8px}}.sz b{{font-weight:500;font-size:.8rem;color:var(--mu)}}
code{{font-size:.85em;background:#f3f4f6;padding:1px 5px;border-radius:4px}}
.lineup{{margin-top:14px}}.dock{{border-radius:12px;padding:12px 14px;margin-bottom:8px;border:1px solid var(--bd)}}
.strip-row{{display:flex;align-items:center;gap:14px;margin:6px 0}}.strip-row em{{width:42px;font-size:.75rem;font-style:normal;opacity:.6}}
.names{{display:flex;gap:14px;flex-wrap:wrap;font-size:.8rem;color:var(--mu)}}
.anat{{display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:center}}
.anat img{{width:200px}}
@media(max-width:800px){{.row{{grid-template-columns:repeat(2,1fr)}}.anat{{grid-template-columns:1fr}}}}
</style></head><body><div class="wrap">
<h1>Thiết kế lại logo: bản review v2</h1>
<p class="lead">7 app · kết hợp A + B, huy hiệu to hơn để phân biệt ở cỡ nhỏ · thêm Lịch Việt · bản nháp, chưa áp dụng vào app nào.</p>

<div class="box anat"><img src="svg/viet-cal-CL-light.svg" alt="">
<div><h3>Cách ghép A + B</h3><ul>
<li><b>Mark gốc</b> (vòng tròn + hai nửa tia sét) giữ đúng path cũ, chỉ thu nhỏ và đẩy về góc trên trái để nhường chỗ.</li>
<li><b>Lỗ giữa (từ B)</b>: thay <code>&lt;&gt;</code> bằng biểu tượng app, hai tông <code>#3C36A8</code> / <code>#5AAEFF</code> như cũ. Nhìn lớn thì đọc được ở đây.</li>
<li><b>Huy hiệu (từ A)</b>: cùng biểu tượng, phóng to, mỗi app một màu riêng. Nhìn nhỏ thì phân biệt bằng màu và hình ở đây.</li>
<li>Hai cỡ để chọn: <b>Vừa</b> (mark 88%, huy hiệu đường kính 62 / 160) và <b>Lớn</b> (mark 82%, huy hiệu 74 / 160).</li>
</ul></div></div>

<div class="box"><h3>Thử phân biệt cả bộ ở cỡ nhỏ</h3>
<div class="names">{names}</div>{lineup}
<p style="margin:6px 0 0;color:var(--mu);font-size:.85rem">Đây là phép thử chính: ở 16–32px, app nào cũng phải nhận ra được chỉ bằng màu huy hiệu.</p></div>

{sections}

<div class="box"><h3>Được / mất</h3><ul>
<li><b>Được:</b> ở 16–32px vẫn phân biệt được 7 app bằng màu huy hiệu (bản A cũ thì gần như giống nhau). Nhìn lớn có biểu tượng cả ở giữa lẫn huy hiệu.</li>
<li><b>Mất:</b> mất <code>&lt;&gt;</code> ở giữa. Huy hiệu che phần cuối nhánh tia sét dưới; cỡ Lớn che nhiều hơn cỡ Vừa.</li>
<li><b>Đổi màu so với bản trước</b> để 7 màu không trùng: Wallio sang vàng, Ghosthand sang xanh mòng két, Wisp sang đỏ hồng.</li>
</ul></div>

<div class="box"><h3>Cần bạn chốt</h3><ul>
<li>Cỡ huy hiệu: <b>Vừa</b> hay <b>Lớn</b>.</li>
<li>Màu huy hiệu từng app, nhất là 3 màu đã đổi (Wallio, Ghosthand, Wisp).</li>
<li>Biểu tượng từng app có đúng ý chưa (Ghosthand: con trỏ hay bóng ma; DevDeck: biểu đồ hay nhánh git).</li>
</ul></div>

<div class="box"><h3>Ghi chú</h3><ul>
<li><code>viet-cal/public/apple-touch-icon.png</code> trông như bị cắt: chỉ thấy góc nền xanh và một mép vòng tròn. Nên xuất lại khi thay logo.</li>
<li>Sau khi chốt: xuất cho mỗi app bản light / dark, icon app nền vuông bo góc, favicon, PNG 192 / 512 / 1024; thay vào từng repo và Logo Hub.</li>
<li>Logo sinh bằng <code>scripts/gen-concepts.py</code>, trang này bằng <code>scripts/gen-review.py</code>.</li>
</ul></div>
</div></body></html>'''


if __name__ == '__main__':
    with open(os.path.join(ROOT, 'index.html'), 'w') as f:
        f.write(page())
    print('ok')
