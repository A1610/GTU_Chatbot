import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export const chatService = {
    /**
     * Stream chat messages using Server-Sent Events
     */
    async streamChat(message, conversationHistory, onChunk, onComplete, onError) {
        try {
            const response = await fetch(`${API_BASE_URL}/api/chat/stream`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message,
                    conversation_history: conversationHistory,
                    stream: true,
                }),
            });

            const reader = response.body.getReader();
            const decoder = new TextDecoder();

            while (true) {
                const { value, done } = await reader.read();
                if (done) break;

                const chunk = decoder.decode(value);
                const lines = chunk.split('\n');

                for (const line of lines) {
                    if (line.startsWith('data: ')) {
                        const data = line.slice(6);
                        try {
                            const parsed = JSON.parse(data);
                            onChunk(parsed);

                            if (parsed.type === 'done') {
                                onComplete();
                                return;
                            }
                        } catch (e) {
                            // Skip invalid JSON
                        }
                    }
                }
            }
        } catch (error) {
            console.error('Stream error:', error);
            onError(error);
        }
    },

    /**
     * Check backend health
     */
    async getHealth() {
        const response = await api.get('/api/health');
        return response.data;
    },

    /**
     * Get database statistics
     */
    async getDBStats() {
        const response = await api.get('/api/admin/db/stats');
        return response.data;
    },

    /**
     * Trigger manual scraping
     */
    async triggerScraping() {
        const response = await api.post('/api/admin/scrape/trigger');
        return response.data;
    },
};

export default api;
