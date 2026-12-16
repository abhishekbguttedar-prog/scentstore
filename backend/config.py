import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "development-only-change-me")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "5432"))
    DB_NAME = os.getenv("DB_NAME", "scentstore")
    DB_USER = os.getenv("DB_USER", "scentstore")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "scentstore_dev_password")
