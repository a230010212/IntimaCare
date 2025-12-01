# Gemini API 設定指南

## 如何取得 Google Gemini API Key

### 步驟 1：前往 Google AI Studio
訪問：https://aistudio.google.com/app/apikey

### 步驟 2：登入 Google 帳號
使用你的 Google 帳號登入

### 步驟 3：建立 API Key
1. 點擊「Get API key」或「建立 API 金鑰」
2. 選擇「Create API key in new project」（在新專案中建立 API 金鑰）
3. 複製產生的 API key

### 步驟 4：設定環境變數
將 API key 填入 `.env` 檔案：
```
GOOGLE_API_KEY=你的API_key
```

## Gemini API 免費額度

**Gemini 1.5 Flash** (推薦用於開發)：
- ✅ **完全免費**
- 每分鐘：15 requests
- 每天：1500 requests
- 每月：100 萬 tokens

**Gemini 1.5 Pro** (更強大)：
- ✅ **免費層級**
- 每分鐘：2 requests
- 每天：50 requests
- 每月：50 萬 tokens

## 優勢

1. **免費且慷慨**：Gemini 提供非常大方的免費額度
2. **無需信用卡**：註冊不需要信用卡資訊
3. **繁體中文支援**：對繁體中文的理解和生成能力優秀
4. **快速回應**：Gemini 1.5 Flash 特別快速

## 注意事項

- API key 請勿分享或提交到 Git
- `.gitignore` 已設定忽略 `.env` 檔案
- 如果超出免費額度，會收到錯誤訊息，等待配額重置即可
