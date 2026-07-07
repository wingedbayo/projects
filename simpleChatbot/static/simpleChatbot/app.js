// ========================================================================================
// Chat input group
import { marked } from "https://cdn.jsdelivr.net/npm/marked/lib/marked.esm.js";

async function receive_gpt_stream_response() {
    const user_query = document.getElementById("simple-chatbot-chat-input").value;
    const chat_window = document.getElementById("simple-chatbot-chat-window");
    const user_chat = document.createElement("p");
    const header = document.getElementById("simple-chatbot-header");
    user_chat.classList.add("simple-chatbot-user-chat");
    user_chat.textContent = user_query;
    chat_window.append(user_chat);
    document.getElementById("simple-chatbot-chat-input").value = "";
    const chat_response = document.createElement("p");
    chat_response.classList.add("simple-chatbot-chat-response");

    if (chat_window.childElementCount > 0) {
        header.style.display = "none";
    }


    // Server comms
    let full_response = "";
    const fastapi_url = "http://127.0.0.1:9000/chat/stream/";
    const response = await fetch(
        fastapi_url,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ prompt: user_query, unique_id: chat_uuid })
        }
    )
    const reader = response.body.getReader();
    while (true) {
        const { done, value } = await reader.read();

        if (done) {
            return;
        }

        // Display chat comms
        const decoded_value = new TextDecoder().decode(value);
        full_response += decoded_value;
        chat_response.innerHTML = marked.parse(full_response);
        let dom_sanitizing = DOMPurify.sanitize(chat_response);
        chat_window.append(chat_response);
        chat_window.scrollTop = chat_window.scrollHeight;
    }

}

const button = document.getElementById("simple-chatbot-chat-submit-button");
let chat_uuid = crypto.randomUUID();
const user_input = document.getElementById("simple-chatbot-chat-input");
const chat_window = document.getElementById("simple-chatbot-chat-window");

button.addEventListener("click", receive_gpt_stream_response);

user_input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        event.preventDefault();
        button.click();
        chat_window.scrollTop = chat_window.scrollHeight;
    }
});

user_input.addEventListener("keyup", () => {
    if (user_input.value.length === 0) {
        button.disabled = true;
    } else {
        button.disabled = false;
    }
});

// ========================================================================================
// Upload file button
const fileInput = document.getElementById("simple-chatbot-fileInput");
const fileButton = document.getElementById("simple-chatbot-fileSelect");

fileButton.addEventListener("click", (e) => {
    if (fileInput) {
        fileInput.click();
    }
});

// ========================================================================================
// New chat thread (need to tell the backend to store the conversation history and reset frontend)
const new_chat_button = document.getElementById("simple-chatbot-new-chat");
new_chat_button.addEventListener("click", () => {
    chat_uuid = crypto.randomUUID();
})