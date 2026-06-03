import os
import glob

# Font size mappings to scale down
FONT_REPLACEMENTS = {
    '"72px",': '"64px",',
    '"18px",': '"16px",',
    '"40px",': '"32px",',
    '"24px",': '"20px",',
    '"32px",': '"28px",',
    '"16px",': '"14px",'
}

def patch_html_files():
    static_dir = os.path.join(os.path.dirname(__file__), 'static')
    html_files = glob.glob(os.path.join(static_dir, '*.html'))
    
    for filepath in html_files:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        original_content = content
        
        # 1. Update font sizes
        for old, new in FONT_REPLACEMENTS.items():
            content = content.replace(old, new)
            
        # 2. Rename AI Directory -> Agents
        content = content.replace('> AI Directory\n', '> Agents\n')
        
        # 3. Rename AI Directory href="/" to href="/agents"
        content = content.replace('href="/">\n<span class="material-symbols-outlined text-xl" data-icon="hub">hub</span> Agents', 'href="/agents">\n<span class="material-symbols-outlined text-xl" data-icon="hub">hub</span> Agents')

        # Also just in case the format varies slightly:
        content = content.replace('> AI Directory</a>', '> Agents</a>')
        content = content.replace('href="/"', 'href="/agents"')  # We will change the branding
        
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Patched {os.path.basename(filepath)}")

if __name__ == "__main__":
    patch_html_files()
