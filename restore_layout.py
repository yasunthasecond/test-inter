import re
import os

doc_html = open(r'C:\Users\whuzf\Downloads\stitch_custom_ai_agent_studio (2)\stitch_custom_ai_agent_studio\aetherai_documentation\code.html', encoding='utf-8').read()
settings_html = open(r'C:\Users\whuzf\Downloads\stitch_custom_ai_agent_studio (2)\stitch_custom_ai_agent_studio\aetherai_templates\code.html', encoding='utf-8').read()

# Extract top nav from documentation
top_nav = re.search(r'(<!-- TopNavBar -->.*?)</nav>', doc_html, re.DOTALL).group(1) + '</nav>'

# Extract OLD side nav from settings (the one with Dashboard, Agent Builder, Templates...)
side_nav = re.search(r'(<nav[^>]*fixed left-0 top-0[^>]*>.*?</nav>)', settings_html, re.DOTALL).group(1)

# Rename Agent Builder to Agents
side_nav = side_nav.replace('Agent Builder', 'Agents')

# Fix links
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>dashboard</span>\s*Dashboard\s*</a>)', r'href="/dashboard"\1', side_nav, flags=re.IGNORECASE)
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>precision_manufacturing</span>\s*Agents\s*</a>)', r'href="/configure"\1', side_nav, flags=re.IGNORECASE)
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>grid_view</span>\s*Templates\s*</a>)', r'href="/templates"\1', side_nav, flags=re.IGNORECASE)
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>extension</span>\s*Integrations\s*</a>)', r'href="/integrations"\1', side_nav, flags=re.IGNORECASE)
side_nav = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>settings</span>\s*Settings\s*</a>)', r'href="/settings"\1', side_nav, flags=re.IGNORECASE)

# In the old side nav, active class is different.
active_class = 'flex items-center gap-3 bg-secondary-container text-on-secondary-container rounded-xl px-4 py-3 active:scale-[0.98] transition-all border border-outline-variant/20 shadow-[inset_0_1px_0_rgba(255,255,255,0.1)]'
inactive_class = 'flex items-center gap-3 text-on-surface-variant hover:text-on-surface px-4 py-3 hover:bg-surface-container-highest transition-colors active:scale-[0.98] rounded-xl'

# Wait, in the raw settings side_nav, Settings is active.
# We need to reset everything to inactive first.
# The active class has a `fill text-primary` on the span icon, we should strip that too if possible, but let's just do a basic string replacement.
# Let's clean up the settings active state manually.
side_nav = side_nav.replace(active_class, inactive_class)
side_nav = side_nav.replace('fill text-primary">settings', '">settings')

def set_active(nav_html, active_text, active_icon):
    # Find the inactive link for this tab
    pattern = r'(<a[^>]*class=")' + re.escape(inactive_class) + r'("[^>]*>\s*<span[^>]*>)' + active_icon + r'(</span>\s*)' + re.escape(active_text) + r'(\s*</a>)'
    # Replace it with active class and add fill text-primary to icon
    nav_html = re.sub(pattern, r'\g<1>' + active_class + r'\g<2>' + active_icon + r' fill text-primary\g<3>' + active_text + r'\g<4>', nav_html)
    return nav_html

files = {
    'static/dashboard.html': ('Dashboard', 'dashboard'),
    'static/configure.html': ('Agents', 'precision_manufacturing'),
    'static/templates.html': ('Templates', 'grid_view'),
    'static/integrations.html': ('Integrations', 'extension'),
    'static/settings.html': ('Settings', 'settings')
}

for filepath, (active_name, active_icon) in files.items():
    if not os.path.exists(filepath):
        continue
    content = open(filepath, 'r', encoding='utf-8').read()
    
    # Extract <main> content
    main_match = re.search(r'(<main[^>]*>.*?</main>)', content, re.DOTALL)
    if not main_match:
        continue
    main_content = main_match.group(1)
    
    # Since we restored the fixed sidebar, we need the main content to be properly indented.
    # We will use the layout from settings_html, but insert our top_nav inside the main content area OR outside.
    # In settings_html: body has <nav fixed left-0> and <main ml-[280px]>.
    # If we put top_nav inside <main>, it will appear to the right of the sidebar!
    # Let's put top_nav inside <main> at the very top.
    
    # Update main_content tag to have the right classes
    # Wait, earlier I stripped `ml-[280px]` from main_content. I need to restore it.
    main_content = re.sub(r'<main[^>]*>', '<main class="flex-1 md:ml-[280px] h-full overflow-y-auto relative">', main_content)
    
    head = re.search(r'(<head>.*?</head>)', content, re.DOTALL).group(1)
    
    custom_side_nav = set_active(side_nav, active_name, active_icon)
    
    new_html = f'''<!DOCTYPE html>
<html class="dark" lang="en">
{head}
<body class="bg-background text-on-background font-body-md text-body-md flex h-screen overflow-hidden selection:bg-primary-container selection:text-on-primary-container">
{custom_side_nav}
{main_content}
</body>
</html>'''

    # Insert top_nav right inside <main>
    new_html = new_html.replace('<main class="flex-1 md:ml-[280px] h-full overflow-y-auto relative">', '<main class="flex-1 md:ml-[280px] h-full overflow-y-auto relative">\n' + top_nav)

    open(filepath, 'w', encoding='utf-8').write(new_html)

print("Layout reverted to original sidebar with top nav added")
