import re

config_html = open('static/configure.html', encoding='utf-8').read()
doc_html = open(r'C:\Users\whuzf\Downloads\stitch_custom_ai_agent_studio (2)\stitch_custom_ai_agent_studio\aetherai_documentation\code.html', encoding='utf-8').read()

header = re.split(r'<main[^>]*>', config_html)[0]

old_dash_inactive = '''<!-- Dashboard (Inactive) -->\n<a class="flex items-center gap-3 text-on-surface-variant hover:text-on-surface px-4 py-3 hover:bg-surface-container-highest transition-colors rounded-xl group" href="/dashboard">'''
new_dash_active = '''<!-- Dashboard (Active) -->\n<a class="flex items-center gap-3 bg-secondary-container text-on-secondary-container rounded-xl px-4 py-3 transition-all" href="/dashboard">'''

old_agent_active = '''<!-- Agent Builder (Active) -->\n<a class="flex items-center gap-3 bg-secondary-container text-on-secondary-container rounded-xl px-4 py-3 transition-all" href="#">'''
new_agent_inactive = '''<!-- Agent Builder (Inactive) -->\n<a class="flex items-center gap-3 text-on-surface-variant hover:text-on-surface px-4 py-3 hover:bg-surface-container-highest transition-colors rounded-xl group" href="/configure">'''

header = header.replace(old_dash_inactive, new_dash_active)
header = header.replace(old_agent_active, new_agent_inactive)

main = re.search(r'<main[^>]*>(.*?)</main>', doc_html, re.DOTALL).group(1)

out = header + '<main class="ml-[280px] flex-1 overflow-y-auto h-screen bg-surface p-container-padding lg:p-8">' + main + '</main>\n</body></html>'

open('static/dashboard.html', 'w', encoding='utf-8').write(out)
print("Done")
