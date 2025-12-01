import requests
import json

# 測試 API endpoint
url = "http://localhost:8000/chat"

# 測試案例 1：初次諮詢（資訊不足，應該觸發追問）
test_case_1 = {
    "history": [],
    "user_input": "我下面不舒服"
}

print("=== 測試案例 1：初次諮詢（資訊不足）===")
response = requests.post(url, json=test_case_1)
print(f"狀態碼: {response.status_code}")
print(f"回應:\n{json.dumps(response.json(), ensure_ascii=False, indent=2)}\n")

# 測試案例 2：提供完整症狀（念珠菌）
test_case_2 = {
    "history": [],
    "user_input": "我最近下面很癢，而且有白色豆腐渣狀的分泌物"
}

print("=== 測試案例 2：念珠菌症狀 ===")
response = requests.post(url, json=test_case_2)
print(f"狀態碼: {response.status_code}")
result = response.json()
print(f"AI 回覆:\n{result['reply']}\n")
print(f"檢索到的文檔數量: {len(result['retrieved_docs'])}")
print(f"提取的症狀特徵:")
print(f"  - 顏色: {result['updated_state']['symptoms']['discharge_color']}")
print(f"  - 質地: {result['updated_state']['symptoms']['discharge_texture']}")
print(f"  - 感覺: {result['updated_state']['symptoms']['sensation']}\n")

# 測試案例 3：細菌性陰道炎
test_case_3 = {
    "history": [],
    "user_input": "分泌物有魚腥味，而且是灰色的"
}

print("=== 測試案例 3：細菌性陰道炎症狀 ===")
response = requests.post(url, json=test_case_3)
print(f"狀態碼: {response.status_code}")
result = response.json()
print(f"AI 回覆:\n{result['reply']}\n")

# 測試案例 4：尿道炎
test_case_4 = {
    "history": [],
    "user_input": "排尿時會痛，而且一直想上廁所"
}

print("=== 測試案例 4：尿道炎症狀 ===")
response = requests.post(url, json=test_case_4)
print(f"狀態碼: {response.status_code}")
result = response.json()
print(f"AI 回覆:\n{result['reply']}\n")
