import os

filepath = 'static/configure.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

integrations_ui = """
            <!-- Integrations / Capabilities Section -->
            <div class="flex flex-col gap-2 pt-6 mt-4 border-t border-surface-container-highest">
                <label class="font-label-technical text-14px text-on-surface-variant font-semibold">INTEGRATIONS & CAPABILITIES</label>
                <p class="font-body-md text-14px text-on-surface-variant mb-4">Connect real-world applications for your AI to control.</p>
                
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                    <!-- WhatsApp -->
                    <div class="integration-card rounded-xl border border-outline-variant/50 p-4 flex flex-col gap-3 cursor-pointer hover:bg-surface-container-low transition-colors" onclick="this.classList.toggle('ring-2'); this.classList.toggle('ring-primary'); this.classList.toggle('border-transparent');">
                        <div class="w-10 h-10 rounded bg-[#25D366]/10 flex items-center justify-center">
                            <span class="material-symbols-outlined text-[#25D366]">chat</span>
                        </div>
                        <div>
                            <p class="font-headline-md text-14px font-bold text-on-surface">WhatsApp</p>
                            <p class="text-12px text-on-surface-variant">Send/receive messages</p>
                        </div>
                    </div>
                    
                    <!-- Slack -->
                    <div class="integration-card rounded-xl border border-outline-variant/50 p-4 flex flex-col gap-3 cursor-pointer hover:bg-surface-container-low transition-colors" onclick="this.classList.toggle('ring-2'); this.classList.toggle('ring-primary'); this.classList.toggle('border-transparent');">
                        <div class="w-10 h-10 rounded bg-[#E01E5A]/10 flex items-center justify-center">
                            <span class="material-symbols-outlined text-[#E01E5A]">forum</span>
                        </div>
                        <div>
                            <p class="font-headline-md text-14px font-bold text-on-surface">Slack</p>
                            <p class="text-12px text-on-surface-variant">Team notifications</p>
                        </div>
                    </div>

                    <!-- Gmail -->
                    <div class="integration-card rounded-xl border border-outline-variant/50 p-4 flex flex-col gap-3 cursor-pointer hover:bg-surface-container-low transition-colors ring-2 ring-primary border-transparent" onclick="this.classList.toggle('ring-2'); this.classList.toggle('ring-primary'); this.classList.toggle('border-transparent');">
                        <div class="w-10 h-10 rounded bg-[#EA4335]/10 flex items-center justify-center">
                            <span class="material-symbols-outlined text-[#EA4335]">mail</span>
                        </div>
                        <div>
                            <p class="font-headline-md text-14px font-bold text-on-surface">Gmail</p>
                            <p class="text-12px text-on-surface-variant">Draft & reply to emails</p>
                        </div>
                    </div>

                    <!-- Shopify -->
                    <div class="integration-card rounded-xl border border-outline-variant/50 p-4 flex flex-col gap-3 cursor-pointer hover:bg-surface-container-low transition-colors" onclick="this.classList.toggle('ring-2'); this.classList.toggle('ring-primary'); this.classList.toggle('border-transparent');">
                        <div class="w-10 h-10 rounded bg-[#95BF47]/10 flex items-center justify-center">
                            <span class="material-symbols-outlined text-[#95BF47]">shopping_cart</span>
                        </div>
                        <div>
                            <p class="font-headline-md text-14px font-bold text-on-surface">Shopify</p>
                            <p class="text-12px text-on-surface-variant">Check order status</p>
                        </div>
                    </div>
                </div>
            </div>
"""

# Insert right before the bottom button container: `<div class="pt-6 border-t border-surface-container-highest flex justify-end gap-4">`
target = '<div class="pt-6 border-t border-surface-container-highest flex justify-end gap-4">'
content = content.replace(target, integrations_ui + '\n            ' + target)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("configure.html patched with integrations.")
