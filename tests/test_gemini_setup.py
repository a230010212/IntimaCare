# -*- coding: utf-8 -*-
"""
Gemini API 設定測試腳本
用於驗證 Google API key 是否正確設定
"""
import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

# 設定輸出編碼
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

# 載入 .env
load_dotenv()

print("=" * 60)
print("Gemini API 設定測試")
print("=" * 60)

# 檢查 API key
api_key = os.environ.get("GOOGLE_API_KEY")

if not api_key or api_key == "your_google_api_key_here":
    print("\n❌ 錯誤：未設定 Google API Key")
    print("\n請按照以下步驟設定：")
    print("1. 前往 https://aistudio.google.com/app/apikey")
    print("2. 建立 API Key")
    print("3. 將 API Key 填入 .env 檔案")
    print("\n詳細說明請參考 GEMINI_SETUP.md")
    sys.exit(1)

print(f"\n✓ API Key 已設定")
print(f"  前綴: {api_key[:20]}...")

# 測試 API 連線
print("\n正在測試 Gemini API 連線...")

try:
    # 配置 API
    genai.configure(api_key=api_key)

    # 初始化模型
    model = genai.GenerativeModel('gemini-2.5-flash')

    # 發送測試請求
    print("  發送測試請求到 Gemini 2.5 Flash...")
    response = model.generate_content("請用繁體中文說你好，並簡短介紹自己。")

    print("\n✓ API 連線成功！")
    print(f"\nGemini 回應：\n{response.text}")

    print("\n" + "=" * 60)
    print("測試完成！你的 Gemini API 已正確設定")
    print("現在可以啟動 FastAPI 服務器了：")
    print("  uvicorn main:app --reload")
    print("=" * 60)

except Exception as e:
    print(f"\n❌ API 連線失敗")
    print(f"錯誤類型: {type(e).__name__}")
    print(f"錯誤訊息: {str(e)}")
    print("\n可能的原因：")
    print("1. API Key 無效")
    print("2. 網路連線問題")
    print("3. API 配額已用盡")
    print("\n請檢查 API Key 或稍後再試")
    sys.exit(1)
