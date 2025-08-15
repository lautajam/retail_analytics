import os

class Settings:
    PROJECT_NAME: str = "Retail Analytics API"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@db:5432/retail_analytics")

settings = Settings()
