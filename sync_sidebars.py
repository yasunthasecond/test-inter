import re

def get_file_content(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file_content(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

index_html = get_file_content("static/index.html")
dashboard_html = get_file_content("static/dashboard.html")

# Extract the exact aside from index.html
aside_pattern = re.compile(r'<aside.*?</aside>', re.DOTALL)
index_aside = aside_pattern.search(index_html).group(0)

# In index_aside, ensure the logo says "AI Employees" (it might say AI Infrastructure)
index_aside = index_aside.replace("AI Infrastructure", "AI Employees")

# Create the specific active states
active_class = "bg-secondary-container text-on-secondary-container font-semibold shadow-sm"
inactive_class = "text-on-surface-variant hover:bg-surface-container-low hover:text-on-surface"

# We know the links inside nav look like this:
# Dashboard link: <a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md {CLASS} transition-all rounded-lg" href="/dashboard">
# AI Directory link: <a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md {CLASS} transition-all rounded-lg" href="/">

# Let's cleanly rebuild the <nav> part so we can inject it perfectly into the base aside
nav_base = """<nav class="flex-1 flex flex-col gap-2">
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md {dash_class} transition-all rounded-lg" href="/dashboard">
<span class="material-symbols-outlined text-xl" data-icon="dashboard">dashboard</span> Dashboard
</a>
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md {dir_class} transition-all rounded-lg" href="/">
<span class="material-symbols-outlined text-xl" data-icon="hub">hub</span> AI Directory
</a>
<a class="flex items-center gap-4 px-3 py-3 font-body-md text-body-md {inactive_class} transition-all rounded-lg" href="#">
<span class="material-symbols-outlined text-xl" data-icon="payments">payments</span> Billing
</a>
</nav>"""

nav_index = nav_base.format(dash_class=inactive_class, dir_class=active_class, inactive_class=inactive_class)
nav_dashboard = nav_base.format(dash_class=active_class, dir_class=inactive_class, inactive_class=inactive_class)

# Replace the nav inside the extracted aside to create two perfect, identical clones
nav_pattern = re.compile(r'<nav class="flex-1 flex flex-col gap-2">.*?</nav>', re.DOTALL)

aside_for_index = nav_pattern.sub(nav_index, index_aside)
aside_for_dashboard = nav_pattern.sub(nav_dashboard, index_aside)

# Now inject these perfect clones back into the respective HTML files
new_index = aside_pattern.sub(aside_for_index, index_html)
new_dashboard = aside_pattern.sub(aside_for_dashboard, dashboard_html)

write_file_content("static/index.html", new_index)
write_file_content("static/dashboard.html", new_dashboard)

print("Sidebars perfectly synced!")
