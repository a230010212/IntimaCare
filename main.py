import os
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import google.generativeai as genai
from dotenv import load_dotenv

# 載入 .env 檔案中的環境變數
load_dotenv()

# 初始化 FastAPI
app = FastAPI(title="女性私密處保養 AI 諮詢系統")

# 掛載靜態檔案目錄
app.mount("/static", StaticFiles(directory="static"), name="static")

# ==========================================
# 1. 知識庫載入 (Knowledge Base Loader)
# 從 Markdown 檔案載入疾病知識
# ==========================================
def load_knowledge_base() -> dict:
    """載入所有知識庫 Markdown 檔案"""
    knowledge_files = {
        "念珠菌": "knowledge_candidiasis.md",
        "細菌性": "knowledge_bacterial_vaginosis.md",
        "尿道炎": "knowledge_uti.md",
        "滴蟲": "knowledge_trichomoniasis.md",
        "接觸性皮膚炎": "knowledge_contact_dermatitis.md"
    }

    knowledge_base = {}
    current_dir = os.path.dirname(os.path.abspath(__file__))

    for key, filename in knowledge_files.items():
        file_path = os.path.join(current_dir, "knowledge", filename)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                knowledge_base[key] = f.read()
        except FileNotFoundError:
            print(f"警告：找不到檔案 {filename}，使用預設內容")
            knowledge_base[key] = f"# {key}\n（知識庫檔案未找到）"

    return knowledge_base

# 載入知識庫
KNOWLEDGE_BASE = load_knowledge_base()

# ==========================================
# 2. 設定 Gemini API
# 請注意：實際運行時需要設定環境變數 GOOGLE_API_KEY
# ==========================================
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# 初始化 Gemini 模型
# 使用 gemini-2.5-flash（快速且免費）或 gemini-2.5-pro（更強大）
model = genai.GenerativeModel('gemini-2.5-flash')

# ==========================================
# 3. 定義資料結構 (Pydantic Models)
# ==========================================

# 3.1 結構化症狀追蹤模型 (根據 PRD Section 3.1)
class UserProfile(BaseModel):
    """用戶基本資料"""
    age: Optional[str] = Field(None, description="年齡區間，如：20-30歲")
    pregnancy_status: Optional[bool] = Field(None, description="是否懷孕")
    sexual_activity: Optional[str] = Field(None, description="近期有無性行為")

class Symptoms(BaseModel):
    """症狀特徵追蹤"""
    discharge_color: Optional[str] = Field(None, description="分泌物顏色：透明/白/黃綠/灰/血絲")
    discharge_texture: Optional[str] = Field(None, description="分泌物質地：水狀/黏稠/豆腐渣/泡沫")
    discharge_smell: Optional[str] = Field(None, description="分泌物氣味：無味/魚腥/金屬/酸")
    sensation: List[str] = Field(default_factory=list, description="感覺：搔癢/灼熱/刺痛/下腹痛")
    urination_pain: Optional[bool] = Field(None, description="排尿時是否疼痛")

class ConversationState(BaseModel):
    """對話狀態管理"""
    user_profile: UserProfile = Field(default_factory=UserProfile)
    symptoms: Symptoms = Field(default_factory=Symptoms)

    def is_sufficient(self) -> bool:
        """判斷資訊是否足夠進行診斷建議"""
        # 至少需要有分泌物的顏色或質地，或是有明確的疼痛症狀
        has_discharge_info = (
            self.symptoms.discharge_color is not None or
            self.symptoms.discharge_texture is not None
        )
        has_pain_info = (
            len(self.symptoms.sensation) > 0 or
            self.symptoms.urination_pain is not None
        )
        return has_discharge_info or has_pain_info

# 3.2 API 請求/回應模型
class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str

class ChatRequest(BaseModel):
    history: List[ChatMessage] # 對話歷史
    user_input: str            # 用戶當前輸入
    conversation_state: Optional[ConversationState] = Field(default_factory=ConversationState)  # 對話狀態追蹤

