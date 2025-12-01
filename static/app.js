// IntimaCare AI 諮詢系統 - 前端邏輯
// 使用 Tailwind CSS + Markdown 渲染

class IntimaCareApp {
    constructor() {
        this.conversationHistory = [];
        this.conversationState = {
            user_profile: {
                age: null,
                pregnancy_status: null,
                sexual_activity: null
            },
            symptoms: {
                discharge_color: null,
                discharge_texture: null,
                discharge_smell: null,
                sensation: [],
                urination_pain: null
            }
        };

        this.initializeElements();
        this.attachEventListeners();
    }

    initializeElements() {
        this.chatMessages = document.getElementById('chatMessages');
        this.userInput = document.getElementById('userInput');
        this.sendButton = document.getElementById('sendButton');
        this.sendButtonText = document.getElementById('sendButtonText');
        this.sendButtonLoading = document.getElementById('sendButtonLoading');

        // 症狀追蹤元素
        this.symptomElements = {
            color: document.getElementById('symptom-color'),
            texture: document.getElementById('symptom-texture'),
            smell: document.getElementById('symptom-smell'),
            sensation: document.getElementById('symptom-sensation'),
            urination: document.getElementById('symptom-urination')
        };
    }

    attachEventListeners() {
        this.sendButton.addEventListener('click', () => this.sendMessage());
        this.userInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });

        // 自動調整 textarea 高度
        this.userInput.addEventListener('input', (e) => {
            e.target.style.height = 'auto';
            e.target.style.height = Math.min(e.target.scrollHeight, 120) + 'px';
        });
    }

    async sendMessage() {
        const message = this.userInput.value.trim();
        if (!message) return;

        // 顯示用戶訊息
        this.addMessage('user', message);
        this.userInput.value = '';
        this.userInput.style.height = 'auto';

        // 禁用發送按鈕
        this.setLoading(true);

        try {
            // 呼叫 API
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    history: this.conversationHistory,
                    user_input: message,
                    conversation_state: this.conversationState
                })
            });

            if (!response.ok) {
                throw new Error(`API 錯誤: ${response.status}`);
            }

            const data = await response.json();

            // 更新對話歷史
            this.conversationHistory.push({
                role: 'user',
                content: message
            });
            this.conversationHistory.push({
                role: 'assistant',
                content: data.reply
            });

            // 更新症狀狀態
            this.conversationState = data.updated_state;
            this.updateSymptomsPanel();

            // 顯示 AI 回應
            this.addMessage('ai', data.reply);

        } catch (error) {
            console.error('發送訊息失敗:', error);
            this.addMessage('ai', '抱歉，系統暫時無法回應。請稍後再試。如果問題持續，請聯絡技術支援。');
        } finally {
            this.setLoading(false);
        }
    }

    addMessage(role, content) {
        const messageWrapper = document.createElement('div');
        messageWrapper.className = `flex ${role === 'user' ? 'justify-end' : 'justify-start'} message-animate`;

        const messageContainer = document.createElement('div');
        messageContainer.className = 'max-w-2xl';

        const messageBubble = document.createElement('div');

        if (role === 'user') {
            // 用戶訊息樣式 (按照 UI_STYLE_GUIDE.md)
            messageBubble.className = 'bg-primary-coral text-white shadow-sm rounded-2xl rounded-tr-md p-5';
            messageBubble.innerHTML = `<p class="leading-relaxed">${this.escapeHtml(content)}</p>`;
        } else {
            // AI 訊息樣式 (按照 UI_STYLE_GUIDE.md)
            messageBubble.className = 'bg-white border border-stone-100 shadow-sm rounded-2xl rounded-tl-md p-5';
            const htmlContent = this.markdownToHtml(content);
            messageBubble.innerHTML = `<div class="text-stone-700 leading-relaxed">${htmlContent}</div>`;
        }

        messageContainer.appendChild(messageBubble);
        messageWrapper.appendChild(messageContainer);
        this.chatMessages.appendChild(messageWrapper);

        // 滾動到最新訊息
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    markdownToHtml(markdown) {
        let html = markdown;

        // 標題
        html = html.replace(/^### (.*$)/gim, '<h3 class="text-lg font-semibold text-warm-charcoal mt-4 mb-2">$1</h3>');
        html = html.replace(/^## (.*$)/gim, '<h2 class="text-xl font-semibold text-warm-charcoal mt-4 mb-2">$1</h2>');
        html = html.replace(/^# (.*$)/gim, '<h1 class="text-2xl font-bold text-warm-charcoal mt-4 mb-3">$1</h1>');

        // 粗體
        html = html.replace(/\*\*(.*?)\*\*/gim, '<strong class="font-semibold text-primary-coral">$1</strong>');

        // 斜體
        html = html.replace(/\*(.*?)\*/gim, '<em class="italic">$1</em>');

        // 清單項目
        html = html.replace(/^\* (.*$)/gim, '<li class="ml-4 mb-1">$1</li>');
        html = html.replace(/^- (.*$)/gim, '<li class="ml-4 mb-1">$1</li>');
        html = html.replace(/^(\d+)\. (.*$)/gim, '<li class="ml-4 mb-1">$2</li>');

        // 包裝清單
        html = html.replace(/(<li>.*<\/li>)/gis, '<ul class="list-disc list-inside space-y-1 my-3">$1</ul>');

        // 段落 (簡化處理)
        const paragraphs = html.split('\n\n');
        html = paragraphs.map(para => {
            if (!para.match(/^<(h\d|ul|ol|li|div)/)) {
                return `<p class="mb-3">${para.replace(/\n/g, '<br>')}</p>`;
            }
            return para;
        }).join('');

        // 警告/免責聲明樣式
        html = html.replace(/⚠️(.*?)(?=<\/p>|$)/gi, '<span class="inline-block mt-2 text-xs text-warm-gray bg-warm-bg border-l-2 border-primary-coral px-3 py-2 rounded">⚠️$1</span>');

        return html;
    }

    updateSymptomsPanel() {
        const symptoms = this.conversationState.symptoms;

        // 更新分泌物顏色
        this.symptomElements.color.textContent = symptoms.discharge_color || '-';

        // 更新分泌物質地
        this.symptomElements.texture.textContent = symptoms.discharge_texture || '-';

        // 更新分泌物氣味
        this.symptomElements.smell.textContent = symptoms.discharge_smell || '-';

        // 更新感覺症狀
        this.symptomElements.sensation.textContent =
            symptoms.sensation && symptoms.sensation.length > 0
                ? symptoms.sensation.join('、')
                : '-';

        // 更新排尿疼痛
        this.symptomElements.urination.textContent =
            symptoms.urination_pain === true ? '是' :
            symptoms.urination_pain === false ? '否' : '-';
    }

    setLoading(loading) {
        this.sendButton.disabled = loading;
        this.userInput.disabled = loading;

        if (loading) {
            this.sendButtonText.classList.add('hidden');
            this.sendButtonLoading.classList.remove('hidden');
        } else {
            this.sendButtonText.classList.remove('hidden');
            this.sendButtonLoading.classList.add('hidden');
        }
    }
}

// 初始化應用程式
document.addEventListener('DOMContentLoaded', () => {
    new IntimaCareApp();
});
