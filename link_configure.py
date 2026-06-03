import re

with open("static/index.html", "r", encoding="utf-8") as f:
    content = f.read()
    
# Replace the empty button tags with links to /configure
content = content.replace(
    '<button class="mt-auto w-full glass-btn text-primary font-body-md text-body-md font-semibold py-3 rounded-xl uppercase tracking-wider text-sm">',
    '<a href="/configure" class="mt-auto w-full glass-btn text-primary font-body-md text-body-md font-semibold py-3 rounded-xl uppercase tracking-wider text-sm text-center block">'
)
content = content.replace(
    '\n        Configure Agent\n    </button>',
    '\n        Configure Agent\n    </a>'
)

with open("static/index.html", "w", encoding="utf-8") as f:
    f.write(content)
