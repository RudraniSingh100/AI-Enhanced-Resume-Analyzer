import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'local-development-only-secret'
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    OPENAI_MODEL = os.environ.get('OPENAI_MODEL')
