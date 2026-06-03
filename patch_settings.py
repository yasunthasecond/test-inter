import re

with open('static/settings.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Wrap Header and Grid in max-w-5xl mx-auto
content = content.replace(
    '<!-- Header Area -->',
    '<div class="max-w-5xl mx-auto w-full">\n<!-- Header Area -->'
)
content = content.replace(
    '<!-- RIGHT COLUMN: Billing & Usage -->\n<div class="xl:col-span-5 space-y-6" id="billing-section">',
    '<!-- RIGHT COLUMN: Billing & Usage -->\n<div class="xl:col-span-5 space-y-6" id="billing-section">'
)
# Close the max-w-5xl div before </main>
content = content.replace(
    '</main>',
    '</div>\n</main>'
)

# 2. Add IDs to inputs and remove value="..."
content = re.sub(
    r'<input class="w-full bg-\[\#00000030\].*?type="text" value="Dr\. Elias Vance"/>',
    r'<input id="settings-name" class="w-full bg-[#00000030] border border-outline-variant/20 rounded-lg px-4 py-2.5 text-on-surface font-body-md focus:border-primary focus:ring-1 focus:ring-primary transition-all" type="text" value=""/>',
    content
)
content = re.sub(
    r'<input class="w-full bg-\[\#00000030\].*?type="email" value="elias\.vance@blackmesa\.com"/>',
    r'<input id="settings-email" class="w-full bg-[#00000030] border border-outline-variant/20 rounded-lg px-4 py-2.5 text-on-surface font-body-md focus:border-primary focus:ring-1 focus:ring-primary transition-all" type="email" value=""/>',
    content
)
content = re.sub(
    r'<input class="w-full bg-\[\#00000030\].*?type="text" value="Lead Research Scientist"/>',
    r'<input id="settings-job" class="w-full bg-[#00000030] border border-outline-variant/20 rounded-lg px-4 py-2.5 text-on-surface font-body-md focus:border-primary focus:ring-1 focus:ring-primary transition-all" type="text" value=""/>',
    content
)

# Replace avatar image with default stock image
content = re.sub(
    r'<img alt="User Avatar" class="w-full h-full object-cover" data-alt=".*?" src="https://lh3\.googleusercontent\.com/aida-public/.*?"/>',
    r'<img id="settings-avatar" alt="User Avatar" class="w-full h-full object-cover" src="https://ui-avatars.com/api/?name=User&background=353534&color=c2c6d6&size=256"/>',
    content
)

# Add Script to fetch profile data
script = """
<script>
document.addEventListener("DOMContentLoaded", async () => {
    const token = localStorage.getItem("aether_token");
    if (!token) {
        window.location.href = "/login";
        return;
    }

    try {
        const response = await fetch("/api/user/profile", {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });
        if (response.ok) {
            const data = await response.json();
            document.getElementById("settings-name").value = data.full_name || "";
            document.getElementById("settings-email").value = data.email || "";
            document.getElementById("settings-job").value = data.job_title || "";
            
            // Set default stock avatar but use the user's name for initials
            const encodedName = encodeURIComponent(data.full_name || "User");
            document.getElementById("settings-avatar").src = `https://ui-avatars.com/api/?name=${encodedName}&background=353534&color=c2c6d6&size=256`;
        }
    } catch (e) {
        console.error("Failed to load profile", e);
    }
});
</script>
</body>
"""
content = content.replace('</body>', script)

with open('static/settings.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("settings.html patched!")
