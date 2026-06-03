import re

file_path = "static/index.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

new_grid_html = """<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-gutter">
<!-- Agent Card 1 -->
<div class="glass-card rounded-2xl p-6 flex flex-col gap-5 border border-outline-variant/30 group">
    <div class="flex justify-between items-start">
        <div class="flex gap-4 items-center">
            <div class="w-12 h-12 bg-primary-container/10 border border-primary/20 rounded-xl flex items-center justify-center">
                <span class="material-symbols-outlined text-primary" data-icon="support_agent">support_agent</span>
            </div>
            <div>
                <h3 class="font-headline-md text-headline-md text-on-surface group-hover:text-primary transition-colors">Customer Service Bot</h3>
                <p class="font-label-technical text-label-technical text-on-surface-variant mt-1">Support & Triage</p>
            </div>
        </div>
        <span class="font-label-technical text-label-technical px-3 py-1.5 bg-tertiary-container/10 text-tertiary border border-tertiary/20 rounded-lg">WEB CHAT</span>
    </div>
    <p class="font-body-md text-body-md text-on-surface-variant line-clamp-2">24/7 AI Receptionist trained on your company's FAQs and policies. Resolves 80% of tickets instantly.</p>
    <div class="grid grid-cols-2 gap-4 pt-4 border-t border-surface-container-highest">
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">PRICE</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">$49<span class="text-on-surface-variant font-normal">/mo</span></p>
        </div>
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CHANNELS</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">Web, Email</p>
        </div>
        <div class="col-span-2 mt-1">
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CAPABILITIES</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">Knowledge Base, Zendesk Sync</p>
        </div>
    </div>
    <button class="mt-auto w-full glass-btn text-primary font-body-md text-body-md font-semibold py-3 rounded-xl uppercase tracking-wider text-sm">
        Configure Agent
    </button>
</div>

<!-- Agent Card 2 -->
<div class="glass-card rounded-2xl p-6 flex flex-col gap-5 border border-outline-variant/30 group">
    <div class="flex justify-between items-start">
        <div class="flex gap-4 items-center">
            <div class="w-12 h-12 bg-primary-container/10 border border-primary/20 rounded-xl flex items-center justify-center">
                <span class="material-symbols-outlined text-primary" data-icon="sms">sms</span>
            </div>
            <div>
                <h3 class="font-headline-md text-headline-md text-on-surface group-hover:text-primary transition-colors">SMS Outreach Bot</h3>
                <p class="font-label-technical text-label-technical text-on-surface-variant mt-1">Sales & Reminders</p>
            </div>
        </div>
        <span class="font-label-technical text-label-technical px-3 py-1.5 bg-tertiary-container/10 text-tertiary border border-tertiary/20 rounded-lg">SMS</span>
    </div>
    <p class="font-body-md text-body-md text-on-surface-variant line-clamp-2">Proactive text messaging agent. Sends appointment reminders, follow-ups, and qualifies leads via SMS.</p>
    <div class="grid grid-cols-2 gap-4 pt-4 border-t border-surface-container-highest">
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">PRICE</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">$79<span class="text-on-surface-variant font-normal">/mo</span></p>
        </div>
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CHANNELS</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">SMS, WhatsApp</p>
        </div>
        <div class="col-span-2 mt-1">
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CAPABILITIES</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">Twilio Sync, Lead Scoring</p>
        </div>
    </div>
    <button class="mt-auto w-full glass-btn text-primary font-body-md text-body-md font-semibold py-3 rounded-xl uppercase tracking-wider text-sm">
        Configure Agent
    </button>
</div>

<!-- Agent Card 3 -->
<div class="glass-card rounded-2xl p-6 flex flex-col gap-5 border border-outline-variant/30 group">
    <div class="flex justify-between items-start">
        <div class="flex gap-4 items-center">
            <div class="w-12 h-12 bg-primary-container/10 border border-primary/20 rounded-xl flex items-center justify-center">
                <span class="material-symbols-outlined text-primary" data-icon="event_available">event_available</span>
            </div>
            <div>
                <h3 class="font-headline-md text-headline-md text-on-surface group-hover:text-primary transition-colors">Reservation Bot</h3>
                <p class="font-label-technical text-label-technical text-on-surface-variant mt-1">Scheduling</p>
            </div>
        </div>
        <span class="font-label-technical text-label-technical px-3 py-1.5 bg-secondary-container/30 text-secondary border border-secondary/20 rounded-lg">WEB CHAT</span>
    </div>
    <p class="font-body-md text-body-md text-on-surface-variant line-clamp-2">Manages your calendar intelligently. Allows customers to book, cancel, and reschedule directly through chat.</p>
    <div class="grid grid-cols-2 gap-4 pt-4 border-t border-surface-container-highest">
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">PRICE</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">$59<span class="text-on-surface-variant font-normal">/mo</span></p>
        </div>
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CHANNELS</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">Web, IG, FB</p>
        </div>
        <div class="col-span-2 mt-1">
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CAPABILITIES</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">Calendly, Google Calendar</p>
        </div>
    </div>
    <button class="mt-auto w-full glass-btn text-primary font-body-md text-body-md font-semibold py-3 rounded-xl uppercase tracking-wider text-sm">
        Configure Agent
    </button>
</div>

<!-- Agent Card 4 -->
<div class="glass-card rounded-2xl p-6 flex flex-col gap-5 border border-outline-variant/30 group">
    <div class="flex justify-between items-start">
        <div class="flex gap-4 items-center">
            <div class="w-12 h-12 bg-primary-container/10 border border-primary/20 rounded-xl flex items-center justify-center">
                <span class="material-symbols-outlined text-primary" data-icon="phone_in_talk">phone_in_talk</span>
            </div>
            <div>
                <h3 class="font-headline-md text-headline-md text-on-surface group-hover:text-primary transition-colors">AI Voice Call Bot</h3>
                <p class="font-label-technical text-label-technical text-on-surface-variant mt-1">Inbound/Outbound</p>
            </div>
        </div>
        <span class="font-label-technical text-label-technical px-3 py-1.5 bg-primary-fixed-dim/30 text-on-primary-fixed-variant border border-primary-fixed/50 rounded-lg">VOICE</span>
    </div>
    <p class="font-body-md text-body-md text-on-surface-variant line-clamp-2">Ultra-realistic voice AI. Answers phone calls instantly, routes callers, and conducts outbound lead qualification.</p>
    <div class="grid grid-cols-2 gap-4 pt-4 border-t border-surface-container-highest">
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">PRICE</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">$199<span class="text-on-surface-variant font-normal">/mo</span></p>
        </div>
        <div>
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CHANNELS</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">Phone (PSTN)</p>
        </div>
        <div class="col-span-2 mt-1">
            <p class="font-label-technical text-label-technical text-on-surface-variant opacity-80 mb-1">CAPABILITIES</p>
            <p class="font-label-technical text-[14px] text-on-surface font-semibold">Live Transfer, Voicemail Drop</p>
        </div>
    </div>
    <button class="mt-auto w-full glass-btn text-primary font-body-md text-body-md font-semibold py-3 rounded-xl uppercase tracking-wider text-sm">
        Configure Agent
    </button>
</div>
</div>"""

# Replace the specific grid container
pattern = r'<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-gutter">.*?(?=</div>\s*</div>\s*</main>)'
new_content = re.sub(pattern, new_grid_html, content, flags=re.DOTALL)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(new_content)
