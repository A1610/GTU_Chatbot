import React from 'react';
import { motion } from 'framer-motion';
import { GraduationCap, Sparkles } from 'lucide-react';

const Header = () => {
    return (
        <motion.header
            initial={{ y: -50, opacity: 0 }}
            animate={{ y: 0, opacity: 1 }}
            transition={{ duration: 0.6 }}
            className="relative z-10 py-6 px-6 glass-effect border-b border-white/10"
        >
            <div className="max-w-7xl mx-auto flex items-center justify-between">
                <div className="flex items-center gap-4">
                    <motion.div
                        animate={{ rotate: [0, 10, -10, 0] }}
                        transition={{ duration: 2, repeat: Infinity, repeatDelay: 3 }}
                        className="relative"
                    >
                        <GraduationCap className="w-10 h-10 text-teal-600" />
                        <Sparkles className="w-4 h-4 text-orange-500 absolute -top-1 -right-1" />
                    </motion.div>

                    <div>
                        <h1 className="text-3xl font-bold font-['Poppins'] gradient-text">
                            GTU Virtual Assistant
                        </h1>
                        <motion.p
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            transition={{ delay: 0.3 }}
                            className="text-sm text-gray-600"
                        >
                            Your AI-powered guide to Gujarat Technological University
                        </motion.p>
                    </div>
                </div>

                <motion.div
                    animate={{ scale: [1, 1.05, 1] }}
                    transition={{ duration: 2, repeat: Infinity }}
                    className="hidden md:flex items-center gap-2 px-4 py-2 rounded-full bg-gradient-to-r from-teal-500/20 to-emerald-500/20 border border-teal-400/30"
                >
                    <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></div>
                    <span className="text-sm text-teal-700">AI Online</span>
                </motion.div>
            </div>
        </motion.header>
    );
};

export default Header;
