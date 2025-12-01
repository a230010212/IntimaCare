# -*- coding: utf-8 -*-
import os
from dotenv import load_dotenv
import anthropic

# 載入 .env
load_dotenv()

# 檢查 API key
api_key = os.environ.get("ANTHROPIC_API_KEY")
print(f"API Key 已設定: {'是' if api_key else '否'}")
if api_key:
    print(f"API Key 前綴: {api_key[:15]}...")

# 嘗試呼叫 API
try:
    client = anthropic.Anthropic(api_key=api_key)

    print("\n正在呼叫 Claude API...")
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=100,
        messages=[{"role": "user", "content": "Hello, respond in Traditional Chinese please."}]
    )

    print(f"\n✓ API 呼叫成功！")
    print(f"回應: {response.content[0].text}")

except Exception as e:
    print(f"\n✗ API 呼叫失敗")
    print(f"錯誤類型: {type(e).__name__}")
    print(f"錯誤訊息: {str(e)}")
