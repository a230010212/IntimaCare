# IntimaCare - 女性私密健康 AI 諮詢系統

<div align="center">

**基於 RAG 架構的智能健康助手，結合營養師專業建議**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[功能特色](#功能特色) • [快速開始](#快速開始) • [使用指南](#使用指南) • [文檔](#文檔)

</div>

---

## 📖 專案簡介

IntimaCare 是一款以女性私密健康為核心的 AI 對話式諮詢系統，旨在提供即時、同理且專業的健康建議。系統採用 RAG（Retrieval-Augmented Generation）架構，結合症狀分析與營養師專業知識，幫助使用者：

- 🏥 **智能分流**：根據症狀推薦正確的就醫科別（婦產科/泌尿科/皮膚科）
- 🥗 **營養介入**：提供循證醫學支持的飲食與營養品建議
- 💬 **同理溝通**：溫暖、自然的繁體中文對話體驗
- 🔒 **隱私優先**：本地部署選項，保護敏感健康資訊

### 涵蓋疾病範圍

- 念珠菌感染（VVC）
- 細菌性陰道炎（BV）
- 泌尿道感染（UTI）
- 滴蟲感染（Trichomoniasis）
- 接觸性皮膚炎

---

## ✨ 功能特色

### 1. 智能症狀分析

系統採用多輪對話式「插槽填充」（Slot Filling）機制，逐步收集使用者症狀：

```
使用者：「最近下面有點癢癢的」
系統：「我了解了，請問有注意到分泌物的顏色變化嗎？」
使用者：「白白的」
系統：「謝謝分享，那質地呢？像豆腐渣還是比較水狀？」
```

- 支援口語化描述（如「下面刺刺的」）
- 自動提取關鍵症狀特徵（顏色、質地、氣味、疼痛）
- 實時顯示症狀追蹤面板

### 2. RAG 知識檢索

基於症狀模式匹配，從 5 個專業知識庫中檢索相關資訊：

- 白色分泌物 + 搔癢 → 念珠菌知識庫
- 魚腥味 → 細菌性陰道炎知識庫
- 排尿疼痛 → 泌尿道感染知識庫

### 3. 營養師專業建議

每個回應包含：

- **證據等級**：標註研究支持度（如 RCT、觀察性研究）
- **具體劑量**：益生菌菌株、蔓越莓萃取物劑量
- **飲食調整**：減糖、發酵食品、免疫支持營養素
- **生活方式**：衣物選擇、清潔習慣、壓力管理

### 4. 醫療安全機制

- ⚠️ **優先就醫提醒**：所有建議前先提示尋求專業診斷
- 🚨 **紅旗症狀檢測**：嚴重症狀（如大量出血）立即轉介急診
- 📋 **科別推薦**：根據症狀推薦合適的專科醫師

---

## 🚀 快速開始

### 系統需求

- Python 3.8 或更高版本
- Google Gemini API 金鑰（免費方案即可）

### 安裝步驟

1. **克隆專案**

```bash
git clone https://github.com/yourusername/IntimaCare.git
cd IntimaCare
```

2. **安裝相依套件**

```bash
pip install fastapi google-generativeai pydantic uvicorn requests python-dotenv
```

3. **設定 API 金鑰**

前往 [Google AI Studio](https://aistudio.google.com/app/apikey) 取得免費 API 金鑰，然後建立 `.env` 檔案：

```bash
# .env
GOOGLE_API_KEY=your_api_key_here
```

4. **啟動服務**

```bash
uvicorn main:app --reload
```

5. **開啟瀏覽器**

訪問 http://localhost:8000 即可開始使用！

### 驗證安裝

```bash
# 測試 Gemini API 設定
python tests/test_gemini_setup.py

# 執行完整測試套件
python tests/test_api.py
```

---

## 📂 專案結構

```
IntimaCare/
│
├── main.py                      # FastAPI 應用程式入口
├── .env                         # 環境變數設定（需自行建立）
├── .gitignore                   # Git 忽略規則
├── README.md                    # 本檔案
│
├── docs/                        # 📄 文檔目錄
│   ├── CLAUDE.md                # Claude Code 開發指南
│   ├── FRONTEND_GUIDE.md        # 前端架構說明
│   ├── GEMINI_SETUP.md          # Gemini API 設定指南
│   ├── IntimaCare_PRD.md        # 產品需求文件
│   └── UI_STYLE_GUIDE.md        # UI 設計規範
│
├── knowledge/                   # 📚 知識庫（5 個疾病）
│   ├── knowledge_candidiasis.md
│   ├── knowledge_bacterial_vaginosis.md
│   ├── knowledge_uti.md
│   ├── knowledge_trichomoniasis.md
│   └── knowledge_contact_dermatitis.md
│
├── static/                      # 🎨 前端資源
│   ├── index.html               # 聊天介面
│   ├── app.js                   # API 整合與狀態管理
│   └── backup/                  # 備份檔案
│
├── tests/                       # 🧪 測試檔案
│   ├── test_api.py              # API 端點測試（4 個情境）
│   ├── test_full_system.py      # 完整系統整合測試
│   └── test_gemini_setup.py     # Gemini API 連線測試
│
└── scripts/                     # 🔧 工具腳本
    └── list_models.py           # 列出可用的 Gemini 模型
```

---

## 💡 使用指南

### API 端點

#### `POST /chat`

傳送訊息並取得 AI 回應。

**請求範例：**

```json
{
  "conversation_history": [
    {"role": "user", "content": "我最近分泌物變多"}
  ],
  "user_input": "而且有點癢",
  "conversation_state": {
    "user_profile": {"age": null, "is_pregnant": null, "is_sexually_active": null},
    "symptoms": {"discharge_color": null, "discharge_texture": null, "smell": null, "sensations": ["搔癢"], "urination_pain": null}
  }
}
```

**回應範例：**

```json
{
  "message": "我理解你的不適...[AI 生成的回應]",
  "retrieved_docs": ["念珠菌感染相關知識"],
  "updated_state": {
    "symptoms": {
      "discharge_color": null,
      "discharge_texture": null,
      "smell": null,
      "sensations": ["搔癢"],
      "urination_pain": null
    }
  }
}
```

### 前端介面

訪問 http://localhost:8000 使用完整的 Web UI：

- 左側：對話視窗
- 右側：即時症狀追蹤面板
- 支援 Markdown 格式渲染
- RWD 響應式設計（支援手機瀏覽）

### FastAPI 互動式文檔

訪問 http://localhost:8000/docs 可使用 Swagger UI 測試 API。

---

## 🧪 測試

專案包含 3 種測試：

```bash
# 1. Gemini API 連線測試
python tests/test_gemini_setup.py

# 2. API 端點測試（4 個情境）
python tests/test_api.py
# - 資訊不足情境 → 觸發追問
# - 念珠菌症狀 → 完整營養建議
# - BV 症狀 → 魚腥味偵測
# - UTI 症狀 → 排尿疼痛偵測

# 3. 完整系統整合測試
python tests/test_full_system.py
```

---

## 🏗️ 技術架構

### 後端

- **框架**：FastAPI（高效能、自動 API 文檔）
- **LLM**：Google Gemini 2.5 Flash（免費配額充足）
- **資料驗證**：Pydantic Models
- **知識庫**：Markdown 檔案（啟動時載入記憶體）

### 前端

- **Pure JavaScript**：無框架依賴，輕量快速
- **Fetch API**：與後端通訊
- **Markdown 渲染**：支援格式化輸出
- **狀態管理**：本地 JavaScript 物件同步

### RAG 流程

```
使用者輸入
    ↓
症狀特徵提取（關鍵字匹配）
    ↓
資訊充分性檢查
    ├─ 不足 → 產生追問問題
    └─ 充足 → 症狀模式匹配
              ↓
         知識庫檢索（5 個 Markdown 文件）
              ↓
         Gemini API（系統提示 + 症狀摘要 + 檢索內容）
              ↓
         生成同理心回應 + 營養建議
```

---

## 📚 文檔

詳細文檔請參閱 `docs/` 目錄：

| 文件 | 說明 |
|------|------|
| [CLAUDE.md](docs/CLAUDE.md) | 完整的開發指南，包含架構設計、關鍵模式、生產部署路徑 |
| [IntimaCare_PRD.md](docs/IntimaCare_PRD.md) | 產品需求文件（功能規格、技術選型、數據策略） |
| [GEMINI_SETUP.md](docs/GEMINI_SETUP.md) | Gemini API 申請與配置教學 |
| [FRONTEND_GUIDE.md](docs/FRONTEND_GUIDE.md) | 前端架構與 UI 元件說明 |
| [UI_STYLE_GUIDE.md](docs/UI_STYLE_GUIDE.md) | 設計系統與風格指南 |

---

## 🔮 未來發展方向

### Phase 1: 現況（已完成 ✅）

- [x] 基於關鍵字的症狀提取
- [x] 簡單的知識庫檢索（字串匹配）
- [x] Gemini 2.5 Flash 整合
- [x] Web UI 與即時症狀追蹤

### Phase 2: 增強特徵提取（選用）

- [ ] LLM 驅動的症狀提取（Gemini 結構化輸出）
- [ ] 處理更複雜的口語表達
- [ ] 多語言支援（英語、簡體中文）

### Phase 3: 向量檢索優化

- [ ] 整合 ChromaDB 向量資料庫
- [ ] 語意相似度搜尋
- [ ] 更精確的知識匹配

### Phase 4: 生產環境強化

- [ ] PII 敏感資訊過濾
- [ ] 緊急關鍵字偵測（大量出血 → 立即就醫）
- [ ] API 速率限制與身份驗證
- [ ] 雲端部署（Render / Vercel / AWS）

---

## 🤝 貢獻指南

歡迎提交 Issue 或 Pull Request！

開發前請先閱讀：

1. [docs/CLAUDE.md](docs/CLAUDE.md) - 了解架構設計原則
2. [docs/IntimaCare_PRD.md](docs/IntimaCare_PRD.md) - 了解產品需求

**開發流程：**

```bash
# 1. Fork 專案
# 2. 建立功能分支
git checkout -b feature/your-feature

# 3. 修改後執行測試
python tests/test_api.py

# 4. 提交變更
git commit -m "Add: your feature description"

# 5. 推送到遠端
git push origin feature/your-feature

# 6. 開啟 Pull Request
```

---

## ⚖️ 免責聲明

**本系統僅供健康教育與資訊參考，不構成醫療診斷或治療建議。**

- ⚠️ 任何症狀應優先尋求專業醫療人員診斷
- ⚠️ 營養建議應在醫師/營養師指導下使用
- ⚠️ 系統無法取代實體就醫與專業檢查

---

## 📄 授權條款

MIT License - 詳見 [LICENSE](LICENSE) 文件

---

## 📧 聯絡方式

- 專案 Issue：[GitHub Issues](https://github.com/yourusername/IntimaCare/issues)
- 郵件：your.email@example.com

---

<div align="center">

**用同理心與專業，守護每位女性的健康**

Made with ❤️ by IntimaCare Team

</div>
