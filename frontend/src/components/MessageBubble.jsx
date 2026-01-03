import React from 'react';
import { motion } from 'framer-motion';
import { User, Bot } from 'lucide-react';
import SourceCitation from './SourceCitation';

const MessageBubble = ({ message, index }) => {
    const isUser = message.role === 'user';

    return (
        <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            transition={{ duration: 0.4, delay: index * 0.1 }}
            className={`flex gap-3 ${isUser ? 'flex-row-reverse' : 'flex-row'} mb-6`}
        >
            {/* Avatar */}
            <motion.div
                whileHover={{ scale: 1.1, rotate: 5 }}
                className={`flex-shrink-0 w-10 h-10 rounded-full flex items-center justify-center ${isUser
                    ? 'bg-gradient-to-br from-orange-500 to-coral-500'
                    : 'bg-gradient-to-br from-teal-500 to-emerald-600'
                    } shadow-lg`}
            >
                {isUser ? <User className="w-5 h-5 text-white" /> : <Bot className="w-5 h-5 text-white" />}
            </motion.div>

            {/* Message Content */}
            <div className={`flex-1 max-w-3xl ${isUser ? 'items-end' : 'items-start'} flex flex-col`}>
                <div
                    className={`px-5 py-3 rounded-2xl ${isUser
                        ? 'bg-gradient-to-r from-orange-500 to-rose-500 text-white rounded-tr-none'
                        : 'glass-effect border border-gray-200/50 text-gray-800 rounded-tl-none'
                        } shadow-xl`}
                >
                    <div className="whitespace-pre-wrap leading-relaxed">
                        {message.content}
                    </div>
                </div>

                {/* Sources for assistant messages */}
                {!isUser && message.sources && (
                    <div className="mt-2 ml-2">
                        <SourceCitation sources={message.sources} />
                    </div>
                )}

                {/* Timestamp */}
                <span className={`text-xs text-gray-500 mt-1 ${isUser ? 'mr-2' : 'ml-2'}`}>
                    {new Date(message.timestamp).toLocaleTimeString()}
                </span>
            </div>
        </motion.div>
    );
};

// Typing Indicator Component
export const TypingIndicator = () => (
    <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        className="flex gap-3 mb-6"
    >
        <div className="flex-shrink-0 w-10 h-10 rounded-full bg-gradient-to-br from-teal-500 to-emerald-600 flex items-center justify-center shadow-lg">
            <Bot className="w-5 h-5 text-white" />
        </div>

        <div className="glass-effect border border-gray-200/50 px-5 py-3 rounded-2xl rounded-tl-none">
            <div className="flex gap-1.5">
                <div className="w-2 h-2 rounded-full bg-teal-500 typing-dot"></div>
                <div className="w-2 h-2 rounded-full bg-emerald-500 typing-dot"></div>
                <div className="w-2 h-2 rounded-full bg-orange-500 typing-dot"></div>
            </div>
        </div>
    </motion.div>
);

export default MessageBubble;
