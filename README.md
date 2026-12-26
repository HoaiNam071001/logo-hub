# Logo Hub

Nơi lưu bản chuẩn logo các app cá nhân. Xem online: https://hoainam071001.github.io/logo-hub/

Link trực tiếp tới file logo: `https://hoainam071001.github.io/logo-hub/logos/<app>/<kiểu>.svg`
(vd `logos/wallio/logo.svg`). Dùng cho README / profile / bài viết; **app thì giữ bản copy trong repo của nó** (xem mục Đồng bộ).

React + Vite. Xem logo các app cá nhân: bấm app → modal tất cả logo, tải SVG/PNG, có link repo GitHub.

## Chạy
```
npm install
npm run dev      # http://localhost:5173
npm run build    # ra thư mục dist/
```

## Thêm app mới
1. Bỏ các file SVG vào `public/logos/`.
2. Thêm mục vào `src/apps.json`:
   ```json
   {
     "name": "Tên app", "description": "Mô tả", "repo": "https://github.com/user/repo",
     "logos": [
       { "label": "Logo (light)", "theme": "light", "svg": "logos/x-light.svg" },
       { "label": "Logo (dark)", "theme": "dark", "svg": "logos/x-dark.svg" }
     ]
   }
   ```
   `theme`: `light` | `dark` | `any` (quyết định nền xem trước). Bấm app → modal có tất cả logo, tải SVG hoặc PNG (PNG được vẽ từ SVG, chọn kích thước 64–4096px trong modal; logo chỉ có PNG thì dùng `"png": "logos/x.png"` thay cho `svg`, khi đó không có nút tải SVG).

## Cấu trúc
- `src/App.jsx` – trang chính + tìm kiếm
- `src/LogoCard.jsx` – thẻ app
- `src/AppModal.jsx` – modal tất cả logo + tải SVG/PNG
- `src/download.js` – tải SVG, xuất PNG
- `src/apps.json` – dữ liệu
- `public/logos/` – file logo

## Thiết kế & đồng bộ logo vào các app
- `scripts/gen-concepts.py` – định nghĩa logo: đĩa tròn màu của app + mark chung (tia sét) mờ phía sau + biểu tượng app ở trên (bản `R`; màu ở `CORE`, độ mờ ở `MARK_OPACITY`).
- `scripts/export-final.py` – xuất bộ cuối vào `public/logos/<app>/`.
  `--apply` ghi đè đúng các file logo / favicon / PWA / .ico / .icns trong repo từng app (thư mục cùng cấp `../`, danh sách ở `TARGETS`). Cần `npm install` (sharp) để xuất PNG.
- `scripts/gen-review.py` – trang review `public/review/`.
