import re

with open('static/configure.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Add IDs to chat elements
content = content.replace(
    '<div class="flex-1 overflow-y-auto p-4 flex flex-col gap-4">',
    '<div id="chat-canvas" class="flex-1 overflow-y-auto p-4 flex flex-col gap-4">'
)

content = content.replace(
    '<input class="w-full bg-surface-container-high border border-outline-variant/20 rounded-full py-3 pl-4 pr-12 text-on-surface font-body-sm placeholder-on-surface-variant/50 focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-all" placeholder="Test your agent\'s responses..." type="text"/>',
    '<input id="chat-input" class="w-full bg-surface-container-high border border-outline-variant/20 rounded-full py-3 pl-4 pr-12 text-on-surface font-body-sm placeholder-on-surface-variant/50 focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-all" placeholder="Test your agent\'s responses..." type="text"/>'
)

content = content.replace(
    '<button class="absolute right-2 top-1/2 -translate-y-1/2 w-8 h-8 flex items-center justify-center text-primary hover:bg-primary/10 rounded-full transition-colors">',
    '<button id="chat-send" class="absolute right-2 top-1/2 -translate-y-1/2 w-8 h-8 flex items-center justify-center text-primary hover:bg-primary/10 rounded-full transition-colors">'
)

# Clear the dummy messages to start fresh
content = re.sub(
    r'<!-- System Status Message -->.*?<!-- Typing Indicator \(Simulated\) -->.*?</div>\s*</div>',
    '',
    content,
    flags=re.DOTALL
)


# Add the JavaScript
script = """
<script>
document.addEventListener("DOMContentLoaded", () => {
    const chatCanvas = document.getElementById("chat-canvas");
    const chatInput = document.getElementById("chat-input");
    const chatSend = document.getElementById("chat-send");
    
    // Clear chat canvas on load
    chatCanvas.innerHTML = `
        <div class="flex justify-center my-2">
            <span class="bg-surface-container-high px-3 py-1 rounded-full font-label-sm text-label-sm text-on-surface-variant border border-outline-variant/10">Session started</span>
        </div>
        <div class="flex gap-3 max-w-[85%]">
            <div class="w-8 h-8 rounded-full bg-primary-container/20 border border-primary/30 flex-shrink-0 flex items-center justify-center text-primary mt-1">
                <span class="material-symbols-outlined text-[18px]">smart_toy</span>
            </div>
            <div class="bg-surface-container-low border border-outline-variant/10 rounded-2xl rounded-tl-sm px-4 py-3 text-on-surface font-body-sm shadow-sm relative">
                Hello! I'm ready to help. How can I assist you today based on my current configuration?
            </div>
        </div>
    `;

    function addMessage(text, isUser) {
        const msgDiv = document.createElement("div");
        msgDiv.className = isUser 
            ? "flex gap-3 max-w-[85%] ml-auto justify-end"
            : "flex gap-3 max-w-[85%]";
            
        if (isUser) {
            msgDiv.innerHTML = `
                <div class="bg-primary border border-primary-fixed rounded-2xl rounded-tr-sm px-4 py-3 text-on-primary font-body-sm shadow-sm">
                    ${text}
                </div>
            `;
        } else {
            msgDiv.innerHTML = `
                <div class="w-8 h-8 rounded-full bg-primary-container/20 border border-primary/30 flex-shrink-0 flex items-center justify-center text-primary mt-1">
                    <span class="material-symbols-outlined text-[18px]">smart_toy</span>
                </div>
                <div class="bg-surface-container-low border border-outline-variant/10 rounded-2xl rounded-tl-sm px-4 py-3 text-on-surface font-body-sm shadow-sm relative">
                    ${text}
                </div>
            `;
        }
        chatCanvas.appendChild(msgDiv);
        chatCanvas.scrollTop = chatCanvas.scrollHeight;
    }

    async function sendPreviewMessage() {
        const message = chatInput.value.trim();
        if (!message) return;
        
        chatInput.value = "";
        addMessage(message, true);
        
        const agentName = document.getElementById("agent-name").value || "Assistant";
        const systemPrompt = document.getElementById("system-prompt").value || "You are a helpful assistant.";
        const toneVoice = document.getElementById("tone-voice").value || "professional";
        
        try {
            const response = await fetch("/api/chat/preview", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    message: message,
                    agent_name: agentName,
                    agent_role: "Assistant",
                    system_prompt: systemPrompt,
                    knowledge_base: "",
                    tone_of_voice: toneVoice
                })
            });
            const data = await response.json();
            if (data.status === "success") {
                addMessage(data.reply, false);
            } else {
                addMessage("Sorry, I encountered an error.", false);
            }
        } catch (e) {
            addMessage("Network error.", false);
        }
    }

    chatSend.addEventListener("click", sendPreviewMessage);
    chatInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter") sendPreviewMessage();
    });

    // Handle Create Agent Submission
    document.getElementById("submit-btn").addEventListener("click", async () => {
        const agentName = document.getElementById("agent-name").value;
        const systemPrompt = document.getElementById("system-prompt").value;
        const toneVoice = document.getElementById("tone-voice").value;
        
        if (!agentName || !systemPrompt) {
            alert("Please fill in the Agent Name and System Prompt.");
            return;
        }
        
        const token = localStorage.getItem("aether_token");
        
        try {
            const response = await fetch("/api/configure", {
                method: "POST",
                headers: { 
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${token}`
                },
                body: JSON.stringify({
                    name: agentName,
                    role: "Assistant",
                    system_prompt: systemPrompt + "\\n\\nTone of Voice: " + toneVoice,
                    knowledge_base: "Default"
                })
            });
            const data = await response.json();
            if (data.status === "success") {
                alert("Agent created successfully!");
                window.location.href = "/dashboard";
            } else {
                alert("Failed to create agent: " + (data.detail || "Unknown error"));
            }
        } catch (e) {
            alert("Network error.");
        }
    });
});
</script>
</body>
"""
content = content.replace('</body>', script)

with open('static/configure.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("configure.html patched!")
