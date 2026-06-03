import re

nav_index = """<nav class="flex-1 flex flex-col gap-2">
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md text-on-surface-variant hover:bg-surface-container-low hover:text-on-surface transition-all rounded-lg" href="/dashboard">
<span class="material-symbols-outlined text-xl" data-icon="dashboard">dashboard</span> Dashboard
</a>
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md bg-secondary-container text-on-secondary-container font-semibold rounded-lg transition-all shadow-sm" href="/">
<span class="material-symbols-outlined text-xl" data-icon="hub">hub</span> AI Directory
</a>
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md text-on-surface-variant hover:bg-surface-container-low hover:text-on-surface transition-all rounded-lg" href="#">
<span class="material-symbols-outlined text-xl" data-icon="payments">payments</span> Billing
</a>
</nav>"""

nav_dashboard = """<nav class="flex-1 flex flex-col gap-2">
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md bg-secondary-container text-on-secondary-container font-semibold rounded-lg transition-all shadow-sm" href="/dashboard">
<span class="material-symbols-outlined text-xl" data-icon="dashboard">dashboard</span> Dashboard
</a>
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md text-on-surface-variant hover:bg-surface-container-low hover:text-on-surface transition-all rounded-lg" href="/">
<span class="material-symbols-outlined text-xl" data-icon="hub">hub</span> AI Directory
</a>
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md text-on-surface-variant hover:bg-surface-container-low hover:text-on-surface transition-all rounded-lg" href="#">
<span class="material-symbols-outlined text-xl" data-icon="payments">payments</span> Billing
</a>
</nav>"""

pattern = r'<nav class="flex-1 flex flex-col gap-2">.*?</nav>'

def fix_file(path, new_nav):
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Also fix the "New Project" button to "New Agent" in index
    content = content.replace("New Project", "New Agent")
    # Fix the typo "AI Employeesments" if it got caught anywhere
    content = content.replace("Configure Agentments", "Deployments")
    
    new_content = re.sub(pattern, new_nav, content, flags=re.DOTALL)
    
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)

fix_file("static/index.html", nav_index)
fix_file("static/dashboard.html", nav_dashboard)
print("Sidebars fixed!")
