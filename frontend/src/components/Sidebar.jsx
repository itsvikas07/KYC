
import { useRef } from "react";

import {
    GraduationCap,
    Plus,
    Upload,
    LoaderCircle,
    MessageSquare,
    X
} from "lucide-react";

export default function Sidebar({
    onNewChat,
    onUpload,
    uploading,
    chats,
    activeChatId,
    onSelectChat,
    loading,
    onClose
}) {

    const fileInput = useRef(null);

    function handleFileChange(event) {

        const file = event.target.files[0];

        if (file) {
            onUpload(file);
        }

        event.target.value = "";
    }

    return (

        <aside className="w-64 h-full bg-slate-900
                          border-r border-slate-800
                          flex flex-col p-4">

            <div className="flex items-center gap-3 mb-8">

                <GraduationCap
                    size={32}
                    className="text-indigo-400"
                />

                <div className="flex-1">

                    <h1 className="text-xl font-bold text-white">
                        KYC
                    </h1>

                    <p className="text-xs text-slate-400">
                        Know Your College
                    </p>

                </div>

                <button
                    onClick={onClose}
                    className="md:hidden text-slate-400"
                >
                    <X size={20} />
                </button>

            </div>

            <button
                onClick={onNewChat}
                disabled={loading}
                className="flex items-center justify-center
                           gap-2 bg-indigo-600
                           hover:bg-indigo-500
                           disabled:opacity-50
                           rounded-xl p-3 font-medium"
            >

                <Plus size={20} />
                New Chat

            </button>

            <p className="text-xs text-slate-500
                          uppercase tracking-wider
                          mt-8 mb-3">

                Recent Chats

            </p>

            <div className="flex-1 overflow-y-auto space-y-2">

                {chats.map((chat) => (

                    <button
                        key={chat.id}
                        disabled={loading}
                        onClick={() => onSelectChat(chat.id)}
                        className={`flex items-center gap-3
                            w-full p-3 rounded-xl text-left
                            text-sm transition-all
                            ${activeChatId === chat.id
                                ? "bg-slate-700 text-white"
                                : "text-slate-400 hover:bg-slate-800"
                            }`}
                    >

                        <MessageSquare
                            size={16}
                            className="shrink-0"
                        />

                        <span className="truncate">
                            {chat.title}
                        </span>

                    </button>

                ))}

            </div>

            <input
                ref={fileInput}
                type="file"
                accept=".pdf,application/pdf"
                onChange={handleFileChange}
                className="hidden"
            />

            <button
                disabled={uploading}
                onClick={() => fileInput.current.click()}
                className="flex items-center justify-center
                           gap-2 border border-slate-700
                           hover:bg-slate-800
                           rounded-xl p-3
                           disabled:opacity-50"
            >

                {uploading ? (

                    <LoaderCircle
                        size={18}
                        className="animate-spin"
                    />

                ) : (

                    <Upload size={18} />

                )}

                {uploading
                    ? "Indexing PDF..."
                    : "Upload Document"
                }

            </button>

            <p className="text-xs text-slate-500
                          text-center mt-4">

                KYC · College AI Assistant

            </p>

        </aside>

    );
}