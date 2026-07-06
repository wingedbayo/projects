async function send_binary_data() {
    const prompt = document.getElementById("chat-user-input").value;
    const file_raw = file_data.files[0];

    const formData = new FormData();
    formData.append("text", prompt);
    formData.append("file", file_raw);
    formData.append("unique_id", uuid);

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

        const decoder = new TextDecoder();
        console.log(decoder.decode(value))
    }

}

const user_input = document.getElementById("chat-user-input");
const file_button = document.getElementById("file-button");
const file_data = document.getElementById("fileInput");
const submit_button = document.getElementById("chat-submit");

const fastapi_url_first_upload = "http://127.0.0.1:8080/video/chat/first-upload";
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