import re
import os

doc_html = open(r'C:\Users\whuzf\Downloads\stitch_custom_ai_agent_studio (2)\stitch_custom_ai_agent_studio\aetherai_documentation\code.html', encoding='utf-8').read()

# Extract top nav
top_nav = re.search(r'(<!-- TopNavBar -->.*?)</nav>', doc_html, re.DOTALL).group(1) + '</nav>'

# Extract side nav
side_nav = re.search(r'(<aside[^>]*>.*?</aside>)', doc_html, re.DOTALL).group(1)

# Rename Agent Builder to Agents
side_nav = side_nav.replace('Agent Builder', 'Agents')

# We need to map the links for the new sidebar
# Agents -> /configure
# Templates -> /templates
# Integrations -> /integrations
# Execution Logs -> #
# Account -> /settings
side_nav = side_nav.replace('Agents\n                </a>', 'Agents\n                </a>').replace('href="#"', 'href="/configure"', 1)
# Actually, let's just do regex replacements on the Side Nav to fix hrefs based on text
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>smart_toy</span>\s*Agents\s*</a>)', r'href="/configure"\1', side_nav)
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>dashboard_customize</span>\s*Templates\s*</a>)', r'href="/templates"\1', side_nav)
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>hub</span>\s*Integrations\s*</a>)', r'href="/integrations"\1', side_nav)
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>manage_accounts</span>\s*Account\s*</a>)', r'href="/settings"\1', side_nav)

# Active classes mapping:
# In doc side_nav, "Agents" is active by default (bg-secondary-container text-on-secondary-container)
# Other links are text-on-surface-variant hover:bg-surface-variant hover:text-on-surface
active_class = "flex items-center gap-3 bg-secondary-container dark:bg-secondary-container text-on-secondary-container dark:text-on-secondary-container rounded-lg px-4 py-3 font-label-md text-label-md transition-all duration-200"
inactive_class = "flex items-center gap-3 text-on-surface-variant dark:text-on-surface-variant px-4 py-3 font-label-md text-label-md hover:bg-surface-variant dark:hover:bg-surface-variant hover:text-on-surface transition-all duration-200"

def set_active(nav_html, active_text):
    # reset all to inactive
    nav_html = nav_html.replace(active_class, inactive_class)
    # set the requested one to active
    # Find the a tag containing the active_text
    pattern = r'(<a[^>]*class=")' + re.escape(inactive_class) + r'("[^>]*>\s*<span[^>]*>[^<]*</span>\s*' + re.escape(active_text) + r'\s*</a>)'
    nav_html = re.sub(pattern, r'\g<1>' + active_class + r'\g<2>', nav_html)
    return nav_html

files = {
    'static/dashboard.html': 'Agents', # Dashboard maps to nothing in this nav, maybe just default to Agents
    'static/configure.html': 'Agents',
    'static/templates.html': 'Templates',
    'static/integrations.html': 'Integrations',
    'static/settings.html': 'Account'
}

for filepath, active_name in files.items():
    if not os.path.exists(filepath):
        continue
    content = open(filepath, 'r', encoding='utf-8').read()
    
    # Extract <main> content
    main_match = re.search(r'(<main[^>]*>.*?</main>)', content, re.DOTALL)
    if not main_match:
        continue
    main_content = main_match.group(1)
    
    # Remove ml-[280px] and h-full overflow-y-auto relative from main since layout changed
    # In doc, main is: <main class="flex-1 w-full max-w-max-content-width mx-auto p-container-padding lg:p-8">
    # We will keep the inner content but strip the old classes if needed, or just let it be.
    # Actually, replacing the opening main tag:
    main_content = re.sub(r'<main[^>]*>', '<main class="flex-1 w-full max-w-max-content-width mx-auto p-container-padding lg:p-8">', main_content)

    head = re.search(r'(<head>.*?</head>)', content, re.DOTALL).group(1)
    
    custom_side_nav = set_active(side_nav, active_name)
    
    new_html = f'''<!DOCTYPE html>
<html class="dark" lang="en">
{head}
<body class="bg-background text-on-surface min-h-screen flex flex-col font-body-md selection:bg-primary-container selection:text-on-primary-container">
{top_nav}
<div class="flex-1 flex w-full">
{custom_side_nav}
{main_content}
</div>
</body>
</html>'''

    open(filepath, 'w', encoding='utf-8').write(new_html)

print("Layout updated")
