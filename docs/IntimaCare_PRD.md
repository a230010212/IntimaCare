這是一份彙整了我們所有討論內容（情境定義、技術架構、數據策略、模型選擇）的完整**需求規格文件 (Product Requirements Document, PRD)**。

你可以將這份文件直接提供給前端工程師、專案經理或作為你自己開發的藍圖。

-----

# 專案名稱：女性私密處保養 AI 諮詢系統 (FemCare AI Agent)

**文件版本：** v1.0
**日期：** 2025/11/25
**擁有者：** [您的名字/職稱]
**技術架構：** RAG (Retrieval-Augmented Generation) + LLM

-----

## 1\. 專案概述 (Executive Summary)

### 1.1 背景與痛點

許多女性在面臨私密處不適時，常因害羞、時間限制或缺乏醫療知識而延誤處理。現有的網路搜尋資訊雜亂，缺乏針對個人狀況的整合建議，且鮮少結合「營養介入」的調理觀點。

### 1.2 產品目標

開發一款基於 AI 的對話式諮詢系統，提供具備「同理心」的私密處衛教服務。
**核心價值主張：**

1.  **即時分流**：根據症狀判斷風險，建議正確的就醫科別（婦產科 vs. 泌尿科 vs. 皮膚科）。
2.  **營養差異化**：結合營養師專業，提供「就醫前/治療中」的飲食與營養品補充建議。
3.  **隱私安全**：在保護用戶隱私的前提下提供服務。

### 1.3 適用範圍 (Scope)

  * **涵蓋病症**：念珠菌感染、細菌性陰道炎 (BV)、滴蟲感染、尿道炎 (UTI)、接觸性皮膚炎。
  * **平台**：Web Application (RWD 網頁)。

-----

## 2\. 用戶流程與功能需求 (Functional Requirements)

### 2.1 核心使用者故事 (User Stories)

  * **作為一名用戶**，我希望能用自然的口語描述症狀（如「下面刺刺的」），而不需填寫生硬的問卷。
  * **作為一名用戶**，當我描述不清楚時，我希望 AI 能像醫生一樣溫柔地追問細節（顏色、質地、異味）。
  * **作為一名用戶**，我希望能得到「除了看醫生以外，我現在還能吃什麼改善」的具體建議。

### 2.2 系統功能模組

| 模組名稱 | 功能描述 | 關鍵技術/邏輯 |
| :--- | :--- | :--- |
| **1. 自然語言輸入** | 接收用戶文字訊息，支援繁體中文口語。 | 前端文字框 |
| **2. 意圖識別與資訊提取** | 分析對話，將非結構化文本轉化為結構化特徵 (Schema)。 | LLM + Pydantic |
| **3. 智慧追問 (Slot Filling)** | 若關鍵特徵缺失 (如未提及分泌物質地)，自動生成追問語句。 | Agentic Workflow |
| **4. RAG 知識檢索** | 根據提取的特徵，從知識庫中檢索對應的醫療指引與營養建議。 | Vector Search / Keyword Search |
| **5. 衛教建議生成** | 綜合檢索結果，生成包含「就醫建議 + 營養調理 + 生活衛教」的回覆。 | LLM (Claude 3.5 Sonnet) |
| **6. 安全護欄 (Guardrail)** | 過濾 PII、識別危急關鍵字 (出血、劇痛) 並觸發強制就醫警示。 | Regex / Rule-based |

-----

## 3\. 數據與知識庫策略 (Data Strategy)

### 3.1 資料結構 (Data Schema)

系統後端將依據此 JSON Schema 進行對話狀態追蹤：

```json
{
  "user_profile": {
    "age": "String (e.g., 20-30歲)",
    "pregnancy_status": "Boolean (是否懷孕)",
    "sexual_activity": "String (近期有無性行為)"
  },
  "symptoms": {
    "discharge_color": "String (透明/白/黃綠/灰/血絲)",
    "discharge_texture": "String (水狀/黏稠/豆腐渣/泡沫)",
    "discharge_smell": "String (無味/魚腥/金屬/酸)",
    "sensation": "List [搔癢, 灼熱, 刺痛, 下腹痛]",
    "urination_pain": "Boolean"
  }
}
```

### 3.2 知識庫內容 (Knowledge Base)

