from community_board_project.settings import *

# 테스트 환경 설정
SECRET_KEY = "test-secret-key"

DEBUG = True

ALLOWED_HOSTS = [
    "testserver",
    "localhost",
]

# 테스트용 데이터베이스
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}