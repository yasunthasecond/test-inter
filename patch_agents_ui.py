import os

filepath = 'static/agents.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# The content has a <main> tag. We will extract everything up to <main...> and everything after </main>
import re
match = re.search(r'(<main[^>]*>)(.*?)(</main>)', content, re.DOTALL)
if match:
    prefix = content[:match.start(2)]
    suffix = content[match.end(2):]
    
    new_main_content = """
    <!-- Header Section -->
    <header class="px-6 md:px-margin-desktop py-8 border-b border-surface-container-highest bg-surface-container-lowest/80 backdrop-blur-md sticky top-0 z-30 flex flex-col gap-6">
        <div>
            <h2 class="font-headline-lg text-32px text-on-surface">Agent Directory</h2>
            <p class="font-body-lg text-16px text-on-surface-variant mt-2">Deploy new AI employees from templates or build your own.</p>
        </div>
    </header>

    <div class="p-6 md:p-margin-desktop flex-1 overflow-y-auto flex flex-col gap-12 max-w-6xl">
        
        <!-- Templates Section -->
        <div>
            <h3 class="font-headline-md text-20px text-on-surface font-semibold mb-6">Create New Agent</h3>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                
                <!-- Template 1 -->
                <div class="glass-card rounded-2xl p-6 border border-outline-variant/30 flex flex-col gap-4 hover:border-primary/50 transition-colors cursor-pointer" onclick="window.location.href='/configure?template=cs'">
                    <div class="w-12 h-12 bg-secondary-container text-on-secondary-container rounded-xl flex items-center justify-center mb-2">
                        <span class="material-symbols-outlined">support_agent</span>
                    </div>
                    <div>
                        <h4 class="font-headline-md text-18px text-on-surface font-semibold">Customer Support</h4>
                        <p class="font-body-md text-14px text-on-surface-variant mt-1">Handles FAQs, order tracking, and general inquiries with a polite tone.</p>
                    </div>
                </div>

                <!-- Template 2 -->
                <div class="glass-card rounded-2xl p-6 border border-outline-variant/30 flex flex-col gap-4 hover:border-primary/50 transition-colors cursor-pointer" onclick="window.location.href='/configure?template=sales'">
                    <div class="w-12 h-12 bg-tertiary-container text-on-tertiary-container rounded-xl flex items-center justify-center mb-2">
                        <span class="material-symbols-outlined">trending_up</span>
                    </div>
                    <div>
                        <h4 class="font-headline-md text-18px text-on-surface font-semibold">Sales Representative</h4>
                        <p class="font-body-md text-14px text-on-surface-variant mt-1">Engages leads, qualifies prospects, and books meetings automatically.</p>
                    </div>
                </div>

                <!-- Custom -->
                <div class="glass-card rounded-2xl p-6 border border-primary/40 bg-primary/5 flex flex-col gap-4 hover:bg-primary/10 transition-colors cursor-pointer" onclick="window.location.href='/configure'">
                    <div class="w-12 h-12 bg-primary text-on-primary rounded-xl flex items-center justify-center mb-2">
                        <span class="material-symbols-outlined">build</span>
                    </div>
                    <div>
                        <h4 class="font-headline-md text-18px text-primary font-semibold">Custom Bot</h4>
                        <p class="font-body-md text-14px text-on-surface-variant mt-1">Start from scratch and define exact instructions and knowledge.</p>
                    </div>
                </div>

            </div>
        </div>

        <!-- Your Agents Section -->
        <div>
            <h3 class="font-headline-md text-20px text-on-surface font-semibold mb-6">Your Deployed Agents</h3>
            <div id="deployed-agents-list" class="flex flex-col gap-4">
                <!-- Injected via JS -->
                <div class="text-on-surface-variant font-body-md text-14px animate-pulse">Loading agents...</div>
            </div>
        </div>
    </div>
    
    <script>
        async function loadDeployedAgents() {
            const token = localStorage.getItem('token');
            if (!token) {
                document.getElementById('deployed-agents-list').innerHTML = '<p class="text-sm text-on-surface-variant">Please log in to view your agents.</p>';
                return;
            }
            try {
                const response = await fetch('/api/agents', { headers: { 'Authorization': `Bearer ${token}` } });
                const data = await response.json();
                const container = document.getElementById('deployed-agents-list');
                
                if (!data.agents || data.agents.length === 0) {
                    container.innerHTML = '<p class="font-body-md text-14px text-on-surface-variant">No agents deployed yet.</p>';
                    return;
                }
                
                let html = '';
                data.agents.forEach(agent => {
                    html += `
                    <div class="glass-card rounded-xl p-5 border border-outline-variant/30 flex items-center justify-between">
                        <div class="flex items-center gap-4">
                            <div class="w-10 h-10 bg-primary/10 rounded-lg flex items-center justify-center">
                                <span class="material-symbols-outlined text-primary text-sm">robot_2</span>
                            </div>
                            <div>
                                <h4 class="font-headline-md text-16px text-on-surface font-semibold">${agent.name}</h4>
                                <p class="font-label-technical text-12px text-on-surface-variant">${agent.role}</p>
                            </div>
                        </div>
                        <button onclick="window.location.href='/configure?id=${agent.id}'" class="px-4 py-2 border border-outline-variant rounded-lg text-14px font-semibold hover:bg-surface-container-low transition-colors">Edit</button>
                    </div>`;
                });
                container.innerHTML = html;
            } catch (err) {
                console.error(err);
                document.getElementById('deployed-agents-list').innerHTML = '<p class="text-error">Error loading agents.</p>';
            }
        }
        document.addEventListener('DOMContentLoaded', loadDeployedAgents);
    </script>
"""
    
    new_content = prefix + new_main_content + suffix
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("agents.html successfully rewritten.")
