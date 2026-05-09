import os
import discord
from discord.ext import commands
from discord import app_commands
import yt_dlp
import asyncio
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Ensure downloads directory exists
DOWNLOAD_DIR = "downloads"
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

async def download_video(url):
    """Downloads a video using yt-dlp and returns the file path."""
    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'outtmpl': f'{DOWNLOAD_DIR}/%(id)s.%(ext)s',
        'max_filesize': 25 * 1024 * 1024,  # Limit to 25MB for Discord upload (non-nitro)
        'quiet': True,
        'no_warnings': True,
    }
    
    def extract_info():
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            return ydl.extract_info(url, download=True)

    # Run blocking yt-dlp in a thread
    loop = asyncio.get_event_loop()
    try:
        info = await loop.run_in_executor(None, extract_info)
        return ydl.prepare_filename(info)
    except Exception as e:
        print(f"Error downloading: {e}")
        return str(e)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(e)

@bot.tree.command(name="download", description="Tải video từ mạng xã hội (TikTok, YouTube, Facebook...)")
@app_commands.describe(url="Đường dẫn video cần tải")
async def download(interaction: discord.Interaction, url: str):
    await interaction.response.defer()
    
    # Basic URL validation
    if not re.match(r'https?://', url):
        await interaction.followup.send("Vui lòng cung cấp một đường dẫn hợp lệ!")
        return

    await interaction.followup.send(f"Đang xử lý video từ: {url}...")
    
    file_path = await download_video(url)
    
    if os.path.exists(file_path):
        try:
            file = discord.File(file_path)
            await interaction.followup.send(content="Đây là video của bạn:", file=file)
            # Cleanup
            os.remove(file_path)
        except Exception as e:
            await interaction.followup.send(f"Có lỗi khi gửi file: {e}")
            if os.path.exists(file_path):
                os.remove(file_path)
    else:
        await interaction.followup.send(f"Không thể tải video. Lỗi: {file_path}")

@bot.tree.command(name="status", description="Thay đổi trạng thái hoạt động của bot")
@app_commands.describe(
    status="Trạng thái hiển thị (Online, Idle, DND)",
    activity_type="Loại hoạt động (Playing, Listening, Watching)",
    text="Nội dung hoạt động"
)
@app_commands.choices(status=[
    app_commands.Choice(name="Online", value="online"),
    app_commands.Choice(name="Chờ (Idle)", value="idle"),
    app_commands.Choice(name="Đừng làm phiền (DND)", value="dnd"),
], activity_type=[
    app_commands.Choice(name="Đang chơi (Playing)", value="playing"),
    app_commands.Choice(name="Đang nghe (Listening)", value="listening"),
    app_commands.Choice(name="Đang xem (Watching)", value="watching"),
])
async def status(interaction: discord.Interaction, status: str, activity_type: str, text: str):
    if not interaction.user.guild_permissions.administrator:
        await interaction.response.send_message("Bạn cần quyền Administrator để dùng lệnh này!", ephemeral=True)
        return

    # Xác định trạng thái
    discord_status = discord.Status.online
    if status == "idle": discord_status = discord.Status.idle
    elif status == "dnd": discord_status = discord.Status.dnd

    # Xác định loại hoạt động
    act = None
    if activity_type == "playing":
        act = discord.Game(name=text)
    elif activity_type == "listening":
        act = discord.Activity(type=discord.ActivityType.listening, name=text)
    elif activity_type == "watching":
        act = discord.Activity(type=discord.ActivityType.watching, name=text)

    await bot.change_presence(status=discord_status, activity=act)
    await interaction.response.send_message(f"Đã cập nhật trạng thái thành: **{status}** - {activity_type} **{text}**")

@bot.command()
async def sync(ctx):
    """Sync slash commands manually."""
    if ctx.author.guild_permissions.administrator:
        synced = await bot.tree.sync()
        await ctx.send(f"Đã đồng bộ {len(synced)} lệnh slash.")
    else:
        await ctx.send("Bạn không có quyền sử dụng lệnh này.")

if __name__ == "__main__":
    if TOKEN == "YOUR_BOT_TOKEN_HERE" or not TOKEN:
        print("--- Cấu hình Discord Bot Token ---")
        new_token = input("Vui lòng nhập DISCORD_TOKEN của bạn: ").strip()
        if new_token:
            # Lưu vào file .env
            with open(".env", "w", encoding="utf-8") as f:
                f.write(f"DISCORD_TOKEN={new_token}")
            TOKEN = new_token
            print("Đã lưu token vào tệp .env thành công!")
        else:
            print("Lỗi: Bạn chưa nhập token. Bot không thể khởi động.")
            exit(1)
    
    bot.run(TOKEN)
