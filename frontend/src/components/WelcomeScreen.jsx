
import {
    GraduationCap,
    BookOpen,
    CalendarDays,
    Network,
    Award
} from "lucide-react";

const suggestions = [
    {
        icon: Network,
        title: "Explore courses",
        question: "What is 23N504?"
    },
    {
        icon: BookOpen,
        title: "Understand syllabus",
        question: "Explain the Computer Networks syllabus."
    },
    {
        icon: CalendarDays,
        title: "Semester information",
        question: "What are the subjects in semester V?"
    },
    {
        icon: Award,
        title: "Course credits",
        question: "How many credits does Computer Networks carry?"
    }
];

export default function WelcomeScreen({ onAsk }) {

    return (
        <div className="flex flex-col items-center
                        justify-center min-h-full py-12">

            <div className="bg-indigo-500/15 p-5
                            rounded-3xl mb-6">

                <GraduationCap
                    size={48}
                    className="text-indigo-400"
                />

            </div>

            <h1 className="text-4xl font-bold
                           text-center text-white">
                Know Your College
            </h1>

            <p className="text-slate-400 text-center
                          max-w-md mt-4">

                Your intelligent college assistant.
                Ask questions about courses, syllabus,
                credits and academic regulations.

            </p>

            <div className="grid grid-cols-1
                            sm:grid-cols-2 gap-4
                            w-full max-w-2xl mt-10">

                {suggestions.map((item) => (

                    <button
                        key={item.title}
                        onClick={() => onAsk(item.question)}
                        className="bg-slate-900 border
                                   border-slate-800
                                   rounded-2xl p-5 text-left
                                   hover:border-indigo-500
                                   hover:bg-slate-800
                                   transition-all"
                    >

                        <item.icon
                            className="text-indigo-400 mb-3"
                            size={24}
                        />

                        <h3 className="font-semibold text-white">
                            {item.title}
                        </h3>

                        <p className="text-sm text-slate-400 mt-2">
                            {item.question}
                        </p>

                    </button>

                ))}

            </div>

        </div>
    );
}
