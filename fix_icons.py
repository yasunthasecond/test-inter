import glob
import re

html_files = glob.glob('static/*.html')
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix: <span class="material-symbols-outlined">icon fill text-primary</span>
    content = re.sub(
        r'class="material-symbols-outlined">([a-zA-Z_]+)\s+fill\s+text-primary</span>',
        r'class="material-symbols-outlined text-primary" style="font-variation-settings: \'FILL\' 1;">\1</span>',
        content
    )

    # Fix: <span class="material-symbols-outlined fill text-primary">icon</span>
    content = re.sub(
        r'class="material-symbols-outlined fill text-primary">([a-zA-Z_]+)</span>',
        r'class="material-symbols-outlined text-primary" style="font-variation-settings: \'FILL\' 1;">\1</span>',
        content
    )

    # Fix cases where BOTH were somehow applied, like templates.html
    # <span class="material-symbols-outlined text-primary" style="...">icon fill text-primary</span>
    content = re.sub(
        r'class="material-symbols-outlined text-primary" style="font-variation-settings: \'FILL\' 1;">([a-zA-Z_]+)\s+fill\s+text-primary</span>',
        r'class="material-symbols-outlined text-primary" style="font-variation-settings: \'FILL\' 1;">\1</span>',
        content
    )

    # Just a sweeping fix for any remaining "fill text-primary" floating in the spans
    content = re.sub(
        r'>([a-zA-Z_]+)\s+fill\s+text-primary</span>',
        r'>\1</span>',
        content
    )

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Fixed icons in HTML files!")
