import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Send, Loader2 } from 'lucide-react';

const ChatInput = ({ onSend, disabled }) => {
    const [input, setInput] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (input.trim() && !disabled) {
            onSend(input);
            setInput('');
        }
    };

    const handleKeyPress = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSubmit(e);
        }
    };

    return (
        <motion.form
            onSubmit={handleSubmit}
            initial={{ y: 50, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ delay: 0.2 }}
            className="relative"
        >
            <div className="glass-effect rounded-2xl p-2 border border-gray-200 focus-within:border-teal-500 transition-all">
                <textarea
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyPress={handleKeyPress}
                    disabled={disabled}
                    placeholder="Ask me anything about GTU..."
                    rows={1}
                    className="w-full bg-transparent text-gray-800 placeholder-gray-500 px-4 py-3 outline-none resize-none max-h-32"
                    style={{ minHeight: '56px' }}
                />

                <div className="flex items-center justify-between px-2">
                    <span className="text-xs text-gray-500">
                        Press Enter to send, Shift+Enter for new line
                    </span>

                    <motion.button
                        type="submit"
                        disabled={disabled || !input.trim()}
                        whileHover={{ scale: 1.05 }}
                        whileTap={{ scale: 0.95 }}
                        className="px-6 py-2.5 rounded-xl bg-gradient-to-r from-teal-500 to-emerald-600 hover:from-teal-600 hover:to-emerald-700 disabled:from-gray-400 disabled:to-gray-500 disabled:cursor-not-allowed text-white font-medium transition-all shadow-lg shadow-teal-500/30 flex items-center gap-2"
                    >
                        {disabled ? (
                            <>
                                <Loader2 className="w-4 h-4 animate-spin" />
                                <span>Thinking...</span>
                            </>
                        ) : (
                            <>
                                <Send className="w-4 h-4" />
                                <span>Send</span>
                            </>
                        )}
                    </motion.button>
                </div>
            </div>
        </motion.form>
    );
};

export default ChatInput;
