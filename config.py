import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_UI_URL = os.getenv("BASE_UI_URL")
    USER_EMAIL = os.getenv("USER_EMAIL")
    USER_PASSWORD = os.getenv("USER_PASSWORD")
    EXPLICIT_WAIT_TIMEOUT = os.getenv("EXPLICIT_WAIT_TIMEOUT", 10)
    HEADLESS_MODE = os.getenv("HEADLESS_MODE", "True").lower() in ("true", "1", "t")
