import React from 'react';
import { useChat } from './hooks/useChat';
import Header from './components/Header';
import Sidebar from './components/Sidebar';
import ChatInterface from './components/ChatInterface';

function App() {
    const { messages, isLoading, error, sendMessage, clearMessages } = useChat();

    return (
        <div className="min-h-screen flex flex-col">
            <Header />

            <div className="flex-1 flex overflow-hidden">
                <Sidebar onClearChat={clearMessages} />

                <main className="flex-1 flex flex-col">
                    <ChatInterface
                        messages={messages}
                        isLoading={isLoading}
                        onSendMessage={sendMessage}
                    />

                    {error && (
                        <div className="mx-6 mb-6 p-4 rounded-lg bg-red-50 border border-red-300 text-red-700 text-sm">
                            <strong>Error:</strong> {error}
                        </div>
                    )}
                </main>
            </div>

            {/* Footer */}
            <footer className="py-3 px-6 glass-effect border-t border-gray-200/50 text-center text-xs text-gray-600">
                <p>
                    Powered by RAG + Ollama (Phi-3 Mini) • Real-time web scraping • ChromaDB Vector Database
                </p>
            </footer>
        </div>
    );
}

export default App;
