import re

def sync_head():
    with open("static/index.html", "r", encoding="utf-8") as f:
        index_content = f.read()
        
    with open("static/dashboard.html", "r", encoding="utf-8") as f:
        dash_content = f.read()

    # Extract the full <head> block from index.html
    head_pattern = re.compile(r'<head>.*?</head>', re.DOTALL)
    index_head = head_pattern.search(index_content).group(0)

    # Replace the <head> block in dashboard.html with the one from index
    new_dash_content = head_pattern.sub(index_head, dash_content)

    with open("static/dashboard.html", "w", encoding="utf-8") as f:
        f.write(new_dash_content)

sync_head()
print("Head and fonts successfully synced!")
