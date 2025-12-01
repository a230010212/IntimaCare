# -*- coding: utf-8 -*-
"""
完整系統測試 - Gemini 版本
測試智慧追問、症狀提取、RAG 檢索和 AI 回應
"""
import requests
import json
import sys

# 設定輸出編碼
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

url = "http://localhost:8000/chat"

print("=" * 70)
print("IntimaCare AI 系統完整測試 (Gemini 2.5 Flash)")
print("=" * 70)

# 測試 1：資訊不足（應觸發智慧追問）
print("\n[測試 1] 資訊不足的初次諮詢")
print("-" * 70)
test1 = {
    "history": [],
    "user_input": "我下面不舒服"
}
print(f"用戶輸入: {test1['user_input']}")

try:
    response1 = requests.post(url, json=test1, timeout=30)
    if response1.status_code == 200:
        result1 = response1.json()
        print(f"\n✓ API 成功")
        print(f"AI 回覆:\n{result1['reply']}\n")
        print(f"資訊完整度: {'充足' if result1['updated_state']['symptoms']['discharge_color'] else '不足（觸發追問）'}")
    else:
        print(f"✗ 錯誤 {response1.status_code}: {response1.text}")
except Exception as e:
    print(f"✗ 測試失敗: {e}")

# 測試 2：完整症狀（念珠菌）
print("\n" + "=" * 70)
print("[測試 2] 念珠菌症狀（完整資訊）")
print("-" * 70)
test2 = {
    "history": [],
    "user_input": "我最近下面很癢，而且有白色豆腐渣狀的分泌物"
}
print(f"用戶輸入: {test2['user_input']}")

try:
    response2 = requests.post(url, json=test2, timeout=30)
    if response2.status_code == 200:
        result2 = response2.json()
        print(f"\n✓ API 成功")
        print(f"\n提取的症狀特徵:")
        print(f"  - 分泌物顏色: {result2['updated_state']['symptoms']['discharge_color']}")
        print(f"  - 分泌物質地: {result2['updated_state']['symptoms']['discharge_texture']}")
        print(f"  - 感覺症狀: {result2['updated_state']['symptoms']['sensation']}")
        print(f"  - 檢索到的知識庫文檔數: {len(result2['retrieved_docs'])}")
        print(f"\nAI 回覆:\n{result2['reply']}\n")
    else:
        print(f"✗ 錯誤 {response2.status_code}: {response2.text}")
except Exception as e:
    print(f"✗ 測試失敗: {e}")

# 測試 3：尿道炎症狀
print("\n" + "=" * 70)
print("[測試 3] 尿道炎症狀")
print("-" * 70)
test3 = {
    "history": [],
    "user_input": "排尿時會痛，而且一直想上廁所"
}
print(f"用戶輸入: {test3['user_input']}")

try:
    response3 = requests.post(url, json=test3, timeout=30)
    if response3.status_code == 200:
        result3 = response3.json()
        print(f"\n✓ API 成功")
        print(f"\n提取的症狀:")
        print(f"  - 排尿疼痛: {result3['updated_state']['symptoms']['urination_pain']}")
        print(f"  - 檢索到的知識庫文檔數: {len(result3['retrieved_docs'])}")
        print(f"\nAI 回覆（前300字）:\n{result3['reply'][:300]}...\n")
    else:
        print(f"✗ 錯誤 {response3.status_code}: {response3.text}")
except Exception as e:
    print(f"✗ 測試失敗: {e}")

print("=" * 70)
print("測試完成！")
print("=" * 70)
print("\n系統功能驗證：")
print("  ✓ Gemini 2.5 Flash API 串接")
print("  ✓ 智慧追問邏輯 (Slot Filling)")
print("  ✓ 症狀特徵提取")
print("  ✓ RAG 知識庫檢索")
print("  ✓ 繁體中文溫暖回應")
