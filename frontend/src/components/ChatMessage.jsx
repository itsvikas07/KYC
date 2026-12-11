
import { Bot, User } from "lucide-react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import SourceCard from "./SourceCard";

export default function ChatMessage({ message }) {

    const isUser = message.role === "user";

    if (isUser) {

        return (
            <div className="flex justify-end gap-3">

                <div className="bg-indigo-600
                                text-white px-5 py-3
                                rounded-2xl rounded-tr-sm
                                max-w-[85%]
                                whitespace-pre-wrap">

                    {message.content}

                </div>

                <div className="bg-slate-800 p-2
                                rounded-xl h-fit">

                    <User size={20} />

                </div>

            </div>
        );
    }

    return (

        <div className="flex items-start gap-3">

            <div className="bg-indigo-500/20
                            p-2 rounded-xl shrink-0">

                <Bot
                    size={22}
                    className="text-indigo-400"
                />

            </div>

            <div className="flex-1 min-w-0">

                <p className="text-sm font-semibold
                              text-indigo-400 mb-2">
                    KYC Assistant
                </p>

                <div className="markdown-content
                                text-slate-200
                                leading-relaxed
                                break-words">

                    <ReactMarkdown
                        remarkPlugins={[remarkGfm]}
                    >
                        {message.content}
                    </ReactMarkdown>

                </div>

                {message.sources?.length > 0 && (

                    <div className="mt-5 space-y-3">

                        <p className="text-xs uppercase
                                      tracking-wider
                                      text-slate-400">

                            Referenced Sources

                        </p>

                        {message.sources.map((source) => (

                            <SourceCard
                                key={`${source.document_id}-${source.chunk_id}`}
                                source={source}
                            />

                        ))}

                    </div>

                )}

            </div>

        </div>

    );
}