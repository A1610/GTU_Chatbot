import React, { useRef, useEffect } from 'react';
import { motion } from 'framer-motion';
import MessageBubble, { TypingIndicator } from './MessageBubble';
import ChatInput from './ChatInput';

const ChatInterface = ({ messages, isLoading, onSendMessage }) => {
    const messagesEndRef = useRef(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages]);

    return (
        <div className="flex-1 flex flex-col h-full relative overflow-hidden">
            {/* Animated Background Blobs */}
            <div className="absolute inset-0 overflow-hidden pointer-events-none">
                <div className="absolute top-10 left-10 w-72 h-72 bg-teal-400/20 rounded-full blur-3xl animate-blob"></div>
                <div className="absolute top-40 right-10 w-72 h-72 bg-emerald-400/20 rounded-full blur-3xl animate-blob animation-delay-2000"></div>
                <div className="absolute -bottom-8 left-1/2 w-72 h-72 bg-orange-400/20 rounded-full blur-3xl animate-blob animation-delay-4000"></div>
            </div>

            {/* Messages Container */}
            <div className="flex-1 overflow-y-auto px-6 py-8 relative z-10">
                {messages.length === 0 ? (
                    <motion.div
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="h-full flex flex-col items-center justify-center text-center"
                    >
                        <motion.div
                            animate={{ scale: [1, 1.05, 1] }}
                            transition={{ duration: 2, repeat: Infinity }}
                            className="mb-6"
                        >
                            <div className="w-24 h-24 rounded-full bg-gradient-to-br from-teal-500 to-emerald-600 flex items-center justify-center shadow-2xl">
                                <span className="text-4xl">🎓</span>
                            </div>
                        </motion.div>

                        <h2 className="text-2xl font-bold gradient-text mb-3">
                            Welcome to GTU Virtual Assistant!
                        </h2>
                        <p className="text-gray-600 max-w-md mb-8">
                            Ask me anything about Gujarat Technological University - admissions, results, courses, notifications, and more!
                        </p>

                        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 max-w-2xl">
                            {[
                                'How do I check my GTU exam results?',
                                'What are the eligibility criteria for B.Tech?',
                                'Show me latest GTU notifications',
                                'How to access student portal?',
                            ].map((question, idx) => (
                                <motion.button
                                    key={idx}
                                    onClick={() => onSendMessage(question)}
                                    whileHover={{ scale: 1.05 }}
                                    whileTap={{ scale: 0.95 }}
                                    initial={{ opacity: 0, y: 20 }}
                                    animate={{ opacity: 1, y: 0 }}
                                    transition={{ delay: idx * 0.1 }}
                                    className="px-4 py-3 rounded-xl glass-effect border border-gray-300 hover:border-teal-500 text-sm text-gray-700 hover:text-teal-700 transition-all text-left"
                                >
                                    {question}
                                </motion.button>
                            ))}
                        </div>
                    </motion.div>
                ) : (
                    <>
                        {messages.map((message, index) => (
                            <MessageBubble key={index} message={message} index={index} />
                        ))}

                        {isLoading && <TypingIndicator />}

                        <div ref={messagesEndRef} />
                    </>
                )}
            </div>

            {/* Input Area */}
            <div className="px-6 pb-6 relative z-10">
                <ChatInput onSend={onSendMessage} disabled={isLoading} />
            </div>
        </div>
    );
};

export default ChatInterface;
