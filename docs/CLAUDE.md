# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

IntimaCare is a FastAPI-based AI health consultation system focused on women's intimate health. It uses RAG (Retrieval-Augmented Generation) to provide nutritionist-backed advice by combining symptom analysis with a knowledge base of gynecological conditions.

**Core Architecture**: RAG pattern with keyword-based retrieval
- **Backend**: FastAPI REST API with a single `/chat` endpoint
- **Frontend**: Web-based chat interface in `static/` folder (HTML/CSS/JS)
- **LLM Integration**: Google Gemini API (Gemini 2.5 Flash)
- **Knowledge Base**: In-memory dictionary loaded from 5 Markdown files at startup
- **Language**: Traditional Chinese (Taiwan), conversational and empathetic tone

## File Structure

```
IntimaCare/
├── main.py                          # FastAPI application with /chat endpoint
├── static/                          # Frontend files
│   ├── index.html                   # Chat interface UI
│   ├── style.css                    # Pink-themed styling
│   └── app.js                       # API integration & state management
├── knowledge_*.md                   # 5 disease knowledge base files
├── test_api.py                      # Main test suite (4 scenarios)
├── test_full_system.py              # Integration tests
├── test_gemini_setup.py             # API configuration test
├── .env                             # Environment variables (GOOGLE_API_KEY)
├── CLAUDE.md                        # This file
├── GEMINI_SETUP.md                  # API setup guide
├── FRONTEND_GUIDE.md                # Frontend documentation
└── IntimaCare_PRD.md                # Product requirements document
```

## Development Commands

**Run the development server:**
```bash
uvicorn main:app --reload
# Or with specific host/port:
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Install dependencies:**
```bash
pip install fastapi google-generativeai pydantic uvicorn requests python-dotenv
```

**Setup Gemini API Key:**
1. Get your free API key from: https://aistudio.google.com/app/apikey
2. Add it to `.env` file:
   ```
   GOOGLE_API_KEY=your_key_here
   ```
3. Test the setup:
   ```bash
   python test_gemini_setup.py
   ```

**Test the system:**
```bash
# Test API with 4 scenarios (insufficient info, candidiasis, BV, UTI)
python test_api.py

# Test full system integration
python test_full_system.py

