function send_binary_data() {
    const prompt = document.getElementById("simple-chatbot-chat-input").value;
    const file_raw = file_data.files[0];

    const formData = new FormData();
    formData.append("text", prompt);
    formData.append("file", file_raw);
    formData.append("unique_id", uuid);

    fetch(
        fastapi_url,
        {
            method: "POST",
            body: formData
        }
    );

}

const button = document.getElementById("simple-chatbot-chat-submit-button");
const user_input = document.getElementById("simple-chatbot-chat-input");
const file_data = document.getElementById("simple-chatbot-fileInput");
const fastapi_url = "http://127.0.0.1:8080/test-upload";
let uuid = crypto.randomUUID();

button.addEventListener("click", send_binary_data);

user_input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        event.preventDefault();
        button.click();
        // chat_window.scrollTop = chat_window.scrollHeight;
    }
});

user_input.addEventListener("keyup", () => {
    if (user_input.value.length === 0) {
        button.disabled = true;
    } else {
        button.disabled = false;
    }
});