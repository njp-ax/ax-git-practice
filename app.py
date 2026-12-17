from dotenv import load_dotenv
import os

# .env 파일 불러오기
load_dotenv()

# 환경변수 읽기
api_key = os.getenv("OPENAI_API_KEY")
app_env = os.getenv("APP_ENV")

print("API 키 설정 여부:", bool(api_key))
print("실행 환경:", app_env)