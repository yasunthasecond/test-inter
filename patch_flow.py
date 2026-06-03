import os

# 1. Update main.py to serve /templates
with open('main.py', 'r', encoding='utf-8') as f:
    main_content = f.read()

if '@app.get("/templates")' not in main_content:
    route_addition = """
@app.get("/templates")
def serve_templates():
    return FileResponse("static/templates.html")
"""
    main_content = main_content.replace('@app.get("/agents")', route_addition + '\n@app.get("/agents")')
    with open('main.py', 'w', encoding='utf-8') as f:
        f.write(main_content)

# 2. Modify sidebar buttons in all HTML files
import glob
html_files = glob.glob('static/*.html')
for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Change New Agent button link:
    # Current button looks like: <a href="/configure" class="w-full flex items-center justify-center gap-2 bg-primary/10 text-primary ...
    content = content.replace('<a href="/configure" class="w-full flex items-center', '<a href="/templates" class="w-full flex items-center')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

# 3. Create templates.html from agents.html base
with open('static/agents.html', 'r', encoding='utf-8') as f:
    agents_content = f.read()

import re

# For templates.html, remove the "Your Agents Section"
templates_content = re.sub(
    r'<!-- Your Agents Section -->.*?</div>\s*</div>', 
    '', 
    agents_content, 
    flags=re.DOTALL
)
# Change header title for templates
templates_content = templates_content.replace('Agent Directory', 'Select a Template')
templates_content = templates_content.replace('Deploy new AI employees from templates or build your own.', 'Choose a starting point for your new AI employee.')
templates_content = templates_content.replace('loadDeployedAgents', 'doNothing') # disable JS loading

with open('static/templates.html', 'w', encoding='utf-8') as f:
    f.write(templates_content)

# 4. Modify agents.html to ONLY have existing agents, and a nice empty state
# Remove Templates section
new_agents_content = re.sub(
    r'<!-- Templates Section -->.*?</div>\s*</div>',
    '',
    agents_content,
    flags=re.DOTALL
)

empty_state_html = """
                    container.innerHTML = `
                        <div class="flex flex-col items-center justify-center py-12 text-center">
                            <img src="https://cdni.iconscout.com/illustration/premium/thumb/empty-state-2130362-1800926.png" alt="No agents" class="w-48 h-48 object-contain opacity-80 mb-6">
                            <h3 class="font-headline-md text-20px text-on-surface font-semibold">No agents yet</h3>
                            <p class="font-body-md text-14px text-on-surface-variant mt-2 max-w-md mx-auto">It looks like you haven't hired any AI Employees yet. Click New Agent to get started!</p>
                            <a href="/templates" class="mt-6 px-6 py-3 bg-primary text-on-primary rounded-xl font-semibold hover:bg-primary/90 transition-colors">Create AI Agent</a>
                        </div>`;
"""

new_agents_content = new_agents_content.replace(
    """container.innerHTML = '<p class="font-body-md text-14px text-on-surface-variant">No agents deployed yet.</p>';""",
    empty_state_html
)

with open('static/agents.html', 'w', encoding='utf-8') as f:
    f.write(new_agents_content)

print("Flow successfully patched.")
