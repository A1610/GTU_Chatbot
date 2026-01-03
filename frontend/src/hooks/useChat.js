import { useState, useCallback } from 'react';
import { chatService } from '../services/api';

export const useChat = () => {
    const [messages, setMessages] = useState([]);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState(null);

    const sendMessage = useCallback(async (userMessage) => {
        setIsLoading(true);
        setError(null);

        // Add user message immediately
        const userMsg = {
            role: 'user',
            content: userMessage,
            timestamp: new Date(),
        };

        setMessages((prev) => [...prev, userMsg]);

        // Prepare conversation history (exclude current message)
        const history = messages.map((msg) => ({
            role: msg.role,
            content: msg.content,
        }));

        let assistantMessage = {
            role: 'assistant',
            content: '',
            sources: [],
            timestamp: new Date(),
        };

        let messageIndex = null;

        const onChunk = (chunk) => {
            if (chunk.type === 'sources') {
                assistantMessage.sources = chunk.data || [];
            } else if (chunk.type === 'content') {
                assistantMessage.content += chunk.data;

                setMessages((prev) => {
                    if (messageIndex === null) {
                        messageIndex = prev.length;
                        return [...prev, { ...assistantMessage }];
                    } else {
                        const newMessages = [...prev];
                        newMessages[messageIndex] = { ...assistantMessage };
                        return newMessages;
                    }
                });
            } else if (chunk.type === 'error') {
                setError(chunk.data);
            }
        };

        const onComplete = () => {
            setIsLoading(false);
        };

        const onError = (err) => {
            setError(err.message || 'An error occurred');
            setIsLoading(false);
        };

        await chatService.streamChat(userMessage, history, onChunk, onComplete, onError);
    }, [messages]);

    const clearMessages = useCallback(() => {
        setMessages([]);
    }, []);

    return {
        messages,
        isLoading,
        error,
        sendMessage,
        clearMessages,
    };
};
