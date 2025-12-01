import requests
import json

# 測試 Claude API 串接
url = "http://localhost:8000/chat"

# 測試案例：提供完整症狀（念珠菌）
test_case = {
    "history": [],
    "user_input": "我最近下面很癢，而且有白色豆腐渣狀的分泌物"
}

print("=== 測試 Claude API 串接 ===")
print(f"用戶輸入: {test_case['user_input']}\n")

try:
    response = requests.post(url, json=test_case, timeout=30)

    if response.status_code == 200:
        result = response.json()
        print("✅ API 呼叫成功！\n")
        print(f"AI 回覆:\n{result['reply']}\n")
        print(f"\n檢索到的文檔數量: {len(result['retrieved_docs'])}")
        print(f"\n提取的症狀特徵:")
        print(f"  - 顏色: {result['updated_state']['symptoms']['discharge_color']}")
        print(f"  - 質地: {result['updated_state']['symptoms']['discharge_texture']}")
        print(f"  - 感覺: {result['updated_state']['symptoms']['sensation']}")
    else:
        print(f"❌ API 呼叫失敗")
        print(f"狀態碼: {response.status_code}")
        print(f"錯誤訊息: {response.text}")

except requests.exceptions.Timeout:
    print("❌ 請求超時（可能是 API key 無效或網路問題）")
except Exception as e:
    print(f"❌ 發生錯誤: {str(e)}")
