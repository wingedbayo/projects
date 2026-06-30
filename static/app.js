// import { marked } from "https://cdn.jsdelivr.net/npm/marked/lib/marked.esm.js";
// // import DOMPurify from "dompurify";

// async function sse_tryout() {
//     const user_query = document.getElementById("chat-input").value;
//     const chat_window = document.getElementById("chat-bubbles");
//     const user_chat = document.createElement("p");
//     user_chat.classList.add("user-chat");
//     user_chat.textContent = user_query;
//     chat_window.append(user_chat);
//     document.getElementById("chat-input").value = "";
//     const chat_response = document.createElement("p");
//     chat_response.classList.add("chat-response");

//     // Server comms
//     let full_response = "";
//     const fastapi_url = "http://127.0.0.1:8080/chat/stream/";
//     const response = await fetch(
//         fastapi_url,
//         {
//             method: "POST",
//             headers: {
//                 "Content-Type": "application/json",
//             },
//             body: JSON.stringify({ prompt: user_query })
//         }
//     )
//     const reader = response.body.getReader();
//     while (true) {
//         const { done, value } = await reader.read();

//         if (done) {
//             return;
//         }

//         // Display chat comms
//         const decoded_value = new TextDecoder().decode(value);
//         // console.log(decoded_value);
//         full_response += decoded_value;
//         chat_response.innerHTML = marked.parse(full_response);
//         let dom_sanitizing = DOMPurify.sanitize(chat_response);
//         chat_window.append(chat_response);
//         chat_window.scrollTop = chat_window.scrollHeight;
//     }

// }

// const button = document.getElementById("chat-submit-button");
// const user_input = document.getElementById("chat-input");
// const chat_window = document.getElementById("chat-bubbles");

// button.addEventListener("click", sse_tryout);

// user_input.addEventListener("keydown", (event) => {
//     if (event.key === "Enter") {
//         event.preventDefault();
//         button.click();
//         chat_window.scrollTop = chat_window.scrollHeight;
//     }
// });

// user_input.addEventListener("keyup", () => {
//     if (user_input.value.length === 0) {
//         button.disabled = true;
//     } else {
//         button.disabled = false;
//     }
// });