import re

file_path = "static/index.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Make the Dashboard link actually point to /dashboard
content = content.replace('href="#"', 'href="/dashboard"', 1) # First # is usually the dashboard link, let's be more specific

# Let's use regex to find Dashboard link
content = re.sub(r'href="#"([^>]*>\s*<span[^>]*data-icon="dashboard">dashboard</span>\s*Dashboard)', r'href="/dashboard"\1', content)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)
