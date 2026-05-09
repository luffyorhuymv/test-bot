# Discord Video Downloader Bot

Bot Discord hỗ trợ tải video từ các nền tảng mạng xã hội như TikTok, YouTube, Facebook, Twitter, v.v. sử dụng thư viện `yt-dlp`.

## 🚀 Tính năng nổi bật
- **Tải video đa nền tảng**: Sử dụng lệnh slash `/download [url]`.
- **Điều khiển trạng thái**: Lệnh slash `/status` để đổi trạng thái bot (Online/Idle/DND) và hoạt động.
- **Tự động cấu hình**: Tự động hỏi và lưu Token vào `.env` nếu chưa có.
- **Tự động dọn dẹp**: Xóa file video sau khi gửi để tiết kiệm bộ nhớ.
- **Giới hạn dung lượng**: Mặc định 25MB (phù hợp cho server không có Nitro).

## 🛠️ Cài đặt & Chạy bot

1. **Tải mã nguồn**:
   ```bash
   git clone https://github.com/ghicv843-cmd/test-discord.git
   cd test-discord
   ```

2. **Cài đặt thư viện**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Chạy bot**:
   ```bash
   python main.py
   ```
   *Lần đầu chạy, bot sẽ yêu cầu bạn nhập Discord Bot Token nếu bạn chưa tạo tệp `.env`.*

## 📖 Hướng dẫn sử dụng
1. Mời bot vào server của bạn với các quyền: `Slash Commands`, `Send Files`, `Read Messages`.
2. Dùng lệnh `/download` và dán link video để tải.
3. Dùng lệnh `/status` (chỉ dành cho Admin) để đổi trạng thái hiển thị của bot.
4. Dùng lệnh prefix `!sync` để đồng bộ lại các lệnh slash nếu cần.

## 📦 Triển khai VPS (24/7)
Xem chi tiết hướng dẫn cài đặt FFmpeg và chạy bot bằng PM2 trong mã nguồn để bot hoạt động ổn định 24/7.

---
**Link Repository**: [https://github.com/ghicv843-cmd/test-discord.git](https://github.com/ghicv843-cmd/test-discord.git)
