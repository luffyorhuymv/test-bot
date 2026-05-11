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

Để bot chạy liên tục trên VPS (Ubuntu/Linux), bạn nên sử dụng **PM2** hoặc **Systemd**.

### 1. Cài đặt các công cụ cần thiết (Ubuntu)
```bash
sudo apt update && sudo apt install ffmpeg python3-pip -y
pip install -r requirements.txt
```

### 2. Chạy bot bằng PM2 (Khuyên dùng)
PM2 giúp bot tự khởi động lại nếu bị crash hoặc khi VPS khởi động lại.

- **Cài đặt PM2**:
  ```bash
  sudo apt install nodejs npm -y
  sudo npm install pm2 -g
  ```

- **Chạy bot**:
  ```bash
  pm2 start main.py --name "discord-bot" --interpreter python3
  ```

- **Tự động chạy khi VPS reboot**:
  ```bash
  pm2 save
  pm2 startup
  ```
  *(Sau khi chạy lệnh startup, hãy copy và chạy lệnh mà terminal hiển thị để hoàn tất).*

### 3. Chạy bot bằng Screen (Đơn giản)
Nếu không muốn cài PM2:
```bash
screen -S bot
python3 main.py
# Nhấn Ctrl + A + D để thoát ra mà bot vẫn chạy.
# Để quay lại: screen -r bot
```

---
**Link Repository**: [https://github.com/luffyorhuymv/test-bot.git](https://github.com/luffyorhuymv/test-bot.git)
