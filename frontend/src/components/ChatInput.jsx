
import { useState } from "react";
import { Send, LoaderCircle } from "lucide-react";

export default function ChatInput({ onAsk, loading }) {

    const [question, setQuestion] = useState("");

    function handleSubmit(event) {

        event.preventDefault();

        if (!question.trim() || loading) {
            return;
        }

        onAsk(question.trim());

        setQuestion("");
    }

    return (

        <form onSubmit={handleSubmit}>

            <div className="flex items-center gap-3
                            bg-slate-900 border
                            border-slate-700
                            rounded-2xl p-3
                            focus-within:border-indigo-500
                            transition-all">

                <input
                    type="text"
                    value={question}
                    maxLength={2000}
                    onChange={(event) =>
                        setQuestion(event.target.value)
                    }
                    placeholder="Ask anything about your college..."
                    className="flex-1 min-w-0 bg-transparent
                               outline-none text-slate-200
                               placeholder:text-slate-500
                               px-2 py-2"
                />

                <button
                    type="submit"
                    disabled={loading || !question.trim()}
                    className="bg-indigo-600
                               hover:bg-indigo-500
                               disabled:opacity-40
                               p-3 rounded-xl
                               transition-all"
                >

                    {loading ? (

                        <LoaderCircle
                            size={20}
                            className="animate-spin"
                        />

                    ) : (

                        <Send size={20} />

                    )}

                </button>

            </div>

            <p className="text-xs text-slate-500
                          text-center mt-3">

                KYC generates answers from indexed college
                documents. Verify important information.

            </p>

        </form>
    );
}