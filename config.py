import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    #DATABASE_URI=os.getenv("DATABASE_URI","project-management.db")
    SQLALCHEMY_DATABASE_URI=os.getenv("SQLALCHEMY_DATABASE_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG=False
    TESTING=False

class DevelopmentConfig(Config):
    DEBUG=True

class TestingConfig(Config):
    TESTING=True
    #DATABASE_URI="file:testdb?mode=memory&cache=shared"
    SQLALCHEMY_DATABASE_URI=os.getenv("TEST_DATABASE_URI")
