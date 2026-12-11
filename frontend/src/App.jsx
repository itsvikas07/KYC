
import { useState, useEffect, useRef } from "react";

import {
    Bot,
    Menu,
    AlertCircle,
    CheckCircle
} from "lucide-react";

import Sidebar from "./components/Sidebar";
import WelcomeScreen from "./components/WelcomeScreen";
import ChatMessage from "./components/ChatMessage";
import ChatInput from "./components/ChatInput";

import {
    askQuestion,
    uploadDocument
} from "./services/api";

export default function App() {

    const [chats, setChats] = useState([]);

    const [activeChatId, setActiveChatId] = useState(null);

    const [loading, setLoading] = useState(false);

    const [uploading, setUploading] = useState(false);

    const [notice, setNotice] = useState(null);

    const [sidebarOpen, setSidebarOpen] = useState(false);

    const bottomRef = useRef(null);

    const activeChat = chats.find(
        (chat) => chat.id === activeChatId
    );

    const messages = activeChat?.messages || [];

    useEffect(() => {

        bottomRef.current?.scrollIntoView({
            behavior: "smooth"
        });

    }, [messages, loading]);

    function handleNewChat() {

        if (loading) return;

        setActiveChatId(null);

        setNotice(null);

        setSidebarOpen(false);
    }

    function handleSelectChat(chatId) {

        if (loading) return;

        setActiveChatId(chatId);

        setNotice(null);

        setSidebarOpen(false);
    }

    async function handleAsk(question) {

        if (loading || !question.trim()) {
            return;
        }

        setLoading(true);

        setNotice(null);

        const chatId = activeChatId || crypto.randomUUID();

        const userMessage = {
            id: crypto.randomUUID(),
            role: "user",
            content: question
        };

        if (!activeChatId) {

            const newChat = {
                id: chatId,
                title: question,
                messages: [userMessage]
            };

            setChats((previous) => [
                newChat,
                ...previous
            ]);

            setActiveChatId(chatId);

        } else {

            setChats((previous) =>

                previous.map((chat) =>

                    chat.id === chatId
                        ? {
                            ...chat,
                            messages: [
                                ...chat.messages,
                                userMessage
                            ]
                        }
                        : chat

                )
            );
        }

        try {

            const data = await askQuestion(question);

            const assistantMessage = {
                id: crypto.randomUUID(),
                role: "assistant",
                content: data.answer,
                sources: data.sources || []
            };

            setChats((previous) =>

                previous.map((chat) =>

                    chat.id === chatId
                        ? {
                            ...chat,
                            messages: [
                                ...chat.messages,
                                assistantMessage
                            ]
                        }
                        : chat

                )
            );

        } catch (error) {

            console.error(error);

            const errorMessage = {
                id: crypto.randomUUID(),
                role: "assistant",
                content:
                    "Unable to generate an answer. " +
                    "Please check the backend connection " +
                    "and try again.",
                sources: []
            };

            setChats((previous) =>

                previous.map((chat) =>

                    chat.id === chatId
                        ? {
                            ...chat,
                            messages: [
                                ...chat.messages,
                                errorMessage
                            ]
                        }
                        : chat

                )
            );

        } finally {

            setLoading(false);
        }
    }

    async function handleUpload(file) {

        if (uploading) return;

        if (!file.name.toLowerCase().endsWith(".pdf")) {

            setNotice({
                type: "error",
                message: "Only PDF files are allowed."
            });

            return;
        }

        if (file.size > 10 * 1024 * 1024) {

            setNotice({
                type: "error",
                message: "PDF size must not exceed 10 MB."
            });

            return;
        }

        setUploading(true);

        setNotice(null);

        setSidebarOpen(false);

        try {

            const data = await uploadDocument(file);

            setNotice({
                type: "success",
                message:
                    `${file.name} uploaded successfully. ` +
                    `${data.indexed_chunks} chunks indexed.`
            });

        } catch (error) {

            console.error(error);

            setNotice({
                type: "error",
                message:
                    typeof error.response?.data?.detail === "string"
                        ? error.response.data.detail
                        : "Document upload failed."
            });

        } finally {

            setUploading(false);
        }
    }

    return (

        <div className="flex h-dvh
                        bg-[#0b1120] text-slate-200
                        overflow-hidden">

            {/* Desktop sidebar */}

            <div className="hidden md:block shrink-0">

                <Sidebar
                    onNewChat={handleNewChat}
                    onUpload={handleUpload}
                    uploading={uploading}
                    chats={chats}
                    activeChatId={activeChatId}
                    onSelectChat={handleSelectChat}
                    loading={loading}
                    onClose={() => setSidebarOpen(false)}
                />

            </div>

            {/* Mobile sidebar */}

            {sidebarOpen && (

                <div className="fixed inset-0 z-50 md:hidden">

                    <div
                        className="absolute inset-0 bg-black/60"
                        onClick={() => setSidebarOpen(false)}
                    />

                    <div className="relative h-full w-64">

                        <Sidebar
                            onNewChat={handleNewChat}
                            onUpload={handleUpload}
                            uploading={uploading}
                            chats={chats}
                            activeChatId={activeChatId}
                            onSelectChat={handleSelectChat}
                            loading={loading}
                            onClose={() => setSidebarOpen(false)}
                        />

                    </div>

                </div>

            )}

            {/* Main section */}

            <main className="flex-1 flex flex-col min-w-0">

                <header className="flex items-center
                                   gap-3 px-5 py-4
                                   border-b border-slate-800">

                    <button
                        className="md:hidden"
                        onClick={() => setSidebarOpen(true)}
                    >
                        <Menu size={24} />
                    </button>

                    <Bot
                        size={24}
                        className="text-indigo-400"
                    />

                    <div>

                        <h2 className="font-semibold text-white">
                            College Assistant
                        </h2>

                        <p className="text-xs text-slate-400">
                            Document-based AI assistant
                        </p>

                    </div>

                </header>

                {/* Upload notification */}

                {notice && (

                    <div className={`flex items-center gap-3
                        mx-4 mt-4 p-4 rounded-xl
                        ${notice.type === "success"
                            ? "bg-green-500/10 text-green-400"
                            : "bg-red-500/10 text-red-400"
                        }`}>

                        {notice.type === "success"
                            ? <CheckCircle size={20} />
                            : <AlertCircle size={20} />
                        }

                        <p className="text-sm">
                            {notice.message}
                        </p>

                    </div>

                )}

                {/* Chat section */}

                <div className="flex-1 overflow-y-auto
                                px-4 md:px-8 py-6">

                    <div className="max-w-3xl mx-auto
                                    min-h-full">

                        {messages.length === 0 ? (

                            <WelcomeScreen onAsk={handleAsk} />

                        ) : (

                            <div className="space-y-8">

                                {messages.map((message) => (

                                    <ChatMessage
                                        key={message.id}
                                        message={message}
                                    />

                                ))}

                            </div>

                        )}

                        {/* Loading animation */}

                        {loading && (

                            <div className="flex items-center
                                            gap-3 mt-8">

                                <div className="bg-indigo-500/20
                                                p-2 rounded-xl">

                                    <Bot
                                        size={22}
                                        className="text-indigo-400"
                                    />

                                </div>

                                <div className="flex gap-1">

                                    <span className="w-2 h-2
                                        bg-indigo-400 rounded-full
                                        animate-bounce"
                                    />

                                    <span className="w-2 h-2
                                        bg-indigo-400 rounded-full
                                        animate-bounce
                                        [animation-delay:150ms]"
                                    />

                                    <span className="w-2 h-2
                                        bg-indigo-400 rounded-full
                                        animate-bounce
                                        [animation-delay:300ms]"
                                    />

                                </div>

                                <p className="text-sm text-slate-400">

                                    Searching college documents...

                                </p>

                            </div>

                        )}

                        <div ref={bottomRef} />

                    </div>

                </div>

                {/* Input section */}

                <footer className="p-4 md:px-8
                                   border-t border-slate-800">

                    <div className="max-w-3xl mx-auto">

                        <ChatInput
                            onAsk={handleAsk}
                            loading={loading}
                        />

                    </div>

                </footer>

            </main>

        </div>
    );
}