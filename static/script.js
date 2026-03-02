// Send Message
function sendMessage() {
    const input = document.getElementById("message");
    const message = input.value.trim();

    if (!message) return;

    addMessage("user", message);
    input.value = "";

    showTypingIndicator();

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        removeTypingIndicator();
        addMessage("bot", formatResponse(data.reply));
    })
    .catch(error => {
        removeTypingIndicator();
        console.error("Error:", error);
    });
}


// Add Message to Chat
function addMessage(sender, text) {
    const chatBox = document.getElementById("chatbox");

    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message", sender);

    messageDiv.innerHTML = `<div class="bubble">${text}</div>`;

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}


// 🔥 Format AI Response (Headings + Bullets + Line Breaks)
function formatResponse(text) {
    if (!text) return "";

    // Convert line breaks
    text = text.replace(/\n/g, "<br>");

    // Convert bullet points (- or •)
    text = text.replace(/- /g, "• ");

    // Make headings bold (simple detection)
    text = text.replace(/(##\s?)(.*?)(<br>|$)/g, "<strong>$2</strong><br>");

    return text;
}


// Typing Indicator
function showTypingIndicator() {
    const chatBox = document.getElementById("chatbox");

    const typingDiv = document.createElement("div");
    typingDiv.classList.add("message", "bot");
    typingDiv.setAttribute("id", "typing-indicator");

    typingDiv.innerHTML = `
        <div class="bubble typing">
            <span class="dot"></span>
            <span class="dot"></span>
            <span class="dot"></span>
        </div>
    `;

    chatBox.appendChild(typingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function removeTypingIndicator() {
    const typingDiv = document.getElementById("typing-indicator");
    if (typingDiv) {
        typingDiv.remove();
    }
}


// Load Chat History
function loadHistory() {
    fetch("/history")
    .then(res => res.json())
    .then(data => {
        const chatBox = document.getElementById("chatbox");
        chatBox.innerHTML = "";

        data.forEach(chat => {
            addMessage("user", chat.user);
            addMessage("bot", formatResponse(chat.bot));
        });
    })
    .catch(error => console.error("History error:", error));
}


// Start New Chat
function startNewChat() {
    fetch("/new_chat")
    .then(() => {
        document.getElementById("chatbox").innerHTML = "";
    })
    .catch(error => console.error("New chat error:", error));
}