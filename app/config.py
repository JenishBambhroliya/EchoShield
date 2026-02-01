import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Support multiple API keys (comma-separated)
    API_KEYS: str = os.getenv("API_KEYS", "sk_test_123456789")
    MODEL_DIR: str = os.getenv("MODEL_DIR", "weights")
    DEVICE: str = os.getenv("DEVICE", "cpu")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"

    @property
    def API_KEY(self):
        # For backward compatibility
        return self.API_KEYS.split(",")[0].strip()
    
    def get_valid_keys(self):
        return [key.strip() for key in self.API_KEYS.split(",")]

    class Config:
        env_file = ".env"

settings = Settings()
