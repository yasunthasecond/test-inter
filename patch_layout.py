import re

with open('static/configure.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Wrap the section and aside in a flex container
content = content.replace(
    '<!-- Builder Form Section (Left Side) -->',
    '<div class="flex flex-row w-full h-[calc(100vh-64px)] overflow-hidden">\n<!-- Builder Form Section (Left Side) -->'
)

# Also ensure the section and aside can scroll individually if needed, but the section already has a flex-1 overflow-y-auto inner div.
# Let's just wrap it.

content = content.replace(
    '</aside>\n</main>',
    '</aside>\n</div>\n</main>'
)

with open('static/configure.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("configure.html layout patched!")
