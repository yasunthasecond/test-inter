import os

filepath = 'static/dashboard.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace hardcoded stats with spans
content = content.replace('1,482', '<span id="stat-conversations">...</span>')
content = content.replace('45', '<span id="stat-leads">...</span>')
content = content.replace('$128.50', '$<span id="stat-bill">...</span>')

# Add fetch logic in script
fetch_stats_script = """
            async function loadStats(token) {
                try {
                    const response = await fetch('/api/stats', {
                        headers: { 'Authorization': `Bearer ${token}` }
                    });
                    if (response.ok) {
                        const data = await response.json();
                        document.getElementById('stat-conversations').innerText = data.total_conversations;
                        document.getElementById('stat-leads').innerText = data.leads_captured;
                        document.getElementById('stat-bill').innerText = data.estimated_bill.toFixed(2);
                    }
                } catch(e) { console.error(e); }
            }
"""

content = content.replace('async function loadAgents() {', fetch_stats_script + '\n            async function loadAgents() {')

# Add call to loadStats
content = content.replace("const data = await response.json();", "loadStats(token);\n                    const data = await response.json();")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("dashboard.html patched for stats.")
