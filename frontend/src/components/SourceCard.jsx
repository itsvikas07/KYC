
import { useState } from "react";

import {
    FileText,
    ChevronDown,
    ChevronUp
} from "lucide-react";

export default function SourceCard({ source }) {

    const [expanded, setExpanded] = useState(false);

    return (
        <div className="bg-slate-900 border
                        border-slate-700 rounded-xl
                        overflow-hidden">

            <button
                onClick={() => setExpanded(!expanded)}
                className="flex items-center gap-3
                           w-full p-3 text-left"
            >

                <FileText
                    size={22}
                    className="text-indigo-400 shrink-0"
                />

                <div className="flex-1 min-w-0">

                    <p className="text-sm font-medium
                                  text-slate-200 truncate">
                        {source.document_name}
                    </p>

                    <p className="text-xs text-slate-400 mt-1">
                        Source {source.source_id}
                        {" · "}
                        Page {source.page_number}
                    </p>

                </div>

                {expanded
                    ? <ChevronUp size={16} />
                    : <ChevronDown size={16} />
                }

            </button>

            {expanded && (

                <div className="border-t border-slate-700
                                p-4 text-sm text-slate-300
                                leading-relaxed">

                    <p>{source.text}</p>

                    {source.rerank_score != null && (

                        <p className="text-xs
                                      text-slate-500 mt-4">

                            Rerank score:{" "}
                            {source.rerank_score.toFixed(4)}

                        </p>

                    )}

                </div>

            )}

        </div>
    );
}