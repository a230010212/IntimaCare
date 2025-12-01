# -*- coding: utf-8 -*-
import requests
import json
import sys

# 設定輸出編碼
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

url = "http://localhost:8000/chat"

print("=" * 60)
print("IntimaCare AI 系統 - Claude API 測試")
print("=" * 60)

# 測試案例 1：資訊不足（應該觸發追問）
print("\n[測試 1] 資訊不足的初次諮詢")
test1 = {
    "history": [],
    "user_input": "我下面不舒服"
}
response1 = requests.post(url, json=test1)
result1 = response1.json()
print(f"狀態碼: {response1.status_code}")
print(f"AI 回覆:\n{result1['reply']}\n")

# 測試案例 2：完整症狀（念珠菌）
print("\n[測試 2] 念珠菌症狀（完整資訊）")
test2 = {
    "history": [],
    "user_input": "我最近下面很癢，而且有白色豆腐渣狀的分泌物"
}
response2 = requests.post(url, json=test2)
result2 = response2.json()
print(f"狀態碼: {response2.status_code}")
print(f"AI 回覆:\n{result2['reply']}\n")
print(f"檢索到的知識庫文檔數: {len(result2['retrieved_docs'])}")
print(f"提取的症狀:")
print(f"  - 分泌物顏色: {result2['updated_state']['symptoms']['discharge_color']}")
print(f"  - 分泌物質地: {result2['updated_state']['symptoms']['discharge_texture']}")
print(f"  - 感覺: {result2['updated_state']['symptoms']['sensation']}")

# 測試案例 3：細菌性陰道炎
print("\n[測試 3] 細菌性陰道炎症狀")
test3 = {
    "history": [],
    "user_input": "分泌物有魚腥味"
}
response3 = requests.post(url, json=test3)
result3 = response3.json()
print(f"狀態碼: {response3.status_code}")
print(f"檢索到的知識庫文檔數: {len(result3['retrieved_docs'])}")
print(f"AI 回覆 (前200字):\n{result3['reply'][:200]}...\n")

print("=" * 60)
print("測試完成！Claude API 串接成功運作！")
print("=" * 60)
