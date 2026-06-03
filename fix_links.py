import re
import os

def fix_links(filepath):
    if not os.path.exists(filepath):
        return
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Dashboard
    content = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>dashboard</span>\s*Dashboard\s*</a>)', r'href="/dashboard"\1', content, flags=re.IGNORECASE)
    
    # Agent Builder (precision_manufacturing)
    content = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>precision_manufacturing</span>\s*Agent Builder\s*</a>)', r'href="/configure"\1', content, flags=re.IGNORECASE)
    
    # Templates (grid_view)
    content = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>grid_view</span>\s*Templates\s*</a>)', r'href="/templates"\1', content, flags=re.IGNORECASE)

    # Integrations (extension)
    content = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>extension</span>\s*Integrations\s*</a>)', r'href="/integrations"\1', content, flags=re.IGNORECASE)

    # Settings (settings)
    content = re.sub(r'href=["\']#["\']([^>]*?>\s*<span[^>]*>settings</span>\s*Settings\s*</a>)', r'href="/settings"\1', content, flags=re.IGNORECASE)


    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

fix_links('static/dashboard.html')
fix_links('static/configure.html')
fix_links('static/templates.html')
fix_links('static/integrations.html')
fix_links('static/settings.html')
print("Links fixed")
