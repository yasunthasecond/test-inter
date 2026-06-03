import re

def build_configure():
    with open("static/dashboard.html", "r", encoding="utf-8") as f:
        content = f.read()
        
    # Replace the header title
    content = content.replace("Welcome back, Acme Corp", "Configure Your AI Agent")
    content = content.replace("Here is a quick overview of your AI employees.", "Set up your agent's knowledge base, persona, and instructions.")
    
    # The form UI
    form_html = """<div class="p-6 md:p-margin-desktop flex-1 overflow-y-auto flex flex-col gap-8 max-w-4xl">
        <div class="glass-card rounded-2xl p-8 border border-outline-variant/30 flex flex-col gap-6">
            <h3 class="font-headline-md text-2xl text-on-surface font-semibold">Agent Persona</h3>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div class="flex flex-col gap-2">
                    <label class="font-label-technical text-sm text-on-surface-variant font-semibold">AGENT NAME</label>
                    <div class="input-glow rounded-xl border border-outline-variant/50 bg-surface-container-lowest overflow-hidden transition-all">
                        <input type="text" id="agent-name" class="w-full bg-transparent border-none px-4 py-3 text-on-surface focus:ring-0" placeholder="e.g. Sarah">
                    </div>
                </div>
                <div class="flex flex-col gap-2">
                    <label class="font-label-technical text-sm text-on-surface-variant font-semibold">PRIMARY ROLE</label>
                    <div class="input-glow rounded-xl border border-outline-variant/50 bg-surface-container-lowest overflow-hidden transition-all">
                        <input type="text" id="agent-role" class="w-full bg-transparent border-none px-4 py-3 text-on-surface focus:ring-0" placeholder="e.g. Customer Support">
                    </div>
                </div>
            </div>

            <div class="flex flex-col gap-2 pt-4">
                <label class="font-label-technical text-sm text-on-surface-variant font-semibold">SYSTEM INSTRUCTIONS (PROMPT)</label>
                <p class="font-body-md text-sm text-on-surface-variant mb-1">Tell the agent how it should behave and talk.</p>
                <div class="input-glow rounded-xl border border-outline-variant/50 bg-surface-container-lowest overflow-hidden transition-all">
                    <textarea id="agent-prompt" rows="3" class="w-full bg-transparent border-none px-4 py-3 text-on-surface focus:ring-0" placeholder="You are Sarah, a helpful customer support agent for Acme Corp. Be polite, concise, and professional."></textarea>
                </div>
            </div>

            <div class="flex flex-col gap-2 pt-4">
                <label class="font-label-technical text-sm text-on-surface-variant font-semibold">KNOWLEDGE BASE</label>
                <p class="font-body-md text-sm text-on-surface-variant mb-1">Paste your business FAQs, pricing, or policies here. The agent will use this to answer customer questions.</p>
                <div class="input-glow rounded-xl border border-outline-variant/50 bg-surface-container-lowest overflow-hidden transition-all">
                    <textarea id="agent-kb" rows="6" class="w-full bg-transparent border-none px-4 py-3 text-on-surface focus:ring-0" placeholder="Q: What are your hours? A: 9 AM to 5 PM EST.&#10;Q: What is the price of a consultation? A: $100/hr."></textarea>
                </div>
            </div>

            <div class="pt-6 border-t border-surface-container-highest flex justify-end gap-4">
                <button class="px-6 py-3 rounded-xl border border-outline-variant text-on-surface font-semibold hover:bg-surface-container-low transition-colors">Cancel</button>
                <button onclick="saveAgent()" class="px-8 py-3 rounded-xl bg-primary text-on-primary font-semibold hover:bg-primary/90 transition-colors shadow-md">Save & Deploy Agent</button>
            </div>
        </div>
        
        <!-- Test Widget Section -->
        <div class="mt-8 flex flex-col gap-4">
            <h3 class="font-headline-md text-xl text-on-surface font-semibold">Embed this Agent</h3>
            <div class="glass-card rounded-2xl p-6 border border-outline-variant/30">
                <p class="font-body-md text-on-surface-variant mb-4">Copy and paste this script tag into the <code>&lt;body&gt;</code> of your website to add the chat widget.</p>
                <div class="bg-surface-container-highest p-4 rounded-xl relative group">
                    <code class="font-label-technical text-sm text-on-surface block overflow-x-auto" id="embed-code">
                        &lt;script src="http://localhost:8000/static/widget.js" data-agent-id="1"&gt;&lt;/script&gt;
                    </code>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        function saveAgent() {
            // Mock saving the agent
            alert("Agent configuration saved successfully! You can now use the embed code.");
        }
    </script>
    """
    
    # Replace the dashboard content
    pattern = re.compile(r'<div class="p-6 md:p-margin-desktop flex-1 overflow-y-auto flex flex-col gap-8">.*?(?=</main>)', re.DOTALL)
    new_content = pattern.sub(form_html, content)
    
    with open("static/configure.html", "w", encoding="utf-8") as f:
        f.write(new_content)

build_configure()
print("Configure page built!")
