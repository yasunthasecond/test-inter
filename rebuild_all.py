import re

# ============================================================
# REBUILD CONFIGURE.HTML
# ============================================================
with open('static/configure.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Cut at </main> - keep only the HTML structure
idx = content.find('</main>')
if idx == -1:
    print("ERROR: Could not find </main> in configure.html")
    exit(1)
html_part = content[:idx + len('</main>')]

script = '''

<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script>
(async function() {
    // Init Supabase
    const cfgRes = await fetch('/api/config');
    const cfg = await cfgRes.json();
    const sb = window.supabase.createClient(cfg.SUPABASE_URL, cfg.SUPABASE_ANON_KEY);

    async function getToken() {
        // First try Supabase managed session (handles refresh automatically)
        const { data: { session } } = await sb.auth.getSession();
        if (session && session.access_token) return session.access_token;
        // Fallback to manually stored token
        return localStorage.getItem("token");
    }

    const chatCanvas = document.getElementById("chat-canvas");
    const chatInput = document.getElementById("chat-input");
    const chatSend = document.getElementById("chat-send");

    // Init chat
    chatCanvas.innerHTML = '<div class="flex justify-center my-2"><span class="bg-surface-container-high px-3 py-1 rounded-full font-label-sm text-label-sm text-on-surface-variant border border-outline-variant/10">Session started</span></div>' +
        '<div class="flex gap-3 max-w-[85%]"><div class="w-8 h-8 rounded-full bg-primary-container/20 border border-primary/30 flex-shrink-0 flex items-center justify-center text-primary mt-1"><span class="material-symbols-outlined text-[18px]">smart_toy</span></div><div class="bg-surface-container-low border border-outline-variant/10 rounded-2xl rounded-tl-sm px-4 py-3 text-on-surface font-body-sm shadow-sm">Hello! Configure me on the left, then test me here!</div></div>';

    function addMsg(text, isUser) {
        const d = document.createElement("div");
        d.className = isUser ? "flex gap-3 max-w-[85%] ml-auto justify-end" : "flex gap-3 max-w-[85%]";
        if (isUser) {
            d.innerHTML = '<div class="bg-primary border border-primary-fixed rounded-2xl rounded-tr-sm px-4 py-3 text-on-primary font-body-sm shadow-sm">' + text + '</div>';
        } else {
            d.innerHTML = '<div class="w-8 h-8 rounded-full bg-primary-container/20 border border-primary/30 flex-shrink-0 flex items-center justify-center text-primary mt-1"><span class="material-symbols-outlined text-[18px]">smart_toy</span></div><div class="bg-surface-container-low border border-outline-variant/10 rounded-2xl rounded-tl-sm px-4 py-3 text-on-surface font-body-sm shadow-sm">' + text + '</div>';
        }
        chatCanvas.appendChild(d);
        chatCanvas.scrollTop = chatCanvas.scrollHeight;
    }

    // Live Preview Chat
    async function sendPreview() {
        const msg = chatInput.value.trim();
        if (!msg) return;
        chatInput.value = "";
        addMsg(msg, true);
        try {
            const r = await fetch("/api/chat/preview", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({
                    message: msg,
                    agent_name: document.getElementById("agent-name").value || "Assistant",
                    agent_role: "Assistant",
                    system_prompt: document.getElementById("system-prompt").value || "You are a helpful assistant.",
                    knowledge_base: "",
                    tone_of_voice: document.getElementById("tone-voice").value || "professional"
                })
            });
            const data = await r.json();
            addMsg(data.status === "success" ? data.reply : "Error: " + JSON.stringify(data), false);
        } catch(e) {
            addMsg("Network error: " + e.message, false);
        }
    }

    chatSend.addEventListener("click", sendPreview);
    chatInput.addEventListener("keypress", function(e) { if (e.key === "Enter") sendPreview(); });

    // Create Agent
    document.getElementById("submit-btn").addEventListener("click", async function() {
        const name = document.getElementById("agent-name").value;
        const prompt = document.getElementById("system-prompt").value;
        const tone = document.getElementById("tone-voice").value;

        if (!name || !prompt) {
            alert("Please fill in Agent Name and System Prompt.");
            return;
        }

        // Get fresh token
        let token = await getToken();
        if (!token) {
            // Try refreshing
            const { data: { session } } = await sb.auth.refreshSession();
            if (session) {
                token = session.access_token;
            } else {
                alert("Please log in first.");
                window.location.href = "/login";
                return;
            }
        }

        const body = {
            name: name,
            role: "Assistant",
            system_prompt: prompt + "\\nTone of Voice: " + tone,
            knowledge_base: "Default"
        };

        try {
            let resp = await fetch("/api/configure", {
                method: "POST",
                headers: {"Content-Type": "application/json", "Authorization": "Bearer " + token},
                body: JSON.stringify(body)
            });

            // If expired, refresh and retry
            if (resp.status === 401) {
                const { data: { session } } = await sb.auth.refreshSession();
                if (session) {
                    token = session.access_token;
                    resp = await fetch("/api/configure", {
                        method: "POST",
                        headers: {"Content-Type": "application/json", "Authorization": "Bearer " + token},
                        body: JSON.stringify(body)
                    });
                } else {
                    alert("Session expired. Please log in again.");
                    window.location.href = "/login";
                    return;
                }
            }

            if (!resp.ok) {
                const errText = await resp.text();
                alert("Server error: " + errText);
                return;
            }

            const data = await resp.json();
            if (data.status === "success") {
                alert("Agent created successfully!");
                window.location.href = "/dashboard";
            } else {
                alert("Failed: " + (data.detail || JSON.stringify(data)));
            }
        } catch(e) {
            alert("Network error: " + e.message);
        }
    });
})();
</script>
</body>
</html>
'''

with open('static/configure.html', 'w', encoding='utf-8') as f:
    f.write(html_part + script)
print("configure.html rebuilt!")


# ============================================================
# REBUILD SETTINGS.HTML  
# ============================================================
with open('static/settings.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove ALL existing script tags at the bottom
# Find </main> and rebuild from there
idx = content.find('</main>')
if idx == -1:
    print("ERROR: Could not find </main> in settings.html")
    exit(1)
html_part = content[:idx + len('</main>')]

settings_script = '''

<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script>
(async function() {
    // Init Supabase
    const cfgRes = await fetch('/api/config');
    const cfg = await cfgRes.json();
    const sb = window.supabase.createClient(cfg.SUPABASE_URL, cfg.SUPABASE_ANON_KEY);

    async function getToken() {
        const { data: { session } } = await sb.auth.getSession();
        if (session && session.access_token) return session.access_token;
        return localStorage.getItem("token");
    }

    let token = await getToken();
    if (!token) {
        const { data: { session } } = await sb.auth.refreshSession();
        if (session) {
            token = session.access_token;
        } else {
            window.location.href = "/login";
            return;
        }
    }

    try {
        const response = await fetch("/api/user/profile", {
            headers: { "Authorization": "Bearer " + token }
        });

        if (response.status === 401) {
            const { data: { session } } = await sb.auth.refreshSession();
            if (session) {
                token = session.access_token;
                const retry = await fetch("/api/user/profile", {
                    headers: { "Authorization": "Bearer " + token }
                });
                if (retry.ok) {
                    const data = await retry.json();
                    populateSettings(data);
                }
            } else {
                window.location.href = "/login";
            }
            return;
        }

        if (response.ok) {
            const data = await response.json();
            populateSettings(data);
        }
    } catch (e) {
        console.error("Failed to load profile", e);
    }

    function populateSettings(data) {
        const nameEl = document.getElementById("settings-name");
        const emailEl = document.getElementById("settings-email");
        const jobEl = document.getElementById("settings-job");
        const avatarEl = document.getElementById("settings-avatar");

        if (nameEl) nameEl.value = data.full_name || "";
        if (emailEl) emailEl.value = data.email || "";
        if (jobEl) jobEl.value = data.job_title || "";
        if (avatarEl) {
            const encodedName = encodeURIComponent(data.full_name || "User");
            avatarEl.src = "https://ui-avatars.com/api/?name=" + encodedName + "&background=353534&color=c2c6d6&size=256";
        }
    }
})();
</script>
</body>
</html>
'''

with open('static/settings.html', 'w', encoding='utf-8') as f:
    f.write(html_part + settings_script)
print("settings.html rebuilt!")
print("ALL DONE!")
