# -*- coding: utf-8 -*-
import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

# 設定輸出編碼
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

load_dotenv()

api_key = os.environ.get("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

print("可用的 Gemini 模型：\n")
for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(f"模型名稱: {model.name}")
        print(f"  顯示名稱: {model.display_name}")
        print(f"  描述: {model.description}")
        print()
