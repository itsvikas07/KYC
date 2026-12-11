
import axios from "axios";

const api = axios.create({
    baseURL: import.meta.env.VITE_API_URL,
    timeout: 120000
});

export async function askQuestion(question) {

    console.log("Question:", question);

    const payload = {
        question: question,
        top_k: 5
    };

    const response = await api.post(
        "/rag/ask",
        payload
    );

    return response.data;
}

export async function uploadDocument(file) {

    const formData = new FormData();

    formData.append("file", file);

    const response = await api.post(
        "/upload",
        formData,
        {
            timeout: 300000
        }
    );

    return response.data;
}