# Test Gemini setup only
python test_gemini_setup.py
```

**Access the application:**
- Frontend interface: http://localhost:8000
- API documentation: http://localhost:8000/docs
- Static chat UI: http://localhost:8000/static/index.html

See `GEMINI_SETUP.md` for API setup and `FRONTEND_GUIDE.md` for frontend details.

## Key Architecture Patterns

### Conversational Flow with Slot Filling
The system follows a sophisticated multi-step conversation pattern:

1. **Feature Extraction** (main.py:213-272):
   - Uses `simple_feature_extraction()` to parse user input with keyword matching
   - Extracts structured symptoms into `ConversationState` (discharge color, texture, smell, sensations, urination pain)
   - Progressively builds up symptom profile across conversation turns

2. **Information Sufficiency Check** (main.py:84-95):
   - `ConversationState.is_sufficient()` determines if enough info is collected
   - Requires either discharge characteristics OR pain symptoms before proceeding

3. **Intelligent Slot Filling** (main.py:146-172):
   - If info insufficient, `generate_clarifying_question()` creates empathetic follow-up questions
   - Prioritized questioning: color → texture → smell → sensations
   - Returns immediately with clarifying question, skipping RAG retrieval

4. **Symptom-Based RAG Retrieval** (main.py:177-211):
   - `simple_retriever()` matches symptoms to knowledge base using disease-specific patterns
   - Examples: white discharge + itching → candidiasis; fishy smell → BV; urination pain → UTI

5. **Contextualized Response Generation** (main.py:296-366):
   - System prompt includes extracted symptom summary for precision
   - Gemini API generates responses with structure: empathy + medical referral + nutrition advice + lifestyle tips + disclaimer

### API Contract
- **Request**: `ChatRequest` with conversation history + current user input + `ConversationState`
- **Response**: `ChatResponse` with AI reply + retrieved documents + `updated_state`
- **Conversation State**: Explicitly tracked via `ConversationState` model, passed between client and server

### Structured Data Models (main.py:65-110)
- `UserProfile`: Basic demographics (age, pregnancy status, sexual activity)
- `Symptoms`: 5 key symptom dimensions for symptom differentiation
- `ConversationState`: Aggregates profile + symptoms with sufficiency logic
- `ChatMessage`, `ChatRequest`, `ChatResponse`: API contract models

### Frontend Architecture (static/)
- **index.html**: Main chat interface with symptom tracking panel
- **style.css**: Pink-themed responsive design with gradients
- **app.js**: API integration, conversation state management, Markdown rendering
- Real-time symptom extraction display on the right panel
- Mobile-responsive design with smooth animations

### Knowledge Base Structure
5 comprehensive Markdown documents, each covering:
- Symptom identification with specific descriptors
- Risk factors and triggers
- Evidence-based nutritionist advice (specific supplements, dosages, mechanisms)
- Lifestyle modifications
- Medical disclaimers and red flags

Diseases covered:
- `knowledge_candidiasis.md`: VVC (念珠菌)
- `knowledge_bacterial_vaginosis.md`: BV (細菌性陰道炎)
- `knowledge_uti.md`: UTI (泌尿道感染)
- `knowledge_trichomoniasis.md`: Trichomoniasis (滴蟲感染, STI)
- `knowledge_contact_dermatitis.md`: Contact dermatitis (接觸性皮膚炎)

Knowledge base loaded at startup via `load_knowledge_base()` (main.py:23-45)

## Critical Design Principles

**Medical Safety First**:
- AI must recommend seeing a doctor before suggesting nutrition
- Clear disclaimers that this is not medical diagnosis
- Identify appropriate medical specialty (婦產科/泌尿科/皮膚科)

**Empathetic Communication** (system prompt in main.py:296-323):
- Use warm, sisterly tone in Traditional Chinese
- Avoid clinical coldness and numbered sections
- Natural, conversational flow with genuine empathy

**Nutrition-Centric Intervention**:
- Every response must include nutritionist perspective
- Focus on diet modifications and supplements
- Evidence-based recommendations from knowledge base (e.g., specific probiotic strains, D-Mannose dosages)

## Production Migration Path

Current Status: **Production Ready** with Gemini 2.5 Flash integration.

### Gemini API Configuration (Completed ✓)
- ✅ Using Gemini 2.5 Flash (free tier with generous limits)
- ✅ API calls implemented with conversation history (main.py:327-356)
- ✅ System prompt integrated into conversation flow
- ✅ Frontend UI with real-time symptom tracking
- ⏳ **Next**: Set your `GOOGLE_API_KEY` in `.env` and test

### Optional: Switch to Gemini Pro
For enhanced performance, update main.py:58:
```python
model = genai.GenerativeModel('gemini-2.5-pro')  # More powerful but lower quota
```

### Phase 2: Enhanced Feature Extraction (Optional)
Currently using keyword-based extraction. For production:
- Use Gemini's structured output to extract symptoms from conversational input
- Replace `simple_feature_extraction()` with LLM-powered extraction using `extract_features_prompt()` (main.py:115-144)
- Improves handling of colloquial expressions and ambiguous descriptions
- Gemini supports JSON mode for reliable structured output

### Phase 3: Vector Search (Performance Optimization)
- Install ChromaDB: `pip install chromadb`
- Convert 5 Markdown files to vector embeddings
- Replace `simple_retriever()` with semantic similarity search
- Benefit: Better matching for synonyms and related concepts

### Phase 4: Production Hardening
- Add PII filtering layer (PRD Section 5.2)
- Implement emergency keyword detection (bleeding, severe pain → immediate medical referral)
- Add rate limiting and authentication
- Deploy to cloud (Render/Vercel/AWS)

## Testing Strategy

`test_api.py` includes 4 test scenarios:
1. Information-insufficient input → triggers clarifying questions
2. Candidiasis symptoms → full nutritionist advice
3. BV symptoms → fish smell detection
4. UTI symptoms → urination pain detection

Run tests after any changes to slot filling or retrieval logic.

## Important Implementation Notes

### Gemini API Integration
- System prompt is injected as the first conversation turn (not a separate system parameter)
- Conversation history uses `role: "user"/"model"` (not "assistant")
- The model confirms its role before the actual conversation begins (main.py:330-338)

### State Management
- `ConversationState` is passed from client to server and back with each request
- Frontend maintains state in JavaScript and syncs with backend
- State updates are cumulative - new extractions merge with existing state

### Retrieval Logic Priority
- Symptom-based matching takes precedence over keyword search
- Multiple knowledge base entries can be retrieved simultaneously
- Empty retrieval triggers generic health education response

### Frontend-Backend Contract
- All symptom values must match exact strings defined in `Symptoms` model
- Frontend displays "-" for null/missing symptom values
- `updated_state` in response must be used to update frontend state

### Character Encoding
- All files use UTF-8 encoding for Traditional Chinese support
- Ensure `.env` file and all `.md` files are saved as UTF-8
