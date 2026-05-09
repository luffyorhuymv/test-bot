# Discord Video Downloader Bot

Bot Discord hỗ trợ tải video từ các nền tảng mạng xã hội như TikTok, YouTube, Facebook, Twitter, v.v. sử dụng thư viện `yt-dlp`.

## Tính năng
- Tải video qua lệnh slash `/download [url]`.
- Hỗ trợ đa nền tảng (bất kỳ trang web nào `yt-dlp` hỗ trợ).
- Tự động xóa file sau khi gửi để tiết kiệm bộ nhớ.
- Giới hạn kích thước file (mặc định 25MB cho người dùng không có Nitro).

## Yêu cầu
- Python 3.8 trở lên.
- FFmpeg (để xử lý video tốt hơn, mặc dù `yt-dlp` có thể chạy không cần nó cho một số định dạng).

## Cài đặt

1. Cài đặt các thư viện cần thiết:
   ```bash
   pip install discord.py yt-dlp python-dotenv
   ```

2. Tạo một ứng dụng bot tại [Discord Developer Portal](https://discord.com/developers/applications).
3. Lấy **Bot Token** và bật **Message Content Intent** trong phần Bot.
4. Mở tệp `.env` và thay thế `YOUR_BOT_TOKEN_HERE` bằng token của bạn.

## Cách đưa code lên GitHub

1. **Tạo Repository mới** trên [GitHub](https://github.com/new).
2. **Khởi tạo Git và đẩy code lên**:
   Mở terminal tại thư mục bot và chạy các lệnh sau:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin <link-repo-github-cua-ban>
   git push -u origin main
   ```

## Cách chạy bot (Sau khi tải từ GitHub)

Nếu bạn tải code về máy mới hoặc VPS từ GitHub:

1. **Tải mã nguồn**:
   ```bash
   git clone <link-repo-cua-ban>
   cd <thu-muc-bot>
   ```

2. **Cài đặt thư viện**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Cấu hình Token**:
   - Tạo file `.env` (vì GitHub không lưu file này do bảo mật).
   - Dán `DISCORD_TOKEN=your_token_here` vào.

4. **Lệnh chạy bot**:
   ```bash
   python main.py
   ```

## Triển khai trên VPS (Linux - Ubuntu/Debian)

Để bot chạy 24/7 trên VPS, hãy làm theo các bước sau:

### 1. Cài đặt môi trường
Cập nhật hệ thống và cài đặt Python, pip cùng FFmpeg (quan trọng để xử lý video):
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip ffmpeg git -y
```

### 2. Tải mã nguồn lên VPS
Bạn có thể dùng Git hoặc SFTP. Nếu dùng Git:
```bash
git clone <link-repo-cua-ban>
cd <thu-muc-bot>
```

### 3. Cài đặt thư viện
```bash
pip3 install -r requirements.txt
```
*(Nếu chưa có file requirements.txt, hãy chạy: `pip3 install discord.py yt-dlp python-dotenv`)*

### 4. Cấu hình Token
Tạo file `.env` và dán token vào:
```bash
nano .env
# Dán dòng sau vào: DISCORD_TOKEN=your_token_here
# Nhấn Ctrl+O, Enter để lưu và Ctrl+X để thoát.
```

### 5. Chạy bot duy trì 24/7
Nên sử dụng **PM2** hoặc **Systemd** để bot tự khởi động lại nếu bị crash.

#### Cách 1: Sử dụng PM2 (Khuyên dùng)
1. Cài đặt Node.js và PM2:
   ```bash
   sudo apt install nodejs npm -y
   sudo npm install pm2 -g
   ```
2. Chạy bot với PM2:
   ```bash
   pm2 start main.py --name "discord-bot" --interpreter python3
   ```
3. Thiết lập tự khởi động cùng VPS:
   ```bash
   pm2 save
   pm2 startup
   ```

#### Cách 2: Sử dụng Systemd
Tạo file service: `sudo nano /etc/systemd/system/discord-bot.service`
```ini
[Unit]
Description=Discord Video Downloader Bot
After=network.target

[Service]
User=root
WorkingDirectory=/path/to/your/bot
ExecStart=/usr/bin/python3 main.py
Restart=always

[Install]
WantedBy=multi-user.target
```
Sau đó chạy:
```bash
sudo systemctl enable discord-bot
sudo systemctl start discord-bot
```

## Lưu ý
- Đảm bảo VPS có đủ băng thông và dung lượng trống để tải video tạm thời.
- Nếu gặp lỗi `FFmpeg not found`, hãy kiểm tra lại bước 1.
