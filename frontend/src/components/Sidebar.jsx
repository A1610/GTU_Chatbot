import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
    Home,
    Activity,
    Database,
    ExternalLink,
    Trash2,
    ChevronRight,
    RefreshCw
} from 'lucide-react';
import { chatService } from '../services/api';

const Sidebar = ({ onClearChat }) => {
    const [health, setHealth] = useState(null);
    const [dbStats, setDbStats] = useState(null);
    const [loading, setLoading] = useState({});

    const checkHealth = async () => {
        setLoading(prev => ({ ...prev, health: true }));
        try {
            const data = await chatService.getHealth();
            setHealth(data);
        } catch (error) {
            console.error('Health check failed:', error);
        } finally {
            setLoading(prev => ({ ...prev, health: false }));
        }
    };

    const checkDBStats = async () => {
        setLoading(prev => ({ ...prev, db: true }));
        try {
            const data = await chatService.getDBStats();
            setDbStats(data);
        } catch (error) {
            console.error('DB stats failed:', error);
        } finally {
            setLoading(prev => ({ ...prev, db: false }));
        }
    };

    const quickLinks = [
        { name: 'GTU Official', url: 'https://www.gtu.ac.in', icon: Home },
        { name: 'Student Portal', url: 'https://student.gtu.ac.in', icon: Activity },
        { name: 'Results Portal', url: 'https://www.gturesults.in', icon: Database },
    ];

    return (
        <motion.aside
            initial={{ x: -300 }}
            animate={{ x: 0 }}
            transition={{ type: 'spring', damping: 20 }}
            className="w-80 glass-effect border-r border-gray-200/50 p-6 overflow-y-auto"
        >
            {/* About Section */}
            <div className="mb-8">
                <h3 className="text-lg font-semibold text-emerald-700 mb-3 flex items-center gap-2">
                    <Activity className="w-5 h-5" />
                    About
                </h3>
                <p className="text-sm text-gray-600 leading-relaxed">
                    Get real-time information about GTU including notifications, exam results, admissions, courses, and official services.
                </p>
            </div>

            {/* System Status */}
            <div className="mb-8">
                <h3 className="text-lg font-semibold text-emerald-700 mb-3 flex items-center gap-2">
                    <Activity className="w-5 h-5" />
                    System Status
                </h3>

                <button
                    onClick={checkHealth}
                    disabled={loading.health}
                    className="w-full mb-3 px-4 py-2.5 rounded-lg bg-emerald-500/20 hover:bg-emerald-500/30 border border-emerald-400/30 text-sm text-emerald-700 transition-all flex items-center justify-between group"
                >
                    <span>Check Health</span>
                    {loading.health ? (
                        <RefreshCw className="w-4 h-4 animate-spin" />
                    ) : (
                        <ChevronRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
                    )}
                </button>

                <AnimatePresence>
                    {health && (
                        <motion.div
                            initial={{ opacity: 0, height: 0 }}
                            animate={{ opacity: 1, height: 'auto' }}
                            exit={{ opacity: 0, height: 0 }}
                            className="mb-3 p-3 rounded-lg bg-emerald-50 border border-emerald-300"
                        >
                            <div className="flex items-center gap-2 text-emerald-700 text-sm">
                                <div className="w-2 h-2 rounded-full bg-emerald-500"></div>
                                <span>Backend Healthy</span>
                            </div>
                            {health.details && (
                                <div className="mt-2 text-xs text-gray-600">
                                    Docs: {health.details.total_documents || 0}
                                </div>
                            )}
                        </motion.div>
                    )}
                </AnimatePresence>

                <button
                    onClick={checkDBStats}
                    disabled={loading.db}
                    className="w-full px-4 py-2.5 rounded-lg bg-emerald-500/20 hover:bg-emerald-500/30 border border-emerald-400/30 text-sm text-emerald-700 transition-all flex items-center justify-between group"
                >
                    <span>DB Statistics</span>
                    {loading.db ? (
                        <RefreshCw className="w-4 h-4 animate-spin" />
                    ) : (
                        <Database className="w-4 h-4 group-hover:scale-110 transition-transform" />
                    )}
                </button>

                <AnimatePresence>
                    {dbStats && (
                        <motion.div
                            initial={{ opacity: 0, height: 0 }}
                            animate={{ opacity: 1, height: 'auto' }}
                            exit={{ opacity: 0, height: 0 }}
                            className="mt-3 p-3 rounded-lg bg-emerald-50 border border-emerald-300"
                        >
                            <div className="text-sm text-emerald-700 mb-2">
                                Total Documents: <span className="font-bold">{dbStats.total_documents}</span>
                            </div>
                            <div className="text-xs text-gray-600 space-y-1">
                                {dbStats.collections?.map((col, idx) => (
                                    <div key={idx}>• {col}</div>
                                ))}
                            </div>
                        </motion.div>
                    )}
                </AnimatePresence>
            </div>

            {/* Quick Links */}
            <div className="mb-8">
                <h3 className="text-lg font-semibold text-teal-700 mb-3 flex items-center gap-2">
                    <ExternalLink className="w-5 h-5" />
                    Quick Links
                </h3>
                <div className="space-y-2">
                    {quickLinks.map((link, idx) => (
                        <motion.a
                            key={idx}
                            href={link.url}
                            target="_blank"
                            rel="noopener noreferrer"
                            whileHover={{ x: 5 }}
                            className="flex items-center gap-3 px-4 py-2.5 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10 transition-all group"
                        >
                            <link.icon className="w-4 h-4 text-teal-600" />
                            <span className="text-sm text-gray-700 group-hover:text-teal-700">
                                {link.name}
                            </span>
                            <ExternalLink className="w-3 h-3 text-gray-500 ml-auto opacity-0 group-hover:opacity-100 transition-opacity" />
                        </motion.a>
                    ))}
                </div>
            </div>

            {/* Clear Chat */}
            <button
                onClick={onClearChat}
                className="w-full px-4 py-2.5 rounded-lg bg-red-500/20 hover:bg-red-500/30 border border-red-400/30 text-sm text-red-700 font-medium transition-all flex items-center justify-center gap-2 group"
            >
                <Trash2 className="w-4 h-4 group-hover:scale-110 transition-transform" />
                Clear Chat History
            </button>
        </motion.aside>
    );
};

export default Sidebar;
