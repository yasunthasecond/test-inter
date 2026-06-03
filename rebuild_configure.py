with open('static/configure.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the end of </main> and cut everything after it
idx = content.find('</main>')
if idx == -1:
    print("ERROR: Could not find </main>")
    exit(1)

html_part = content[:idx + len('</main>')]

script_part = """

<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script>
let supabaseClient;
async function initSupabase() {
    const res = await fetch('/api/config');
    const config = await res.json();
    supabaseClient = window.supabase.createClient(config.SUPABASE_URL, config.SUPABASE_ANON_KEY);
}
async function getFreshToken() {
    if (!supabaseClient) await initSupabase();
    const { data: { session } } = await supabaseClient.auth.getSession();
    if (session) return session.access_token;
    return localStorage.getItem("token");
}
document.addEventListener("DOMContentLoaded", async () => {
    await initSupabase();
    const chatCanvas = document.getElementById("chat-canvas");
    const chatInput = document.getElementById("chat-input");
    const chatSend = document.getElementById("chat-send");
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
        </div>`;
    function addMessage(text, isUser) {
        const d = document.createElement("div");
        d.className = isUser ? "flex gap-3 max-w-[85%] ml-auto justify-end" : "flex gap-3 max-w-[85%]";
        if (isUser) {
            d.innerHTML = `<div class="bg-primary border border-primary-fixed rounded-2xl rounded-tr-sm px-4 py-3 text-on-primary font-body-sm shadow-sm">${text}</div>`;
        } else {
            d.innerHTML = `<div class="w-8 h-8 rounded-full bg-primary-container/20 border border-primary/30 flex-shrink-0 flex items-center justify-center text-primary mt-1"><span class="material-symbols-outlined text-[18px]">smart_toy</span></div><div class="bg-surface-container-low border border-outline-variant/10 rounded-2xl rounded-tl-sm px-4 py-3 text-on-surface font-body-sm shadow-sm relative">${text}</div>`;
        }
        chatCanvas.appendChild(d);
        chatCanvas.scrollTop = chatCanvas.scrollHeight;
    }
    async function sendPreviewMessage() {
        const message = chatInput.value.trim();
        if (!message) return;
        chatInput.value = "";
        addMessage(message, true);
        try {
            const r = await fetch("/api/chat/preview", {
                method: "POST", headers: {"Content-Type":"application/json"},
                body: JSON.stringify({ message, agent_name: document.getElementById("agent-name").value||"Assistant", agent_role:"Assistant", system_prompt: document.getElementById("system-prompt").value||"You are a helpful assistant.", knowledge_base:"", tone_of_voice: document.getElementById("tone-voice").value||"professional" })
            });
            const data = await r.json();
            addMessage(data.status==="success" ? data.reply : "Error.", false);
        } catch(e) { addMessage("Network error.", false); }
    }
    chatSend.addEventListener("click", sendPreviewMessage);
    chatInput.addEventListener("keypress", e => { if(e.key==="Enter") sendPreviewMessage(); });
    document.getElementById("submit-btn").addEventListener("click", async () => {
        const agentName = document.getElementById("agent-name").value;
        const systemPrompt = document.getElementById("system-prompt").value;
        const toneVoice = document.getElementById("tone-voice").value;
        if (!agentName || !systemPrompt) { alert("Please fill in Agent Name and System Prompt."); return; }
        let token = await getFreshToken();
        if (!token) { alert("You need to log in first."); window.location.href="/login"; return; }
        const payload = JSON.stringify({ name:agentName, role:"Assistant", system_prompt: systemPrompt+"\\nTone of Voice: "+toneVoice, knowledge_base:"Default" });
        try {
            let resp = await fetch("/api/configure", { method:"POST", headers:{"Content-Type":"application/json","Authorization":"Bearer "+token}, body:payload });
            if (resp.status===401) {
                const {data:{session}} = await supabaseClient.auth.refreshSession();
                if (session) {
                    token = session.access_token;
                    resp = await fetch("/api/configure", { method:"POST", headers:{"Content-Type":"application/json","Authorization":"Bearer "+token}, body:payload });
                } else { alert("Session expired. Please log in again."); window.location.href="/login"; return; }
            }
            const data = await resp.json();
            if (data.status==="success") { alert("Agent created successfully!"); window.location.href="/dashboard"; }
            else { alert("Failed: "+(data.detail||"Unknown error")); }
        } catch(e) { alert("Network error: "+e.message); }
    });
});
</script>
</body>
</html>
"""

with open('static/configure.html', 'w', encoding='utf-8') as f:
    f.write(html_part + script_part)

print("configure.html rebuilt cleanly!")
