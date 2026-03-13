# 12-factor config (env vars only)
import os

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///db.sqlite3')
    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev')
    DEBUG = os.getenv('DEBUG', 'false').lower() == 'true'
