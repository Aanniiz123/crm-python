
import os

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file


### This is the class for importing the settings from the .env file.
class Settings:

    DATABASE_URL: str = os.getenv("DATABASE_URL")


settings = Settings()

