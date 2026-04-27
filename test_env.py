from dotenv import load_dotenv
import os

load_dotenv()

gemini_key = os.getenv("GEMINI_API_KEY")
claude_key = os.getenv("ANTHROPIC_API_KEY")

print("Gemini 키 길이:", len(gemini_key) if gemini_key else "없음")
print("Claude 키 길이:", len(claude_key) if claude_key else "없음")
print("Gemini 키 앞 8자리:", gemini_key[:8] if gemini_key else "없음")
print("Claude 키 앞 8자리:", claude_key[:8] if claude_key else "없음")