# Logo Hub

Trang xem logo các app cá nhân. Bấm vào logo → mở repo GitHub của app; bấm nút ⬇ → tải logo.

## Thêm app mới
1. Bỏ file logo (svg/png) vào `logos/`.
2. Thêm một mục vào `apps.json`:
   ```json
   { "name": "Tên app", "description": "Mô tả ngắn", "repo": "https://github.com/user/repo", "logo": "logos/ten-app.svg" }
   ```
3. Commit & push.

## Chạy local
```
python3 -m http.server 8000
```
Mở http://localhost:8000

## Deploy
GitHub repo → Settings → Pages → Branch `main` / root.
