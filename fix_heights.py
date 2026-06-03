import re

def fix_grid_heights(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Force all grid rows to have the same height using auto-rows-fr
    content = content.replace(
        '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-gutter">',
        '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-gutter auto-rows-fr">'
    )
    
    content = content.replace(
        '<div class="grid grid-cols-1 md:grid-cols-3 gap-gutter">',
        '<div class="grid grid-cols-1 md:grid-cols-3 gap-gutter auto-rows-fr">'
    )

    # Ensure cards fill their cell height by adding h-full
    content = content.replace(
        '<div class="glass-card rounded-2xl p-6 flex flex-col gap-5 border border-outline-variant/30 group">',
        '<div class="glass-card rounded-2xl p-6 flex flex-col gap-5 border border-outline-variant/30 group h-full">'
    )
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

fix_grid_heights("static/index.html")
fix_grid_heights("static/dashboard.html")
print("Card heights normalized!")
