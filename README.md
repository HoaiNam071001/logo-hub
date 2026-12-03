# Logo Hub

React + Vite. Xem logo các app cá nhân: bấm logo → mở repo GitHub, bấm ⬇ → tải logo.

## Chạy
```
npm install
npm run dev      # http://localhost:5173
npm run build    # ra thư mục dist/
```

## Thêm app mới
1. Bỏ file logo vào `public/logos/`.
2. Thêm mục vào `src/apps.json` (`logoDark` là tuỳ chọn, bản cho nền tối):
   ```json
   { "name": "Tên app", "description": "Mô tả", "repo": "https://github.com/user/repo", "logo": "logos/ten-app.svg", "logoDark": "logos/ten-app-dark.svg" }
   ```

## Cấu trúc
- `src/App.jsx` – trang chính + tìm kiếm
- `src/LogoCard.jsx` – thẻ logo
- `src/apps.json` – dữ liệu
- `public/logos/` – file logo
