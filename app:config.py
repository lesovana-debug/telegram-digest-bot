import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    BOT_USERNAME = os.getenv("BOT_USERNAME")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./test.db")
    DEFAULT_TIMEZONE = os.getenv("DEFAULT_TIMEZONE", "Europe/Berlin")
    TRANSCRIBE_BACKEND = os.getenv("TRANSCRIBE_BACKEND", "local")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    FFMPEG_PATH = os.getenv("FFMPEG_PATH", "ffmpeg")
    MEDIA_DIR = os.getenv("MEDIA_DIR", "./media")
    MAX_MEDIA_SIZE_MB = int(os.getenv("MAX_MEDIA_SIZE_MB", 50))
    DEFAULT_DIGEST_TIME = os.getenv("DEFAULT_DIGEST_TIME", "19:00")
    DIGEST_MAX_LENGTH = int(os.getenv("DIGEST_MAX_LENGTH", 4000))
    ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x]

config = Config()