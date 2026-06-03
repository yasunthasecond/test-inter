import os

file_path = "static/index.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

replacements = {
    "Model Marketplace": "AI Employee Directory",
    "Discover, evaluate, and deploy foundational AI models instantly.": "Hire and configure pre-trained AI agents for your business.",
    "Llama 3 70B": "Sarah - Support Agent",
    "Meta": "Customer Service",
    "Highly capable open-weight model optimized for complex reasoning, coding, and general conversational tasks.": "24/7 AI Receptionist trained on your company's FAQs and return policies.",
    "Mistral Large": "Marcus - Sales Lead",
    "Mistral AI": "Sales & Outreach",
    "Top-tier multilingual model designed for complex multilingual reasoning tasks and code generation.": "Proactive outbound sales agent. Qualifies leads and books meetings automatically.",
    "Stable Diffusion XL": "Elena - Booking Agent",
    "Stability AI": "Scheduling",
    "Next-generation image generation model offering superior detail, prompt adherence, and aesthetic control.": "Manages your calendar, handles rescheduling, and answers basic operational questions.",
    "Deploy": "Configure Agent",
    "ALL MODELS": "ALL AGENTS",
    "TEXT (LLM)": "SUPPORT",
    "IMAGE GEN": "SALES",
    "VISION": "SCHEDULING"
}

for old, new in replacements.items():
    content = content.replace(old, new)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("UI Updated successfully!")
