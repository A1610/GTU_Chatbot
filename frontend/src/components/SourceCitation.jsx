import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ExternalLink, Calendar, ChevronDown, ChevronUp } from 'lucide-react';

const SourceCitation = ({ sources }) => {
    const [isExpanded, setIsExpanded] = useState(false);

    if (!sources || sources.length === 0) return null;

    return (
        <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-3"
        >
            <button
                onClick={() => setIsExpanded(!isExpanded)}
                className="flex items-center gap-2 text-sm text-yellow-400 hover:text-yellow-300 transition-colors mb-2"
            >
                {isExpanded ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />}
                <span className="font-medium">
                    {sources.length} Source{sources.length > 1 ? 's' : ''}
                </span>
            </button>

            <AnimatePresence>
                {isExpanded && (
                    <motion.div
                        initial={{ opacity: 0, height: 0 }}
                        animate={{ opacity: 1, height: 'auto' }}
                        exit={{ opacity: 0, height: 0 }}
                        className="space-y-2"
                    >
                        {sources.map((source, idx) => (
                            <motion.div
                                key={idx}
                                initial={{ x: -20, opacity: 0 }}
                                animate={{ x: 0, opacity: 1 }}
                                transition={{ delay: idx * 0.1 }}
                                className="p-3 rounded-lg bg-yellow-400/10 border border-yellow-400/30 hover:bg-yellow-400/20 transition-all group"
                            >
                                <div className="flex items-start justify-between gap-2">
                                    <div className="flex-1">
                                        <h4 className="text-sm font-medium text-yellow-100 mb-1">
                                            {idx + 1}. {source.title || 'GTU Document'}
                                        </h4>

                                        {source.date && (
                                            <div className="flex items-center gap-1 text-xs text-gray-400 mb-1">
                                                <Calendar className="w-3 h-3" />
                                                <span>{source.date}</span>
                                            </div>
                                        )}

                                        {source.category && (
                                            <span className="inline-block px-2 py-0.5 rounded-full bg-blue-500/20 text-blue-300 text-xs">
                                                {source.category}
                                            </span>
                                        )}
                                    </div>

                                    {source.url && (
                                        <a
                                            href={source.url}
                                            target="_blank"
                                            rel="noopener noreferrer"
                                            className="flex items-center gap-1 px-3 py-1.5 rounded-lg bg-teal-600 hover:bg-teal-700 text-white text-xs font-medium transition-all shadow-sm"
                                        >
                                            <span>View</span>
                                            <ExternalLink className="w-3 h-3" />
                                        </a>
                                    )}
                                </div>
                            </motion.div>
                        ))}
                    </motion.div>
                )}
            </AnimatePresence>
        </motion.div>
    );
};

export default SourceCitation;