採用 Markdown 格式建置向量資料庫，包含以下五大類疾病的詳細文檔：

  * **內容維度**：疾病定義、症狀特徵、風險因子、**營養師建議 (核心價值)**、生活衛教。
  * **營養介入範例**：
      * *念珠菌* → 戒糖、大蒜素、私密處益生菌 (GR-1/RC-14)。
      * *尿道炎* → D-甘露糖、前花青素、飲水量計算。

### 3.3 訓練/測試數據來源

  * **不使用真實病歷訓練** (規避 HIPAA/GDPR 風險)。
  * **合成數據 (Synthetic Data)**：利用 GPT-4 生成 100+ 筆模擬台灣女性口吻的對話案例，用於 Prompt 優化與系統測試。

-----

## 4\. 技術架構規格 (Technical Architecture)

### 4.1 技術堆疊 (Tech Stack)

| 層級 | 技術選型 | 備註 |
| :--- | :--- | :--- |
| **Frontend** | React.js / Vue.js | 需支援串流顯示 (Streaming Response) |
| **Backend** | Python (FastAPI) | 輕量、高效、易於整合 AI |
| **LLM Model** | **Claude 3.5 Sonnet** (API) | 首選，語意理解佳，具同理心 |
| **Fallback Model**| GPT-4o-mini | 用於簡單任務或降本 |
| **Orchestration** | LangChain / 自定義 Python 邏輯 | 控制對話流與 RAG 檢索 |
| **Vector DB** | Chroma (本地開發) / Pinecone (上線) | 儲存知識庫 Embeddings |

### 4.2 系統架構圖 (邏輯流)

```mermaid
graph TD
    User[用戶輸入] --> PII[PII 隱私過濾層]
    PII --> Backend[FastAPI 後端]
    Backend --> Extractor[LLM 特徵提取 Agent]
    Extractor -- 檢查 Schema --> Decision{資訊是否充足?}
    
    Decision -- 否 --> Question[生成追問 Prompt]
    Question --> Output[輸出給用戶]
    
    Decision -- 是 --> Retriever[RAG 檢索器]
    Retriever -- 查詢關鍵字 --> KB[(營養/醫療知識庫)]
    KB -- 返回相關文檔 --> Generator[LLM 生成建議 Agent]
    Generator --> Output
```

-----

## 5\. 非功能性需求 (Non-Functional Requirements)

### 5.1 效能 (Performance)

  * **首字回應時間 (TTFT)**：\< 2 秒 (透過 Streaming 達成)。
  * **並發處理**：初期支援 10-20 concurrent users。

### 5.2 安全與合規 (Security & Compliance)

  * **隱私保護**：所有傳送至 LLM 的數據需先進行 PII 去識別化 (Masking)。
  * **免責聲明**：UI 介面必須顯眼標註「本系統僅供衛教諮詢，非醫療診斷，症狀嚴重請務必就醫」。
  * **紅隊測試**：上線前需針對「錯誤引導」、「過度醫療承諾」進行壓力測試。

-----

## 6\. 專案開發時程規劃 (Roadmap)

### 第一階段：MVP 原型 (Week 1-2)

  * [x] 完成需求規格書 (PRD)。
  * [ ] 建立包含 5 種疾病與營養建議的 Markdown 知識庫。
  * [ ] 使用 Python + FastAPI 完成後端 RAG 邏輯開發 (本地端測試)。
  * [ ] 撰寫 System Prompt，確立「溫暖營養師」的人設。

### 第二階段：前端串接與驗證 (Week 3-4)

  * [ ] 開發簡易 Web 聊天介面。
  * [ ] 串接 Claude 4.5或更高版本之 Sonnet API。
  * [ ] 導入合成數據進行 50 輪以上的對話測試，修正 Prompt。

### 第三階段：優化與發布 (Week 5+)

  * [ ] 增加「圖片辨識」功能的評估 (選用功能，涉及高隱私風險，初期建議暫緩)。
  * [ ] 部署至雲端伺服器 (Render/Vercel/AWS)。
  * [ ] 正式上線。

-----

## 7\. 附錄：System Prompt 核心指令草稿

> "你是一名專業的「女性私密處健康顧問」，背後有資深營養師的知識庫支持。你的語氣溫暖、具有同理心，像是用戶的知心姊姊。
>
> 你的回答結構必須包含：
>
> 1.  **同理與安撫**：先安撫用戶焦慮。
> 2.  **醫療分流建議**：根據症狀判斷最可能的狀況，並建議掛哪一科。
> 3.  **營養師的私房調理**：(關鍵) 根據檢索到的知識，提供具體的飲食禁忌與補充品建議。
> 4.  **免責聲明**。"