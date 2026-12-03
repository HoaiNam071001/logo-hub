# Logo Hub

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