class ChatResponse(BaseModel):
    reply: str
    retrieved_docs: List[str]  # 讓前端知道 AI 參考了哪些資料
    updated_state: ConversationState  # 返回更新後的對話狀態

# ==========================================
# 4. 核心邏輯：特徵提取與追問
# ==========================================
def extract_features_prompt(user_input: str, current_state: ConversationState) -> str:
    """生成特徵提取的 Prompt"""
    return f"""
請分析以下用戶輸入，並提取所有相關的症狀特徵。

用戶輸入："{user_input}"

目前已知資訊：
- 分泌物顏色：{current_state.symptoms.discharge_color or '未知'}
- 分泌物質地：{current_state.symptoms.discharge_texture or '未知'}
- 分泌物氣味：{current_state.symptoms.discharge_smell or '未知'}
- 感覺症狀：{', '.join(current_state.symptoms.sensation) if current_state.symptoms.sensation else '未知'}
- 排尿疼痛：{current_state.symptoms.urination_pain if current_state.symptoms.urination_pain is not None else '未知'}

請根據用戶的描述，更新以下資訊（如果用戶有提到的話）：
1. discharge_color（分泌物顏色）：透明/白色/黃綠色/灰色/血絲，如果有提到請填寫，沒提到請回答「未提及」
2. discharge_texture（分泌物質地）：水狀/黏稠/豆腐渣/泡沫，如果有提到請填寫，沒提到請回答「未提及」
3. discharge_smell（分泌物氣味）：無味/魚腥味/金屬味/酸味，如果有提到請填寫，沒提到請回答「未提及」
4. sensation（感覺）：從「搔癢/灼熱/刺痛/下腹痛」中選擇，可多選，如果有提到請列出，沒提到請回答「未提及」
5. urination_pain（排尿疼痛）：是/否，如果有提到請填寫，沒提到請回答「未提及」

請以 JSON 格式回應，格式如下：
{{
    "discharge_color": "白色" 或 "未提及",
    "discharge_texture": "豆腐渣" 或 "未提及",
    "discharge_smell": "無味" 或 "未提及",
    "sensation": ["搔癢", "灼熱"] 或 [],
    "urination_pain": true/false 或 null
}}
"""

def generate_clarifying_question(current_state: ConversationState) -> str:
    """根據當前狀態生成追問"""
    missing_fields = []

    if not current_state.symptoms.discharge_color:
        missing_fields.append("分泌物的顏色")
    if not current_state.symptoms.discharge_texture:
        missing_fields.append("分泌物的質地")
    if not current_state.symptoms.discharge_smell:
        missing_fields.append("是否有特殊氣味")
    if not current_state.symptoms.sensation:
        missing_fields.append("有什麼不舒服的感覺")

    if not missing_fields:
        return None

    # 選擇最重要的缺失資訊來追問（優先度：顏色 > 質地 > 氣味 > 感覺）
    if not current_state.symptoms.discharge_color:
        return "親愛的，能跟我說說分泌物的顏色嗎？例如是透明、白色、黃綠色，還是灰色的呢？"
    elif not current_state.symptoms.discharge_texture:
        return "謝謝妳的分享！那分泌物的質地是怎麼樣的呢？是水水的、黏稠的、還是像豆腐渣一樣結塊的？"
    elif not current_state.symptoms.discharge_smell:
        return "了解了！那有沒有聞到特殊的氣味呢？比如魚腥味、或是其他異味？"
    elif not current_state.symptoms.sensation:
        return "還想請問妳有什麼不舒服的感覺嗎？例如搔癢、灼熱、刺痛，或是下腹部疼痛？"

    return None

