import { marked } from "https://cdn.jsdelivr.net/npm/marked/lib/marked.esm.js";

async function send_binary_data() {
    const prompt = document.getElementById("chat-user-input").value;
    const file_raw = file_data.files[0];
    const filename = file_raw.name;

    const formData = new FormData();
    formData.append("text", prompt);
    formData.append("file", file_raw);
    formData.append("unique_id", uuid);

    
    let full_text = "";
    const response = await fetch(
        fastapi_url_first_upload,
        {
            method: "POST",
            body: formData
        }
    );

    const reader = response.body.getReader();
    while (true) {
        const { done, value } = await reader.read();
        
        if (done) {
            return;
        }
        
        
        const backend_response = new TextDecoder().decode(value);

        if (backend_response === "File uploaded!") {
            const video_window = document.getElementById("video-window");
            video_window.innerHTML = `<video controls width='250'><source src='/static/videoAnalytics/videos/${filename}' type='video/mp4' /></video>`;
        } 
        else {
            console.log(backend_response);
            // const chat_window = document.getElementById("chat-window");
            // const chat_response = document.createElement("p");
            // full_text += backend_response;
            // chat_response.innerHTML = marked.parse(full_text);
            // let dom_sanitizing = DOMPurify.sanitize(chat_response);
            // chat_window.append(chat_response);
            // chat_window.scrollTop = chat_window.scrollHeight;
        }
    }

}

const user_input = document.getElementById("chat-user-input");
const file_button = document.getElementById("file-button");
const file_data = document.getElementById("fileInput");
const submit_button = document.getElementById("chat-submit");

const fastapi_url_first_upload = "http://127.0.0.1:9000/video/chat/first-upload";
let uuid = crypto.randomUUID();

submit_button.addEventListener("click", send_binary_data);
file_button.addEventListener("click", () => {
    file_data.click();
})

user_input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        event.preventDefault();
        submit_button.click();
        // chat_window.scrollTop = chat_window.scrollHeight;
    }
});

user_input.addEventListener("keyup", () => {
    if (user_input.value.length === 0) {
        submit_button.disabled = true;
    } else {
        submit_button.disabled = false;
    }
});