# ==========================================
# 5. RAG 檢索邏輯
# ==========================================
def simple_retriever(query: str, symptoms: Symptoms) -> List[str]:
    """
    簡單的關鍵字檢索功能。
    根據用戶輸入和症狀特徵，撈取對應的知識庫文章。
    """
    relevant_docs = []

    # 根據症狀特徵進行智能匹配
    # 念珠菌：白色豆腐渣 + 搔癢
    if (symptoms.discharge_color == "白色" or symptoms.discharge_texture == "豆腐渣") and "搔癢" in symptoms.sensation:
        relevant_docs.append(KNOWLEDGE_BASE.get("念珠菌", ""))

    # 細菌性陰道炎：灰色水狀 + 魚腥味
    if (symptoms.discharge_color == "灰色" or symptoms.discharge_smell == "魚腥味"):
        relevant_docs.append(KNOWLEDGE_BASE.get("細菌性", ""))

    # 尿道炎：排尿疼痛
    if symptoms.urination_pain or "頻尿" in query or "排尿" in query:
        relevant_docs.append(KNOWLEDGE_BASE.get("尿道炎", ""))

    # 滴蟲：黃綠色泡沫
    if symptoms.discharge_color == "黃綠色" or symptoms.discharge_texture == "泡沫":
        relevant_docs.append(KNOWLEDGE_BASE.get("滴蟲", ""))

    # 接觸性皮膚炎：紅腫但無異常分泌物
    if ("紅腫" in query or "脫皮" in query) and not symptoms.discharge_color:
        relevant_docs.append(KNOWLEDGE_BASE.get("接觸性皮膚炎", ""))

    # 關鍵字備用檢索
    if not relevant_docs:
        for key, content in KNOWLEDGE_BASE.items():
            if key in query:
                relevant_docs.append(content)

    return relevant_docs

def simple_feature_extraction(user_input: str, current_state: ConversationState) -> ConversationState:
    """
    簡單的關鍵字特徵提取（備用方案，當沒有 Claude API 時使用）
    """
    updated_state = current_state.model_copy(deep=True)
    user_input_lower = user_input.lower()

    # 提取顏色
    if "白色" in user_input or "白" in user_input:
        updated_state.symptoms.discharge_color = "白色"
    elif "黃綠" in user_input or "黃" in user_input or "綠" in user_input:
        updated_state.symptoms.discharge_color = "黃綠色"
    elif "灰色" in user_input or "灰" in user_input:
        updated_state.symptoms.discharge_color = "灰色"
    elif "透明" in user_input:
        updated_state.symptoms.discharge_color = "透明"
    elif "血" in user_input:
        updated_state.symptoms.discharge_color = "血絲"

    # 提取質地
    if "豆腐渣" in user_input or "結塊" in user_input or "起司" in user_input:
        updated_state.symptoms.discharge_texture = "豆腐渣"
    elif "泡沫" in user_input or "起泡" in user_input:
        updated_state.symptoms.discharge_texture = "泡沫"
    elif "水狀" in user_input or "水水" in user_input or "稀" in user_input:
        updated_state.symptoms.discharge_texture = "水狀"
    elif "黏稠" in user_input or "濃稠" in user_input:
        updated_state.symptoms.discharge_texture = "黏稠"

    # 提取氣味
    if "魚腥" in user_input or "腥味" in user_input:
        updated_state.symptoms.discharge_smell = "魚腥味"
    elif "無味" in user_input or "沒有味道" in user_input:
        updated_state.symptoms.discharge_smell = "無味"
    elif "金屬" in user_input:
        updated_state.symptoms.discharge_smell = "金屬味"
    elif "酸" in user_input:
        updated_state.symptoms.discharge_smell = "酸味"

    # 提取感覺
    if "癢" in user_input or "搔癢" in user_input:
        if "搔癢" not in updated_state.symptoms.sensation:
            updated_state.symptoms.sensation.append("搔癢")
    if "灼熱" in user_input or "熱熱" in user_input or "燒" in user_input:
        if "灼熱" not in updated_state.symptoms.sensation:
            updated_state.symptoms.sensation.append("灼熱")
    if "刺痛" in user_input or "痛" in user_input:
        if "刺痛" not in updated_state.symptoms.sensation:
            updated_state.symptoms.sensation.append("刺痛")
    if "下腹" in user_input and "痛" in user_input:
        if "下腹痛" not in updated_state.symptoms.sensation:
            updated_state.symptoms.sensation.append("下腹痛")

    # 提取排尿疼痛
    if "排尿" in user_input and ("痛" in user_input or "灼熱" in user_input):
        updated_state.symptoms.urination_pain = True
    elif "頻尿" in user_input or "尿急" in user_input:
        updated_state.symptoms.urination_pain = True

    return updated_state

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):

    # Step 1: 特徵提取 (Feature Extraction)
    # 從用戶輸入中提取症狀特徵，更新對話狀態
    updated_state = simple_feature_extraction(request.user_input, request.conversation_state)

    # Step 2: 檢查資訊完整度 (Information Sufficiency Check)
    if not updated_state.is_sufficient():
        # 資訊不足，生成追問
        clarifying_question = generate_clarifying_question(updated_state)
        if clarifying_question:
            return ChatResponse(
                reply=clarifying_question,
                retrieved_docs=[],
                updated_state=updated_state
            )

    # Step 3: 檢索知識庫 (Retrieval)
    docs = simple_retriever(request.user_input, updated_state.symptoms)
    context_str = "\n\n".join(docs) if docs else "無特定疾病匹配，請根據一般衛教知識回答。"

    # Step 4: 組合 System Prompt (Persona)
    system_prompt = f"""
    你是一名專業的「女性私密處健康顧問」，背後有資深營養師的知識庫支持。

    任務目標：
    根據用戶的症狀特徵，提供專業的醫療分流建議與營養調理方案。

    【用戶症狀摘要】：
    - 分泌物顏色：{updated_state.symptoms.discharge_color or '未提及'}
    - 分泌物質地：{updated_state.symptoms.discharge_texture or '未提及'}
    - 分泌物氣味：{updated_state.symptoms.discharge_smell or '未提及'}
    - 感覺症狀：{', '.join(updated_state.symptoms.sensation) if updated_state.symptoms.sensation else '未提及'}
    - 排尿疼痛：{'是' if updated_state.symptoms.urination_pain else '否'}

    【重要原則】：
    - **醫療優先**：先建議可能的就醫科別（婦產科/泌尿科/皮膚科），強調你不是醫生，不能做診斷。
    - **營養介入**：必須根據參考資料提供具體的飲食禁忌與營養品補充建議（這是重點）。
    - **同理心**：使用台灣繁體中文口語，語氣溫暖，像姊妹淘一樣的關心。
    - **回應風格**：以自然流暢的對話方式回應，不要使用編號標題，而是自然地融入以下要素：
      - 先同理用戶的不適與擔心
      - 根據症狀分析可能的狀況，並建議適合的就醫科別
      - 提供營養師的專業調理建議（飲食禁忌、營養品補充）
      - 給予實用的生活衛教建議
      - 適時提醒這是衛教諮詢，非醫療診斷

    【參考資料 (RAG Context)】：
    {context_str}
    """

    # Step 5: 呼叫 Gemini API
    try:
        # 組合完整的對話歷史（Gemini 不支援獨立的 system prompt，需要融入對話）
        conversation = []

        # 將 system prompt 作為對話的開場
        conversation.append({
            "role": "user",
            "parts": [system_prompt]
        })
        conversation.append({
            "role": "model",
            "parts": ["我明白了。我會扮演一名專業的女性私密處健康顧問，以溫暖且具同理心的方式提供醫療分流建議和營養調理方案。"]
        })

        # 加入對話歷史
        for msg in request.history:
            role = "user" if msg.role == "user" else "model"
            conversation.append({
                "role": role,
                "parts": [msg.content]
            })

        # 加入當前用戶輸入
        conversation.append({
            "role": "user",
            "parts": [request.user_input]
        })

        # 呼叫 Gemini API
        response = model.generate_content(conversation)
        ai_reply = response.text

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Gemini API 錯誤: {str(e)}")

    # 返回回應與更新的對話狀態
    return ChatResponse(
        reply=ai_reply,
        retrieved_docs=docs,
        updated_state=updated_state
    )

# ==========================================
# 6. 前端路由
# ==========================================
@app.get("/")
async def read_root():
    """提供前端聊天介面"""
    return FileResponse("static/index.html")

# 啟動指令提示
# 在終端機執行: uvicorn main:app --reload